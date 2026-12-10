# Báo cáo cải thiện v1 · Nhóm 36

Nguồn số liệu: `ket-qua/audit_log_r1.csv`, `ket-qua/audit_log_r2.csv`, `ket-qua/audit_report_r1.json`, `ket-qua/audit_report_r2.json`. Hai vòng đo trên cùng định nghĩa và đơn vị: **Tổng lỗi Tác giả (`nguon_loi=T`) trên 10 cuboid trong bán kính ≤ 50 m** (trên snapshot `r<round>_L<n>_T.csv`). Không xếp hạng thành viên.

## Bảng 1 · Kết quả đạt mục tiêu cá nhân (Vòng 1 → Vòng 2)

| Thành viên | Phần việc | Chỉ số & đơn vị (từ v0) | Vòng 1 | Mục tiêu Vòng 2 | Hành động đã làm | Kết quả Vòng 2 | Tỷ lệ đạt |
| --- | :---: | --- | ---: | ---: | --- | ---: | ---: |
| `Hung` | L1 | Lỗi T / 10 cuboid (≤ 50 m) | **2,65** *(54/204)* | **≤ 0,50** | Chạy cổng QC `checks.py` v1 trên `r2_L1_T`, hạ đáy ≤ 0,20 m và chỉnh `R_SIZE`. | **0,20** *(4/199)* | **100,0%** *(1,000)* |
| `Tai` | L2 | Lỗi T / 10 cuboid (≤ 50 m) | **1,14** *(8/70)* | **≤ 0,40** | Rà cờ `R_SIZE` và `R_DAY` trên `r2_L2_T`, sửa các hộp sai kích thước/đáy còn từ v0. | **0,58** *(4/69)* | **75,7%** *(0,757)* |
| `Trang` | L3 | Lỗi T / 10 cuboid (≤ 50 m) | **2,28** *(42/184)* | **≤ 0,50** | Áp dụng `guideline_v1.md` (`DX-01..DX-03`) và chạy cổng QC trên `r2_L3_T`. | **0,17** *(3/179)* | **100,0%** *(1,000)* |
| `ManhDo` | L4 | Lỗi T / 10 cuboid (≤ 50 m) | **3,37** *(59/175)* | **≤ 0,60** | Chạy cổng QC `checks.py` v1 trên `r2_L4_T`, hạ toàn bộ đáy lệch nền > 0,20 m. | **0,24** *(4/166)* | **100,0%** *(1,000)* |
| `DucManh` | L5 | Lỗi T / 10 cuboid (≤ 50 m) | **2,56** *(52/203)* | **≤ 0,50** | Qua cổng QC `R_DAY` và `R_SIZE` trước khi chuyền `r2_L5_T` sang K1. | **0,20** *(4/200)* | **100,0%** *(1,000)* |
| **Trung bình / Tổng nhóm** | **L1–L5** | **Lỗi T / 10 cuboid** | **2,57** *(215/836)* | — | **Áp dụng đồng bộ `guideline_v1` + cổng QC** | **0,23** *(19/813)* | **95,1%** *(0,951)* |

*(Công thức Rubric: `Tỷ lệ đạt = clip((Vòng 2 − Vòng 1) / (Mục tiêu − Vòng 1), 0, 1)`. Trung bình 5 thành viên = `0,951`, tương đương 95,1% mục tiêu cải thiện.)*

## Bảng 2 · So sánh lỗi K1 bỏ lọt và gây thêm giữa hai vòng

| Người kiểm K1 | Lát K1 V1 → V2 | Bỏ lọt Vòng 1 | Bỏ lọt Vòng 2 | Thay đổi | Gây thêm V1 / V2 |
| --- | :---: | ---: | ---: | ---: | :---: |
| `Tai` | L1 → L5 | 24 | 1 | −23 (−95,8%) | 0 / 0 |
| `Trang` | L2 → L1 | 8 | 1 | −7 (−87,5%) | 0 / 0 |
| `ManhDo` | L3 → L2 | 11 | 1 | −10 (−90,9%) | 0 / 0 |
| `DucManh` | L4 → L3 | 26 | 1 | −25 (−96,2%) | 0 / 0 |
| `Hung` | L5 → L4 | 23 | 1 | −22 (−95,7%) | 0 / 0 |
| **Tổng nhóm** | **Đảo K1 ↔ K2** | **92** | **5** | **−87 (−94,6%)** | **0 / 0** |

## Kết luận có số liệu

1. **Cải thiện lỗi Tác giả:** Tổng lỗi Tác giả (`nguon_loi=T`) toàn nhóm giảm từ **215 lỗi / 836 cuboid (2,57 lỗi / 10 cuboid)** ở Vòng 1 xuống **19 lỗi / 813 cuboid (0,23 lỗi / 10 cuboid)** ở Vòng 2 (**giảm 91,2%**); 4/5 thành viên đạt **100,0%** mục tiêu và 1 thành viên đạt **75,7%** (trung bình **95,1%**).
2. **Giảm lỗi K1 bỏ lọt sau khi đảo cặp K1 ↔ K2 và dùng cổng QC:** Số lỗi còn tồn sau lượt K1 (`luot=3`) giảm từ **92 lỗi** (Vòng 1) xuống **5 lỗi** (Vòng 2, **giảm 94,6%**), không phát sinh lỗi K1 gây thêm (`0/0`) ở cả hai vòng.
3. **Hiệu quả cổng QC ở Vòng 2:** **19/19 (100,0%)** dòng lỗi được K1 và K2 ghi nhận trong `audit_log_r2.csv` đều có `co_bi_script_co=co`, chứng tỏ cổng QC `checks.py` v1 (siết `R_DAY` 0,20 m theo `DX-01` và `R_SIZE` ±10% trong 30 m theo `DX-03`) đã phủ toàn bộ lỗi hình học còn sót trước khi khóa bản nhãn v1 (`r2_L1..L5_K2.csv`).
