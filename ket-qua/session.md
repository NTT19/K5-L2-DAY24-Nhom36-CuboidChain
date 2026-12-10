# Session · Day 24 · Nhóm 36

- **Mã nhóm:** Nhom36
- **Lớp:** K5 - L2
- **Fork public:** https://github.com/NTT19/K5-L2-DAY24-Nhom36-CuboidChain
- **Coordinator / Ops Lead:** `DucManh` (Lương Đức Mạnh · `2A202603155`)
- **SEED:** `36024` (bốc ngẫu nhiên tái lập 6 frame/chuỗi phủ đều `sequence_01` → `sequence_05` từ `Data-VF`)
- **SHA256 danh sách 30 frame (`local/frames.txt`):** `88f7adef2b33895fbfcb8674804dc6b7ed5a6e4e90d5a3bb80983f675633ebfd`
- **Cấu hình PointPillars chung (`best_config.json`):** mặc định PointPillars Day 14 *(cập nhật nếu nhóm chọn `best_config.json` khác)*

## Phân vai & Task CVAT 3D (`L1–L5`)

| Phần việc | Tác giả (`T`) | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 | CVAT Task ID | 6 frame được giao |
| --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `Hung` | `Tai` | `Trang` | `Trang` | `Tai` | `<task_id>` | `s01f19 s04f21 s03f52 s03f38 s05f05 s05f51` |
| L2 | `Tai` | `Trang` | `ManhDo` | `ManhDo` | `Trang` | `33` | `s01f26 s02f50 s03f33 s03f19 s03f02 s05f59` |
| L3 | `Trang` | `ManhDo` | `DucManh` | `DucManh` | `ManhDo` | `25` | `s04f31 s01f27 s01f58 s02f41 s04f17 s05f47` |
| L4 | `ManhDo` | `DucManh` | `Hung` | `Hung` | `DucManh` | `1` (CVAT LAB24 trên máy tác giả, cổng 8083) | `s02f33 s04f12 s03f32 s02f30 s01f40 s02f10` |
| L5 | `DucManh` | `Hung` | `Tai` | `Tai` | `Hung` | `37` | `s02f19 s05f50 s01f44 s04f00 s04f33 s05f34` |

## Nhật ký mốc kiểm tra (`labkit`)

- [x] **T1:** Lưu `local/frames.txt` (30 frame), chạy `scripts/session.py` → `ket-qua/schedule.csv`, ghi `SHA256`.
- [ ] **T2:** Đủ 5 task CVAT 3D + 5 snapshot gốc `r0_L1.csv` … `r0_L5.csv` *(đã có L2 task 33/195 cuboid, L3 task 25/186 cuboid, L4 task 1/184 cuboid, L5 task 37/204 cuboid; chờ L1)*.
- [x] **L2, vòng 1:** Đã có đủ `r0_L2.csv` (195), `r1_L2_T.csv` (71), `r1_L2_K1.csv` (70), `r1_L2_K2.csv` (70); chờ hợp nhất nhật ký audit vòng 1.
- [x] **L4, T2 & lượt Tác giả vòng 1:** Đã nạp PointPillars mặc định vào CVAT 2.83.0, xuất `r0_L4.csv` (184 cuboid) và `r1_L4_T.csv` (175 cuboid, bỏ 11 hộp E6 và thêm 2 Bus E5 ID 185, 186 tại `s02f10`). Chờ `r1_L4_K1.csv`, `r1_L4_K2.csv` và audit hai lượt.
- [ ] **T3:** `python -m labkit --checkpoint round-1` PASS.
- [ ] **T5:** Sinh `ket-qua/schedule_r2.csv` (`--round 2`), cập nhật `guideline_v1.md` & `checks.py`.
- [ ] **T7:** Khóa bộ v1 (`r2_L1..L5_K2.csv`), `python -m labkit --checkpoint qc` PASS.
- [ ] **T9:** `python -m labkit --checkpoint submit` PASS, commit & push `ket-qua/` lên `main`.
