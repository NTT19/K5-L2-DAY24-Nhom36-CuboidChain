# Quyết định nghiệm thu Phiếu QC 5 · Nhóm 36

## 1. Thông tin lô đã khóa (bản nhãn v1)

- **Mã lô & nhóm:** `DAY24-NHOM36-V1` · Nhóm 36 · Lớp K5 - L2
- **Bộ snapshot v1 đã khóa:** `ket-qua/snapshots/r2_L1_K2.csv` … `r2_L5_K2.csv` (**813 cuboid ≤ 50 m** trên 30 frame; tổng 814 dòng gồm 1 hộp > 50 m ở L2)
- **Mã băm SHA256 bộ snapshot v1:** `9fa78198102b4532c936271b0f4487cb12900553ce4e48a91bba646ed4b0444b`
- **Phiên bản guideline:** `ket-qua/guideline_v1.md` (áp dụng `DX-01`, `DX-02`, `DX-03`)
- **Seed bốc mẫu tái lập:** `36024`
- **Người ký & vai trò:** `Tai` (Nguyễn Thành Tài · QA Lead) & `ManhDo` (Đỗ Phương Mạnh · Audit Lead) · `2026-12-10`

## 2. Tổng hợp số liệu khớp Phiếu QC 5 (`docs/qc5.html`)

| Hạng mục kiểm định | Giá trị thực tế | Ngưỡng yêu cầu | Trạng thái |
| :--- | :---: | :---: | :---: |
| Đối chiếu đúng phiên bản v1 & phạm vi 50 m | Đã đối chiếu (`yes`) | Bắt buộc `yes` | Đạt |
| Số cuboid duy nhất đã kiểm (`ket-qua/qc5.csv`) | **60** | ≥ 60 | Đạt |
| Số cuboid ở phần việc ít mẫu nhất (`L1..L5`) | **12** *(12/phần việc)* | ≥ 10 | Đạt |
| Số cuboid thuộc frame dày/khó (frame bẫy) | **26** | ≥ 6 | Đạt |
| Độ phủ lớp `Truck`/`Bus` và dải `30–50 m` | **2 Bus**, **34 hộp 30–50 m** (`yes`) | ≥ 1 Truck/Bus & có 30–50 m | Đạt |
| Lỗi nặng trong mẫu cuboid | **0 / 60** (0,0%) | 0 | Đạt |
| Lỗi chính trong mẫu cuboid | **0 / 60** (0.00%) | ≤ 5,0% (≤ 3/60) | Đạt |
| Lỗi nhẹ / Ca chờ phân xử (`ambiguous_pending`) | **0** nhẹ / **0** chờ | 0 ca chờ | Đạt |
| Quét frame tìm thiếu vật `E5` (`ket-qua/qc5-frames.csv`) | **5 / 5 frame** *(1/phần việc)* | ≥ 1 frame/phần việc | Đạt |
| Phát hiện `E5` nặng (≤ 30 m) / chính (30–50 m) / chờ | **0 / 0 / 0** | 0 E5 nặng | Đạt |

## 3. Phân bổ mẫu & frame quét theo phần việc

| Phần việc | Tác giả | Cuboid v1 (≤ 50 m) | Mẫu QC 5 (`qc5.csv`) | Frame dày ưu tiên | Frame quét E5 (`qc5-frames.csv`) | Người kiểm chéo frame |
| :---: | :---: | ---: | ---: | :---: | :---: | :---: |
| `L1` | `Hung` | 199 | 12 | `s05f51` | `s04f21` (25 hộp) | `Tai` |
| `L2` | `Tai` | 69 | 12 | `s03f19` | `s03f33` (3 hộp) | `Trang` |
| `L3` | `Trang` | 179 | 12 | `s05f47` | `s04f17` (21 hộp) | `ManhDo` |
| `L4` | `ManhDo` | 166 | 12 *(gồm 2 Bus)* | `s03f32` | `s02f30` (19 hộp) | `DucManh` |
| `L5` | `DucManh` | 200 | 12 | `s01f44` | `s04f33` (22 hộp) | `Hung` |

## 4. Kết luận nghiệm thu (theo 6 bước luật `docs/qc5.html`)

> **QUYẾT ĐỊNH: `Release`**
>
> Đủ mẫu và độ phủ (60 cuboid duy nhất, 12 hộp/phần việc, 26 hộp tại frame dày, 2 Bus và 34 hộp dải 30–50 m; 5/5 frame quét E5 phủ đủ 5 phần việc), không có lỗi nặng (`0/60` cuboid, `0/5` frame) hoặc ca chờ phân xử (`0`), tỷ lệ lỗi chính trong mẫu là **0/60 (0.00%) ≤ 5%** (khoảng tin cậy Wilson 95%: **0.0%–6.0%**). Bản nhãn v1 đủ điều kiện khóa và chuyển sang bước đối chiếu Gold ẩn.
