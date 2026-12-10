# Báo cáo script QC · Nhóm 36

Script [ket-qua/checks.py](checks.py) gồm **7 luật** (3 luật gốc `R_DAY`, `R_SIZE`, `R_PTS` và 4 luật nhóm viết thêm: `R_DUPLICATE`, `R_GROUND_GHOST`, `R_CENTER_OFFSET`, `R_YAW_PCA`). Đánh giá được chạy bằng `scripts/script_eval.py` trên các snapshot trước khi sửa (`_T` và `_K1`, không chạy trên `_K2` đã sửa) theo cả hai vòng.

## 1. Số cờ sơ bộ trên 5 snapshot gốc (`r0_L1..L5`, bản v0)

| Luật | Mã lỗi | Điều kiện bản v0 → cập nhật bản v1 (`cr_form.csv`) | r0 L1 (207) | r0 L2 (195) | r0 L3 (186) | r0 L4 (184) | r0 L5 (204) |
| --- | :---: | --- | ---: | ---: | ---: | ---: | ---: |
| `R_DAY` | `E2` | Đáy lệch mặt đường > 0,30 m → siết **> 0,20 m** (`DX-01`) | 87 | 80 | 65 | 78 | 77 |
| `R_SIZE` | `E3` | Ngoài Bảng 4.3 ±15% → siết **±10% trong ≤ 30 m** (`DX-03`) | 7 | 2 | 5 | 2 | 3 |
| `R_PTS` | `E6` | Dưới 5 điểm LiDAR trong hộp | 3 | 7 | 3 | 7 | 0 |
| `R_DUPLICATE` | `E6` | Tâm gần nhau, Δz ≤ 0,30 m, tỷ lệ thể tích ≥ 0,60 | 0 | 0 | 0 | 0 | 0 |
| `R_GROUND_GHOST` | `E6` | ≥ 5 điểm và ≥ 80% điểm cách mặt đường ≤ 0,25 m | 2 | 1 | 1 | 3 | 3 |
| `R_CENTER_OFFSET` | `E7` | Trung vị XY > 0,35 m → **trung điểm biên (u,v) > 0,55 m** (`DX-02`) | 122 | 119 | 120 | 108 | 124 |
| `R_YAW_PCA` | `E1` | Xe không che ≥ 20 điểm, trục PCA lệch trục hộp > 30° | 16 | 18 | 11 | 9 | 17 |
| **Tổng cờ** | | | **237** | **227** | **205** | **207** | **224** |

## 2. Đánh giá Recall & Precision theo mã lỗi (có tử số / mẫu số)

### Vòng 1 (`ket-qua/script_eval_r1.json` · 10 snapshot `r1_L1..L5_T/K1`, 238 dòng audit so được)

| Mã lỗi | Khớp / Audit so được | Recall V1 | Khớp / Cờ duy nhất | Precision tối thiểu V1 | Nhận xét |
| :---: | :---: | ---: | :---: | ---: | --- |
| `E1` | `0 / 0` | `null` | `0 / 98` | `0,000` | Mẫu số audit = 0 (không phát sinh lỗi ngược đầu xác nhận trong V1); 98 cờ PCA cần đối chiếu camera. |
| `E2` | `193 / 194` | **0,995** | `193 / 307` | **0,629** | Luật mạnh nhất V1 (`R_DAY`), bắt gần như trọn vẹn lỗi đáy lệch nền. |
| `E3` | `15 / 19` | **0,789** | `15 / 22` | **0,682** | 4 ca không khớp là chỉnh tinh kích thước Car ở L2 vẫn nằm trong dung sai ±15% của v0. |
| `E6` | `22 / 23` | **0,957** | `22 / 27` | **0,815** | `R_GROUND_GHOST` đạt `8/8 (1,000)` và `R_PTS` đạt `14/19 (0,737)`. |
| `E7` | `2 / 2` | **1,000** | `2 / 1023` | **0,002** | Cờ nhầm rất lớn do LiDAR chỉ chiếu 1–2 mặt gần xe → đề xuất `DX-02`. |
| **Tổng V1** | **`232 / 238`** | **0,975** | **`232 / 1477`** | **0,157** | Recall toàn cục đạt 97,5%; precision thấp chủ yếu do 1.023 cờ `R_CENTER_OFFSET` bản v0. |

### Vòng 2 (`ket-qua/script_eval_r2.json` · 10 snapshot `r2_L1..L5_T/K1` với `checks.py` v1, 19 dòng audit so được)

| Mã lỗi | Khớp / Audit so được | Recall V2 | Khớp / Cờ duy nhất | Precision tối thiểu V2 | Thay đổi so với V1 |
| :---: | :---: | ---: | :---: | ---: | --- |
| `E1` | `0 / 0` | `null` | `0 / 106` | `0,000` | Mẫu số audit = 0 (giữ nguyên hướng đã kiểm camera). |
| `E2` | `15 / 15` | **1,000** | `15 / 20` | **0,750** | Số cờ `R_DAY` giảm **93,5%** (307 → 20), precision tăng từ 0,629 lên **0,750**. |
| `E3` | `4 / 4` | **1,000** | `4 / 4` | **1,000** | Số cờ `R_SIZE` giảm **81,8%** (22 → 4), đạt recall và precision **100%**. |
| `E6` | `0 / 0` | `null` | `0 / 10` | `0,000` | Mẫu số audit = 0; 10 cờ trên 2 lượt là 5 hộp xe/người ở xa 27–42 m ít điểm LiDAR được giữ lại. |
| `E7` | `0 / 0` | `null` | `0 / 285` | `0,000` | Sau `DX-02`, số cờ `R_CENTER_OFFSET` giảm **72,1%** (1.023 → 285). |
| **Tổng V2** | **`19 / 19`** | **1,000** | **`19 / 425`** | **0,045** | Tổng cờ toàn nhóm giảm **71,2%** (1.477 → 425); trên bản khóa v1 (`r2_*_K2`) còn **0 cờ `R_DAY`**, **0 cờ `R_SIZE`**, **0 cờ `R_GROUND_GHOST`**. |

## 3. Bảng số cờ theo từng luật (Vòng 1 → Vòng 2)

| Luật | V1: Khớp / Cờ | V1: Precision tối thiểu | V2: Khớp / Cờ | V2: Precision tối thiểu |
| --- | :---: | ---: | :---: | ---: |
| `R_DAY` | `193 / 307` | 0,629 | `15 / 20` | **0,750** |
| `R_SIZE` | `15 / 22` | 0,682 | `4 / 4` | **1,000** |
| `R_GROUND_GHOST` | `8 / 8` | **1,000** | `0 / 0` | `null` |
| `R_PTS` | `14 / 19` | 0,737 | `0 / 10` | 0,000 |
| `R_DUPLICATE` | `0 / 0` | `null` | `0 / 0` | `null` |
| `R_CENTER_OFFSET` | `2 / 1023` | 0,002 | `0 / 285` | 0,000 |
| `R_YAW_PCA` | `0 / 98` | 0,000 | `0 / 106` | 0,000 |

## 4. Minh họa 3 ví dụ cờ đúng & 2 ví dụ cờ nhầm (từ dữ liệu thật `flags_eval_r1.csv`)

### 3 ví dụ cờ đúng (`khop_audit=1`)
1. **`R_GROUND_GHOST` (`E6`) — `r1_L1_T.csv`, `s03f52`, hộp `p12` (`Car`):** Hộp có 24 điểm nhưng ≥ 80% điểm nằm sát mặt đường (`z <= ground + 0,25 m`), không có thân xe; K1 xác nhận hộp ma và xóa (`nguon_loi=PL`). *(Tương tự ca `s02f33` hộp `11` ở `r0_L4` đã xác minh qua `cam06` chỉ có gốc cây/bụi cây.)*
2. **`R_SIZE` (`E3`) — `r1_L1_T.csv`, `s03f38`, hộp `p20` (`Car`):** Chiều dài hộp chỉ `3,20 m` (ngắn hơn dải chuẩn `Car` 3,8–5,3 m ±15% = 3,23 m); K1 chỉnh về dải chuẩn và hạ đáy khớp mặt đường.
3. **`R_DAY` (`E2`) — `r1_L1_K1.csv`, `s01f19`, hộp `p18` (`Car`):** Đáy hộp lơ lửng cao hơn mặt đường ước lượng quá 0,30 m; K2 phát hiện và hạ đáy chạm nền LiDAR.

### 2 ví dụ cờ nhầm (`khop_audit=0`)
1. **`R_CENTER_OFFSET` (`E7`) — `r1_L1_K1.csv`, `s01f19`, hộp `p1` (`Car`):** Xe ở rất gần cảm biến (`4,8 m`), LiDAR chỉ quét dày một sườn xe nên trung vị XY lệch tâm > 0,35 m dù hộp đã ôm đúng thân xe; đây là căn cứ trực tiếp cho `DX-02`.
2. **`R_PTS` (`E6`) — `r1_L4_K1.csv`, `s02f30`, hộp `109` (`Car`):** Xe ở khoảng cách xa `42,3 m` bị che một phần nên chỉ còn 1 điểm LiDAR trong hộp; không phải hộp ma nên được giữ lại sau khi kiểm tra bối cảnh.

## 5. Tác động của Cổng QC ở Vòng 2

- Trước khi chuyền máy ở Vòng 2, toàn bộ 5 phần việc chạy `checks.py` v1 (cập nhật `DX-01`, `DX-02`, `DX-03`).
- Số lỗi Tác giả (`nguon_loi=T`) lọt sang kiểm duyệt giảm **91,2%** (từ **215** xuống **19**), số lỗi K1 bỏ lọt giảm **94,6%** (từ **92** xuống **5**), và **19/19 (100%)** lỗi còn lại ở Vòng 2 đều được cổng QC gắn cờ trước (`co_bi_script_co=co`).
- Trên bản nhãn v1 đã khóa (`r2_L1..L5_K2.csv`, 813 cuboid ≤ 50 m), số cờ `R_DAY`, `R_SIZE`, `R_GROUND_GHOST` và `R_DUPLICATE` đều về **0**.
