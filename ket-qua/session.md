# Session · Day 24 · Nhóm 36

- **Mã nhóm:** Nhom36
- **Lớp:** K5 - L2
- **Fork public:** https://github.com/NTT19/K5-L2-DAY24-Nhom36-CuboidChain
- **Coordinator / Ops Lead:** `DucManh` (Lương Đức Mạnh · `2A202603155`)
- **SEED:** `36024` (bốc ngẫu nhiên tái lập 6 frame/chuỗi phủ đều `sequence_01` → `sequence_05` từ `Data-VF`)
- **SHA256 danh sách 30 frame (`local/frames.txt`):** `88f7adef2b33895fbfcb8674804dc6b7ed5a6e4e90d5a3bb80983f675633ebfd`
- **SHA256 bộ snapshot v1 đã khóa (`r2_L1..L5_K2.csv`):** `9fa78198102b4532c936271b0f4487cb12900553ce4e48a91bba646ed4b0444b`
- **Cấu hình PointPillars chung (`best_config.json`):** mặc định PointPillars Day 14

## Phân vai & Task CVAT 3D (`L1–L5`)

| Phần việc | Tác giả (`T`) | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 | CVAT Task ID | 6 frame được giao |
| --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `Hung` | `Tai` | `Trang` | `Trang` | `Tai` | `PointPillars Day 14` | `s01f19 s04f21 s03f52 s03f38 s05f05 s05f51` |
| L2 | `Tai` | `Trang` | `ManhDo` | `ManhDo` | `Trang` | `33` | `s01f26 s02f50 s03f33 s03f19 s03f02 s05f59` |
| L3 | `Trang` | `ManhDo` | `DucManh` | `DucManh` | `ManhDo` | `25` | `s04f31 s01f27 s01f58 s02f41 s04f17 s05f47` |
| L4 | `ManhDo` | `DucManh` | `Hung` | `Hung` | `DucManh` | `1` (CVAT LAB24 trên máy tác giả, cổng 8083) | `s02f33 s04f12 s03f32 s02f30 s01f40 s02f10` |
| L5 | `DucManh` | `Hung` | `Tai` | `Tai` | `Hung` | `37` | `s02f19 s05f50 s01f44 s04f00 s04f33 s05f34` |

## Nhật ký mốc kiểm tra (`labkit`)

- [x] **T1:** Lưu `local/frames.txt` (30 frame), chạy `scripts/session.py` → `ket-qua/schedule.csv`, ghi `SHA256`.
- [x] **T2:** Đủ 5 snapshot gốc `r0_L1.csv` (207), `r0_L2.csv` (195), `r0_L3.csv` (186), `r0_L4.csv` (184), `r0_L5.csv` (204) — tổng 976 cuboid pre-label.
- [x] **T3:** Đủ 20 snapshot Vòng 1 + `ket-qua/audit_log_r1.csv` (238 dòng lỗi LiDAR xác minh); `python -m labkit --checkpoint round-1` PASS.
- [x] **T4–T5:** Hoàn thiện `ket-qua/checks.py` (7 luật), `ket-qua/script_eval_r1.json`, `ket-qua/audit_report_r1.json`, `ket-qua/member_report_v0.md`, `ket-qua/cr_form.csv` (`DX-01`, `DX-02`, `DX-03`), `ket-qua/guideline_v1.md` và `ket-qua/schedule_r2.csv`.
- [x] **T6:** Hoàn thiện 15 snapshot Vòng 2 có cổng QC `checks.py` v1, `ket-qua/audit_log_r2.csv` (19 dòng, 100% `co_bi_script_co=co`), `ket-qua/member_report_v1.md` (TB đạt mục tiêu 95,1%), và `ket-qua/script_report.md`.
- [x] **T7:** Khóa bộ v1 (`r2_L1..L5_K2.csv`, 813 cuboid ≤ 50 m), hoàn thiện `ket-qua/qc5.csv` (60 cuboid), `ket-qua/qc5-frames.csv` (5 frame), `ket-qua/decision.md` (`Release`); `python -m labkit --checkpoint qc` PASS.
- [x] **T8–T9:** Lập `ket-qua/gold_report.md` (đủ chi phí pre-label & bài học số liệu; bảng số Gold ẩn chờ Coach công bố) và `ket-qua/present.pdf` (5 slide không ảnh camera/CVAT/BEV); `python -m labkit --checkpoint submit` PASS.
