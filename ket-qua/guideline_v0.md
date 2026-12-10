# Guideline gán nhãn Cuboid 3D · v0 (Nhóm 36 · K5-L2)

- **Phạm vi:** 5 lớp cố định `Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`; gán mọi vật đủ điều kiện trong bán kính **`≤ 50 m`** tính từ tâm cảm biến LiDAR (`sqrt(x² + y²) ≤ 50 m`).
- **Định dạng CVAT 3D:** Dùng cuboid **Shape** (không tạo Track, không nội suy). Mọi quyết định hướng/lớp phải kiểm chéo **4 góc nhìn LiDAR (Top / Side / Front / 3D) + ảnh camera**.

## 1. Quy tắc đo được (Rule ID)

| Rule ID | Chủ đề | Tiêu chí đo được bắt buộc |
| --- | --- | --- |
| `R-N36-01` | **Đáy chạm đường (`E2`)** | Đáy hộp `z - h/2` phải tiếp xúc hàng điểm mặt đường, sai số **`≤ 0,30 m`** (mục tiêu Gold `≤ 0,20 m`). Khi chỉnh ở view **Side**, kéo **trong lòng hộp** để hạ/nâng cả khung, không kéo riêng cạnh đáy. |
| `R-N36-02` | **Kích thước & tâm (`E3`, `E7`)** | Kích thước `(l, w, h)` nằm trong dải Bảng 4.3 (`±15%`): `Car` `(3.8–5.3, 1.7–2.1, 1.4–2.1 m)`, `Truck` `(2.0–16.0, 1.5–2.6, 0.8–4.1 m)`, `Bus` `(10.0–18.5, 2.5–3.1, 3.0–3.5 m)`, `Cyclist` `(1.6–3.5, 0.5–1.5, 1.4–2.0 m)`, `Pedestrian` `(0.3–0.9, 0.3–0.9, 0.9–1.95 m)`. Hộp không cắt thân vật, tâm lệch cụm điểm **`≤ 0,30 m`** (`BEV-IoU ≥ 0,70`). |
| `R-N36-03` | **Hướng đầu xe (`E1`)** | Xoay mũi tên hướng ở view **Top** chỉ đúng **đầu vật** sau khi đối chiếu đèn pha/đèn hậu và hướng chuyển động trên ảnh camera. Sai lệch mục tiêu **`≤ 30°`**; lệch `30°–90°` là `E1` mức `chính`; lệch **`> 90°` (ngược đầu)** là `E1` mức **`nặng`**. |
| `R-N36-04` | **Che khuất (`E8`)** | Gán `occluded=1` khi vật bị che mất **`≥ 30%`** thân trên camera hoặc mất hẳn một mặt cụm điểm LiDAR (vẫn giữ kích thước chuẩn của cả vật thật, không co hộp theo phần lộ); ngược lại gán `occluded=0`. |
| `R-N36-05` | **Thưa điểm & vật bỏ sót (`E5`, `E6`)** | Vật có **`≥ 5` điểm LiDAR** trong hộp hoặc **nhìn thấy rõ trên camera** trong `50 m` đều phải gán hộp (bỏ sót ở `≤ 30 m` là `E5` mức **`nặng`**, `30–50 m` là `chính`). Không gán hộp cho cụm `< 5` điểm không thấy trên camera, tường, cây hoặc mặt đường (`E6`). |
| `R-N36-06` | **Ranh giới lớp (`E4`)** | Xe bán tải/SUV/sedan/hatchback gán **`Car`**; xe tải thùng/xe van chở hàng có khoang hàng rời hoặc thân cao `> 2,1 m` gán **`Truck`**; xe buýt chở khách dài `≥ 10 m` gán **`Bus`**. Người đang ngồi/đạp trên xe đạp hoặc xe máy gán **`Cyclist`** (gồm cả người + xe); người đi bộ hoặc dắt bộ đứng cạnh xe gán **`Pedestrian`** (nhầm `Pedestrian ↔ Cyclist` là `E4` mức **`nặng`**). |

## 2. Bảng mã lỗi chung (`E1–E8`)

| Mã | Lỗi | Ngưỡng nhận diện | Mức mặc định |
| --- | --- | --- | --- |
| `E1` | Sai hướng (`yaw`) | Lệch `> 90°` (ngược đầu) = `nặng`; `30°–90°` = `chính` | `nặng` / `chính` |
| `E2` | Sai đáy `z` | Đáy lơ lửng hoặc chìm `> 0,30 m` so với mặt đường | `chính` |
| `E3` | Sai kích thước | Dài/rộng/cao lệch `> 15%` hoặc ngoài dải `R-N36-02` | `chính` |
| `E4` | Sai lớp | Nhầm `Car/Truck/Bus` (`chính`); nhầm `Pedestrian ↔ Cyclist` (`nặng`) | `nặng` / `chính` |
| `E5` | Thiếu vật | Vật đủ điều kiện `R-N36-05` không có hộp (`≤ 30 m` = `nặng`; `30–50 m` = `chính`) | `nặng` / `chính` |
| `E6` | Hộp ma / trùng | Hộp không có vật thật (`< 5` điểm, nền/cây/tường) hoặc hai hộp chồng `BEV-IoU > 0,30` | `chính` |
| `E7` | Lệch tâm | Tâm hộp lệch cụm điểm `> 0,30 m` (Gold: `0,50 ≤ BEV-IoU < 0,70`) | `chính` |
| `E8` | Sai `occluded` | Gán sai `0/1` so với `R-N36-04` | `nhẹ` / `chính` |

*Mọi đề xuất thay đổi quy tắc sau vòng 1 phải gửi qua `ket-qua/cr_form.csv` (`ĐX-01…`) và chỉ áp dụng ở vòng 2 khi `trang_thai=da_duyet`.*
