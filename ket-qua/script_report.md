# Báo cáo script QC · Nhóm 36

Bản thử trên 186 hộp snapshot gốc L3, 184 hộp snapshot gốc L4 xuất từ CVAT và 204 hộp snapshot gốc L5. Một hộp có thể phát nhiều cờ. Các cờ cần được đối chiếu với LiDAR và camera trước khi sửa hộp.

| Luật | Cờ | Điều kiện | r0 L3 | r0 L4 | r0 L5 |
| --- | --- | --- | ---: | ---: | ---: |
| `R_DAY` | E2 | Đáy lệch mặt đường ước lượng quá 0,30 m | 65 | 78 | 77 |
| `R_SIZE` | E3 | Kích thước ngoài dải lớp với dung sai ±15% | 5 | 2 | 3 |
| `R_PTS` | E6 | Dưới 5 điểm trong hộp | 3 | 7 | 0 |
| `R_DUPLICATE` | E6 | Tâm gần nhau theo bề rộng hộp, z lệch ≤ 0,30 m và tỷ lệ thể tích ≥ 0,60 | 0 | 0 | 0 |
| `R_GROUND_GHOST` | E6 | Có ≥ 5 điểm và ≥ 80% điểm cách mặt đường không quá 0,25 m | 1 | 3 | 3 |
| `R_CENTER_OFFSET` | E7 | Hộp không che khuất có ≥ 15 điểm, trung vị XY lệch tâm quá 0,35 m | 120 | 108 | 124 |
| `R_YAW_PCA` | E1 | Xe không che khuất có ≥ 20 điểm và trục PCA rõ, lệch trục hộp quá 30° | 11 | 9 | 17 |
| **Tổng cờ** | | | **205** | **207** | **224** |

Tâm cụm điểm có thể lệch vì LiDAR chủ yếu thấy bề mặt hướng về cảm biến. Trục PCA chỉ cho biết trục dài của cụm điểm. Dùng ảnh camera để xác nhận đầu xe cho ca E1.

## Đánh giá theo audit và tác động cổng QC

Lượt Tác giả L4 đã bỏ 11 hộp E6 và thêm 2 Bus bị thiếu E5. Chạy script trên `r1_L4_T.csv` ra 181 cờ trên 175 cuboid, so với 207 cờ trên 184 cuboid ở `r0_L4.csv`. Đây là số cờ trước kiểm K1. Trường hợp `s02f33` hộp 11 là ví dụ đã kiểm từ `r0`: luật `R_GROUND_GHOST` gắn E6 và camera `cam06` xác nhận vùng hộp chỉ có gốc cây, bụi cây.

Chờ nhật ký thật và snapshot trước lượt kiểm (`_T`, `_K1`) của cả hai vòng. Báo theo mã lỗi với recall `số cờ khớp / số lỗi audit so được` và precision `số cờ khớp / số cờ duy nhất`. Mẫu số bằng 0 thì ghi `null`. Mở cờ chưa khớp bằng `scripts/bev_viz.py` và ghi kết quả xác minh trước khi chốt ví dụ cờ đúng, cờ nhầm và tác động của cổng QC.
