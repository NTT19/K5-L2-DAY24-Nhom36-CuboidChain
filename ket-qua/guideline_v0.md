# Guideline v0 · Nhóm 36 · Day 24 Cuboid

Phạm vi nghiệm thu: 5 lớp `Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`; chỉ bắt buộc với cuboid có tâm `(x, y)` trong bán kính **50 m**. Ngoài 50 m không bắt buộc, nhưng nếu đã vẽ thì phải đúng lớp và hình học.

Quy ước: `x, y` là tâm mặt bằng; `z` là cao độ **tâm** hộp nên đáy = `z - h/2`, đỉnh = `z + h/2`; `yaw` tính bằng radian, hướng đầu theo trục dài của hộp. Dùng đúng tên lớp trong CVAT.

| Rule ID | Tiêu chí đo được | Mã lỗi / mức |
| --- | --- | --- |
| `[R-N36-01]` Hướng đầu | Đối chiếu ảnh camera: lệch yaw ≤ 30° là đúng; 30°–90° là lệch hướng; > 90° là ngược đầu. | `E1` chính / `E1` nặng nếu ngược đầu |
| `[R-N36-02]` Đáy hộp | Đáy `z - h/2` cách mặt đường ≤ 0,3 m; kiểm bằng view Side/Front và hàng điểm nền. | `E2` chính |
| `[R-N36-03]` Kích thước | `l, w, h` nằm trong khoảng Bảng 4.3 và lệch ≤ 15% so với vật thật; Car/Truck/Bus ưu tiên kích thước điển hình. | `E3` chính |
| `[R-N36-04]` Lớp | Đúng 1 trong 5 lớp. Ranh giới: bán tải/van nhỏ = `Car`, xe tải thùng/đầu kéo = `Truck`, xe khách = `Bus`; đi bộ = `Pedestrian`, có xe đạp/xe máy = `Cyclist`. | `E4` chính; nhầm `Pedestrian`↔`Cyclist` = `E4` nặng |
| `[R-N36-05]` Thiếu vật | Vật đủ điểm LiDAR hoặc thấy rõ trên camera trong 50 m phải có hộp; thiếu ≤ 30 m là nặng, 30–50 m là chính. | `E5` nặng / `E5` chính |
| `[R-N36-06]` Hộp ma | Hộp phải có vật thật; < 5 điểm trong hộp hoặc ≥ 80% điểm sát mặt đất/trùng tường/cây thì kiểm camera trước khi xóa. | `E6` chính |
| `[R-N36-07]` Lệch tâm | Tâm cụm điểm trong hộp lệch tâm `(x, y)` > 0,35 m với hộp ≥ 15 điểm; so gold dùng BEV-IoU ∈ [0,5; 0,7). | `E7` chính |
| `[R-N36-08]` Che khuất | `occluded = 1` khi vật bị che ≥ 15–20% diện tích nhìn thấy; bật/tắt sai so với hình ảnh. | `E8` nhẹ |

Ghi chú: v0 dùng chung mã `E1–E8`, chưa thêm `E9/E10`. Ca mơ hồ do đề xuất đổi quy tắc đang chờ duyệt phải đánh dấu `ambiguous_pending=yes` trong nhật ký/QC.
