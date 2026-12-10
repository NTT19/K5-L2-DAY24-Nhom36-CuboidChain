"""Flag cuboids for review using a local VF point cloud and a snapshot CSV.

Updated for Round 2 (Guideline v1) per approved CRs in ket-qua/cr_form.csv:
- DX-01: Tighten R_DAY bottom-to-ground threshold from 0.30 m to 0.20 m.
- DX-02: Upgrade R_CENTER_OFFSET to local-frame bounding-box midpoint with >0.55 m threshold
         to reduce single-sided LiDAR surface bias false positives.
- DX-03: Tighten R_SIZE tolerance to +-10% within 30 m (keep +-15% for 30-50 m).
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def local_uv(self, box, points=None):
        pts = self.points if points is None else points
        dx = pts[:, 0] - box["x"]
        dy = pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return c * dx + s * dy, -s * dx + c * dy

    def footprint(self, box):
        u, v = self.local_uv(box)
        return abs(u), abs(v)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls, dist=50.0):
        # DX-03: +-10% within 30 m, +-15% in 30-50 m
        tol = 0.10 if dist <= 30.0 else 0.15
        return tuple((low * (1.0 - tol), high * (1.0 + tol)) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    # DX-01: tightened from 0.30 m to 0.20 m
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.20 else []


def rule_size(box, ctx):
    dist = math.hypot(box["x"], box["y"])
    bounds = ctx.size_range(box["cls"], dist=dist)
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


def rule_duplicate(box, ctx):
    """Flag near-coincident boxes of comparable volume for duplicate review."""
    volume = box["l"] * box["w"] * box["h"]
    radius = min(0.8, 0.5 * min(box["l"], box["w"]))
    for other in ctx.neighbors(box, radius):
        other_volume = other["l"] * other["w"] * other["h"]
        size_ratio = min(volume, other_volume) / max(volume, other_volume)
        if size_ratio >= 0.6 and abs(box["z"] - other["z"]) <= 0.3:
            return ["E6"]
    return []


def rule_ground_ghost(box, ctx):
    ground = ctx.ground_z(box)
    if ground is None:
        return []
    points = ctx.points_in_box(box)
    if len(points) < 5:
        return []
    near_ground = np.abs(points[:, 2] - ground) <= 0.25
    return ["E6"] if near_ground.mean() >= 0.8 else []


def rule_center_offset(box, ctx):
    # DX-02: use local-frame bounding-box midpoint (p5..p95) to reduce 1-sided LiDAR surface bias
    points = ctx.points_in_box(box)
    if box["occluded"] or len(points) < 15:
        return []
    u, v = ctx.local_uv(box, points)
    u_lo, u_hi = float(np.percentile(u, 5)), float(np.percentile(u, 95))
    v_lo, v_hi = float(np.percentile(v, 5)), float(np.percentile(v, 95))
    # Only flag when cluster spans enough of the object along both axes (not a single thin side)
    if (u_hi - u_lo) < 0.4 * box["l"] or (v_hi - v_lo) < 0.4 * box["w"]:
        return []
    mid_u = 0.5 * (u_lo + u_hi)
    mid_v = 0.5 * (v_lo + v_hi)
    return ["E7"] if math.hypot(mid_u, mid_v) > 0.55 else []


def rule_yaw_pca(box, ctx):
    if box["cls"] not in {"Car", "Truck", "Bus"} or box["occluded"]:
        return []
    points = ctx.points_in_box(box)
    if len(points) < 20:
        return []
    eigenvalues, axes = np.linalg.eigh(np.cov(points[:, :2], rowvar=False))
    if eigenvalues[-1] <= 0 or eigenvalues[-1] < 2 * eigenvalues[0]:
        return []
    heading = np.array([math.cos(box["yaw"]), math.sin(box["yaw"])])
    # The principal axis is unsigned. Confirm the direction using camera evidence.
    cosine = float(np.clip(abs(heading @ axes[:, -1]), 0, 1))
    return ["E1"] if math.acos(cosine) > math.radians(30) else []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
