# Báo cáo điểm yếu v0 · Nhóm 36

Nguồn số liệu: `ket-qua/audit_log_r1.csv` (238 dòng lỗi đã xác minh), `ket-qua/schedule.csv`, và `ket-qua/audit_report_r1.json`. Phạm vi đo: cuboid có tâm trong bán kính ≤ 50 m trên snapshot lượt Tác giả (`r1_L1_T`: 204, `r1_L2_T`: 70, `r1_L3_T`: 184, `r1_L4_T`: 175, `r1_L5_T`: 203; tổng 836 cuboid). Báo cáo chỉ dùng để chọn hành động cải thiện cá nhân, không xếp hạng thành viên.

## Bảng 1 · Mã lỗi theo tác giả (`nguon_loi=T`)

| Tác giả | Phần việc | Cuboid T (≤ 50 m) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi T | Lỗi T / 10 cuboid |
| --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Hung` | L1 | 204 | 0 | 48 | 6 | 0 | 0 | 0 | 0 | 0 | **54** | **2,65** |
| `Tai` | L2 | 70 | 0 | 2 | 4 | 0 | 0 | 0 | 2 | 0 | **8** | **1,14** |
| `Trang` | L3 | 184 | 0 | 37 | 5 | 0 | 0 | 0 | 0 | 0 | **42** | **2,28** |
| `ManhDo` | L4 | 175 | 0 | 58 | 1 | 0 | 0 | 0 | 0 | 0 | **59** | **3,37** |
| `DucManh` | L5 | 203 | 0 | 49 | 3 | 0 | 0 | 0 | 0 | 0 | **52** | **2,56** |
| **Tổng nhóm** | **L1–L5** | **836** | **0** | **194** | **19** | **0** | **0** | **0** | **2** | **0** | **215** | **2,57** |

*(Ghi chú: 23 dòng `E6` còn lại trong `audit_log_r1.csv` mang `nguon_loi=PL` — hộp ma từ pre-label gốc, tách riêng khỏi lỗi Tác giả theo `scripts/audit_report.py`.)*

## Bảng 2 · Lỗi K1 bỏ lọt (`luot=3`, `nguon_loi ∈ {T, PL}`) và gây thêm (`nguon_loi=K1`)

| Người kiểm K1 | Phần việc K1 Vòng 1 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm (`nguon_loi=K1`) |
| --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Tai` | L1 | 0 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | **24** | 0 |
| `Trang` | L2 | 0 | 2 | 4 | 0 | 0 | 0 | 2 | 0 | **8** | 0 |
| `ManhDo` | L3 | 0 | 11 | 0 | 0 | 0 | 0 | 0 | 0 | **11** | 0 |
| `DucManh` | L4 | 0 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | **26** | 0 |
| `Hung` | L5 | 0 | 23 | 0 | 0 | 0 | 0 | 0 | 0 | **23** | 0 |
| **Tổng nhóm** | **L1–L5** | **0** | **86** | **4** | **0** | **0** | **0** | **2** | **0** | **92** | **0** |

## Bảng 3 · Mục tiêu cá nhân chốt trước Vòng 2

| Thành viên | Điểm yếu có số (Vòng 1) | Chỉ số & đơn vị chung | Vòng 1 | Hành động đo được ở Vòng 2 | Mục tiêu Vòng 2 |
| --- | --- | --- | ---: | --- | ---: |
| `Hung` | 48 lỗi `E2` và 6 lỗi `E3` trên 204 cuboid L1 (54 lỗi T; 23 lỗi `E2` bỏ lọt khi làm K1 L5). | Tổng lỗi T / 10 cuboid (≤ 50 m) | **2,65** | Chạy cổng QC `ket-qua/checks.py` trên `r2_L1_T.csv` trước khi bàn giao, hạ toàn bộ đáy có `|day - ground_z| > 0,20 m` và chỉnh kích thước về dải chuẩn. | **≤ 0,50** |
| `Tai` | 4 lỗi `E3`, 2 lỗi `E2`, 2 lỗi `E7` trên 70 cuboid L2 (8 lỗi T; 24 lỗi `E2` bỏ lọt khi làm K1 L1). | Tổng lỗi T / 10 cuboid (≤ 50 m) | **1,14** | Rà toàn bộ cờ `R_SIZE` và `R_DAY` trên `r2_L2_T.csv` bằng `checks.py` trước khi chuyền K1, sửa triệt để hộp sai kích thước (như `s03f02` ID `3261`, `3368`, `s05f59` ID `3374`). | **≤ 0,40** |
| `Trang` | 37 lỗi `E2` và 5 lỗi `E3` trên 184 cuboid L3 (42 lỗi T; 8 lỗi bỏ lọt khi làm K1 L2). | Tổng lỗi T / 10 cuboid (≤ 50 m) | **2,28** | Áp dụng `guideline_v1.md` và chạy `checks.py` làm cổng QC cho `r2_L3_T.csv`, kiểm tra lại từng cờ `R_DAY` và `R_SIZE` ở view Side/Front trước khi khóa lượt T. | **≤ 0,50** |
| `ManhDo` | 58 lỗi `E2` và 1 lỗi `E3` trên 175 cuboid L4 (59 lỗi T; 11 lỗi `E2` bỏ lọt khi làm K1 L3). | Tổng lỗi T / 10 cuboid (≤ 50 m) | **3,37** | Chạy `checks.py` trên `r2_L4_T.csv` trước khi xuất, hạ toàn bộ đáy lệch nền > 0,20 m và kiểm lại kích thước Pedestrian/Car trong bán kính 30 m. | **≤ 0,60** |
| `DucManh` | 49 lỗi `E2` và 3 lỗi `E3` trên 203 cuboid L5 (52 lỗi T; 26 lỗi `E2` bỏ lọt khi làm K1 L4). | Tổng lỗi T / 10 cuboid (≤ 50 m) | **2,56** | Bắt buộc qua cổng QC `checks.py` trên `r2_L5_T.csv`, xử lý hết cờ `R_DAY` (> 0,20 m) và `R_SIZE` trước khi chuyền sang K1. | **≤ 0,50** |

## Bảng 4 · Lỗi lặp lại và đề xuất đổi quy tắc

| Mã lỗi | Số lần Vòng 1 | Quy tắc liên quan | Mã đề xuất (`cr_form.csv`) |
| --- | ---: | --- | --- |
| `E2` (Đáy lệch mặt đường) | 194 | `[R-N36-02]` Đáy hộp | `ĐX-01` |
| `E7` (Cờ lệch tâm `R_CENTER_OFFSET` báo nhầm do LiDAR 1 mặt) | 1023 cờ / 2 lỗi thật | `[R-N36-07]` Lệch tâm | `ĐX-02` |
| `E3` (Kích thước ngoài dải lớp / hộp Car-Pedestrian) | 19 | `[R-N36-03]` Kích thước | `ĐX-03` |
