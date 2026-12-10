# Báo cáo đối chiếu Gold ẩn & Chi phí Pre-label · Nhóm 36

Bộ snapshot v1 khóa để Coach so Gold: `ket-qua/snapshots/r2_L1_K2.csv` … `r2_L5_K2.csv` (SHA256: `9fa78198102b4532c936271b0f4487cb12900553ce4e48a91bba646ed4b0444b`, tổng **813 cuboid ≤ 50 m** trên 30 frame: **523** hộp trong ≤ 30 m và **290** hộp ở dải 30–50 m).

## 1. Bảng số liệu Gold ẩn do Coach công bố (T8)

> **Trạng thái:** Chờ Coach công bố bảng số liệu Gold ẩn trong phiên mở Gold T8 (không tự điền số giả). Ngay khi Coach chiếu bảng kết quả trên bộ `r2_L1..L5_K2.csv`, Ops Lead (`DucManh`) và Audit Lead (`ManhDo`) cập nhật trực tiếp các ô `—` bên dưới.

| Chỉ số Gold ẩn (Coach chiếu) | Car | Truck | Bus | Pedestrian | Cyclist | Tổng / Trọng số |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Số hộp v1 (≤ 50 m) | 544 | 0 | 2 | 47 | 220 | **813** |
| F1 theo lớp (BEV-IoU ≥ 0,50) | — | — | — | — | — | — |
| Số ca ngược đầu `E1` (> 90°) | — | — | — | — | — | — |
| Sai số đáy trung bình (m, mục tiêu ≤ 0,20 m) | — | — | — | — | — | — |
| Sai số kích thước trung bình (%, mục tiêu ≤ 15%) | — | — | — | — | — | — |

## 2. Chi phí sửa Pre-label thực tế (`r0_L<n>.csv` → `r2_L<n>_K2.csv`, đo bằng `scripts/prelabel.py cost`)

| Phần việc | Pre-label (`r0`) | Bản cuối v1 (`r2_K2`) | Giữ nguyên (`kept`) | Sửa (`edited`) | Xóa (`deleted`) | Thêm (`added`) | Chi phí sửa | Chi phí vẽ từ đầu | Tiết kiệm |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `L1` (`Hung`) | 207 | 199 | 95 | 104 | 8 | 0 | 54,4 | 199 | **72,7%** |
| `L2` (`Tai`) | 195 | 70 | 37 | 23 | 135 | 10 | 62,0 | 70 | **11,4%** |
| `L3` (`Trang`) | 186 | 179 | 96 | 83 | 7 | 0 | 43,6 | 179 | **75,6%** |
| `L4` (`ManhDo`) | 184 | 166 | 79 | 85 | 20 | 2 | 50,5 | 166 | **69,6%** |
| `L5` (`DucManh`) | 204 | 200 | 97 | 103 | 4 | 0 | 52,7 | 200 | **73,6%** |
| **Tổng nhóm** | **976** | **814** *(813 ≤ 50 m)* | **404** | **398** | **174** | **12** | **263,2** | **814** | **67,7%** |

*(Công thức Day 14: `chi_phi_sua = 0,3 × deleted + 1,0 × added + 0,5 × edited`; toàn nhóm tiết kiệm **67,7%** công so với vẽ từ đầu.)*

## 3. Ba nhận xét có số liệu từ dây chuyền `r0 → r1 → r2` (cập nhật bổ sung sau khi mở Gold)

1. **Lỗi còn rủi ro / cần đối chiếu kỹ khi mở Gold:** Dù toàn bộ cờ `R_DAY` (`0`), `R_SIZE` (`0`) và `R_GROUND_GHOST` (`0`) đã sạch trên bản khóa v1, vẫn còn **5 hộp `R_PTS` (< 5 điểm LiDAR)** ở khoảng cách 27,1–42,3 m (`L4`: `s02f30` #109, `s03f32` #82, #90; `L5`: `s01f44` #3353, `s04f33` #3429) và **145 cờ `R_CENTER_OFFSET`** + **53 cờ `R_YAW_PCA`** cần đối chiếu với bảng Gold để phân biệt giữa sai lệch thật và đặc thù LiDAR 1 mặt.
2. **Thao tác kiểm dễ gây lỗi ngược nếu thiếu cổng QC:** Ở Vòng 1 phần `L2` (`s03f02`, hộp `3261`, `Car` tại 33,4 m), thao tác co chiều cao hộp từ `1,38 m` xuống `1,13 m` (−18,2%) ở lượt K2 làm phát sinh cờ `R_SIZE` (`E3`) và `R_DAY` (`E2`) mới trong `r1_L2_K2.csv`; ở Vòng 2, cổng QC `checks.py` v1 đã bắt ngay hộp này (`co_bi_script_co=co`) và khôi phục về dải chuẩn `1,40 m` + đáy sát nền. Bài học: **mọi lượt sửa K1/K2 đều phải chạy lại `checks.py` trước khi xuất snapshot**.
3. **Điểm yếu hệ thống của pre-label `r0` lặp lại trên cả 5 phần việc:** PointPillars mặc định tạo độ lệch đáy dương hệ thống (trung vị `bottom − ground_z` từ **+0,39 m đến +0,50 m** ở `r0_L1/L3/L4/L5`), khiến **194/238 (81,5%)** dòng audit Vòng 1 là `E2` và **86/92 (93,5%)** ca K1 bỏ lọt cũng là `E2`. Sau khi siết `DX-01` (≤ 0,20 m) và bật cổng QC `R_DAY` ở Vòng 2, lỗi `E2` lọt kiểm giảm từ **194** xuống **15** (**−92,3%**) và về **0 cờ `R_DAY`** trên toàn bộ 813 cuboid v1.
