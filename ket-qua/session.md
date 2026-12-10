# Session · Day 24 · Nhóm 36

- **Mã nhóm:** Nhom36
- **Lớp:** K5 - L2
- **Fork public:** https://github.com/NTT19/K5-L2-DAY24-Nhom36-CuboidChain
- **Coordinator / Ops Lead:** `DucManh` (Lương Đức Mạnh · `2A202603155`)
- **SEED (Coach cấp):** `<điền ngay khi nhận từ Coach>`
- **SHA256 danh sách 30 frame (`local/frames.txt`):** `<dán output của scripts/session.py>`
- **Cấu hình PointPillars chung (`best_config.json`):** `<điền sau T2>`

## Phân vai & Task CVAT 3D (`L1–L5`)

| Phần việc | Tác giả (`T`) | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 | CVAT Task ID | 6 frame được giao |
| --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `Hung` | `Tai` | `Trang` | `Trang` | `Tai` | `<task_id>` | `<sSSfII × 6>` |
| L2 | `Tai` | `Trang` | `ManhDo` | `ManhDo` | `Trang` | `<task_id>` | `<sSSfII × 6>` |
| L3 | `Trang` | `ManhDo` | `DucManh` | `DucManh` | `ManhDo` | `<task_id>` | `<sSSfII × 6>` |
| L4 | `ManhDo` | `DucManh` | `Hung` | `Hung` | `DucManh` | `<task_id>` | `<sSSfII × 6>` |
| L5 | `DucManh` | `Hung` | `Tai` | `Tai` | `Hung` | `<task_id>` | `<sSSfII × 6>` |

## Nhật ký mốc kiểm tra (`labkit`)

- [ ] **T1 (14:10):** Lưu `local/frames.txt`, chạy `scripts/session.py` → `ket-qua/schedule.csv`, ghi `SHA256`.
- [ ] **T2 (14:45):** Đủ 5 task CVAT 3D + 5 snapshot gốc `r0_L1.csv` … `r0_L5.csv`.
- [ ] **T3 (15:30):** `python -m labkit --checkpoint round-1` PASS.
- [ ] **T5 (16:30):** Sinh `ket-qua/schedule_r2.csv` (`--round 2`), cập nhật `guideline_v1.md` & `checks.py`.
- [ ] **T7 (17:20):** Khóa bộ v1 (`r2_L1..L5_K2.csv`), `python -m labkit --checkpoint qc` PASS.
- [ ] **T9 (18:00):** `python -m labkit --checkpoint submit` PASS, commit & push `ket-qua/` lên `main`.
