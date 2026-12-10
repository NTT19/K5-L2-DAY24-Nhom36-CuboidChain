# Guideline v1 · Nhóm 36 · Day 24 Cuboid

Phạm vi nghiệm thu: 5 lớp `Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`; bắt buộc với cuboid có tâm `(x, y)` trong bán kính **50 m** (siết riêng dung sai kích thước ở dải **≤ 30 m** theo `DX-03`).

Quy ước: `x, y` là tâm mặt bằng; `z` là cao độ **tâm** hộp nên đáy = `z - h/2`, đỉnh = `z + h/2`; `yaw` tính bằng radian, hướng đầu theo trục dài của hộp. Mọi lượt Vòng 2 bắt buộc chạy cổng QC `ket-qua/checks.py` trước khi bàn giao.

| Rule ID | Tiêu chí đo được (cập nhật v1) | Mã lỗi / mức |
| --- | --- | --- |
| `[R-N36-01]` Hướng đầu | Đối chiếu ảnh camera: lệch yaw ≤ 30° là đúng; 30°–90° là lệch hướng; > 90° là ngược đầu. | `E1` chính / `E1` nặng nếu ngược đầu |
| `[R-N36-02]` Đáy hộp *(cập nhật `DX-01`)* | Đáy `z - h/2` cách mặt đường **≤ 0,20 m** (siết từ 0,30 m); bắt buộc qua cổng QC `R_DAY` trước khi chuyền lượt. | `E2` chính |
| `[R-N36-03]` Kích thước *(cập nhật `DX-03`)* | `l, w, h` nằm trong khoảng Bảng 4.3 với dung sai **±10%** trong bán kính **≤ 30 m** và **±15%** ở dải **30–50 m**; bắt buộc xử lý cờ `R_SIZE`. | `E3` chính |
| `[R-N36-04]` Lớp | Đúng 1 trong 5 lớp: bán tải/van nhỏ = `Car`, xe tải thùng/đầu kéo = `Truck`, xe khách = `Bus`; đi bộ = `Pedestrian`, có xe đạp/xe máy = `Cyclist`. | `E4` chính; nhầm `Pedestrian`↔`Cyclist` = `E4` nặng |
| `[R-N36-05]` Thiếu vật | Vật đủ điểm LiDAR hoặc thấy rõ trên camera trong 50 m phải có hộp; thiếu ≤ 30 m là nặng, 30–50 m là chính. | `E5` nặng / `E5` chính |
| `[R-N36-06]` Hộp ma | Hộp phải có vật thật; < 5 điểm trong hộp hoặc ≥ 80% điểm sát mặt đất/trùng tường/cây phải kiểm camera và xóa nếu là hộp ma. | `E6` chính |
| `[R-N36-07]` Lệch tâm *(cập nhật `DX-02`)* | Với hộp không che khuất có ≥ 15 điểm và cụm điểm phủ đủ hình khối, trung điểm biên cục bộ `(u_min+u_max)/2, (v_min+v_max)/2` lệch tâm hộp **> 0,55 m** (so gold dùng BEV-IoU ∈ [0,5; 0,7)). | `E7` chính |
| `[R-N36-08]` Che khuất | `occluded = 1` khi vật bị che ≥ 15–20% diện tích nhìn thấy; bật/tắt sai so với hình ảnh. | `E8` nhẹ |

## Changelog (v0 → v1)

| Mã đề xuất | Rule ID | Thay đổi đã duyệt | Căn cứ Vòng 1 |
| --- | --- | --- | --- |
| `DX-01` | `[R-N36-02]` | Siết ngưỡng sai số đáy từ `0,30 m` xuống `0,20 m` và bắt buộc qua cổng QC `R_DAY` trước khi chuyền lượt. | 194/238 (81,5%) dòng audit Vòng 1 là `E2`; 86 ca K1 bỏ lọt; `R_DAY` đạt recall 193/194 (99,5%). |
| `DX-02` | `[R-N36-07]` | Nâng cấp `R_CENTER_OFFSET` sang trung điểm biên cục bộ `(u, v)` với ngưỡng `> 0,55 m` thay cho trung vị XY thuần `> 0,35 m`. | Vòng 1 `R_CENTER_OFFSET` báo 1.023 cờ nhưng chỉ khớp 2/1.023 (precision 0,2%) do LiDAR chỉ chiếu 1–2 mặt gần cảm biến. |
| `DX-03` | `[R-N36-03]` | Siết dung sai kích thước xuống `±10%` trong bán kính `≤ 30 m` (giữ `±15%` cho `30–50 m`) trong `R_SIZE`. | Vòng 1 có 19 lỗi `E3` (Pedestrian dài 1,11–1,47 m; Car cao 1,13 m hoặc dài 2,42–2,95 m); `R_SIZE` đạt recall 15/19 (78,9%). |
