# Kế hoạch kiểm định · Nhóm 062

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- **H1:** Một hoặc nhiều lô có lỗi độ cao lặp theo class, do median `z - h/2` lệch khỏi đáy tham chiếu. Bác bỏ nếu median của từng class lệch không quá 0,25 m và không khác rõ các lô còn lại.
- **H2:** Một hoặc nhiều lô có lỗi kích thước lặp theo class, do median dài/rộng/cao hoặc tỷ lệ nằm trong Bảng 4.3 bất thường. Bác bỏ nếu tỷ lệ nằm trong bảng không thấp hơn các lô cùng class và không có median vượt ngưỡng 15%.
- **H3:** Một hoặc nhiều lô có lỗi lệch vị trí trên mặt bằng, do tâm box lệch tâm điểm LiDAR bên trong. Bác bỏ nếu median độ lệch không quá 0,30 m và không có cảnh báo lặp theo class.
- **H4:** Cảnh báo Cyclist quay ngược có thể là dấu hiệu lỗi yaw của cả lô, nhưng không kết luận chỉ từ script. Bác bỏ nếu tỷ lệ Cyclist lệch yaw >135° so với Car gần nhất trong 8 m không cao hơn các lô khác; mọi cảnh báo phải xem camera ít nhất 2 lần.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box (`z - h/2`) | Car, Truck, Bus, Cyclist, Pedestrian | Đáy tham chiếu trong README | Lệch >0,25 m với tối thiểu 5 box/class |
| Trung vị dài/rộng/cao | Từng class trong từng lô | Bảng 4.3 và các lô khác | Median ngoài khoảng hợp lý hoặc lệch >15% |
| Tỷ lệ box trong Bảng 4.3 | Từng class | Bảng 4.3 và các lô khác | Thấp rõ rệt hơn các lô cùng class |
| Độ lệch tâm box - tâm điểm LiDAR | Từng class | `ctx.points_in(box)` và các lô khác | Median >0,30 m hoặc lặp theo class |
| Tỷ lệ Cyclist quay ngược | Cyclist có Car gần nhất trong 8 m | `ctx.neighbors(box, 8)` và camera | >135° và cao hơn rõ rệt các lô khác |
| Tỷ lệ cảnh báo E1–E8 | Từng mã lỗi theo lô/class | Các lô còn lại | Cảnh báo lặp theo class, sau đó phải xác minh bằng CVAT |

## 3. Ngân sách 40 lần mở box

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 3 | 2 | 1 | 6 |
| lo2 | 0 | 3 | 2 | 2 | 7 |
| lo3 | 0 | 3 | 2 | 2 | 7 |
| lo4 | 0 | 3 | 2 | 2 | 7 |
| lo5 | 0 | 3 | 2 | 2 | 7 |
| lo6 | 0 | 3 | 2 | 1 | 6 |
| **Cộng** | **0** | **18** | **12** | **10** | **40** |

Cách rút box: mỗi lô mở tối đa 3 box bị cảnh báo mạnh nhất ở vòng 2, ưu tiên khác frame/class; sau khi sửa mở ít nhất 2 box khác để xác minh ở vòng 3. Dùng các lượt dự phòng khi cần xác nhận cảnh báo chưa đủ bằng chứng hoặc lỗi mới phát hiện. Các box ngẫu nhiên dùng seed nhóm `062`. Mỗi lượt mở ghi `opened=Y` và mã vai thực tế trong `audit_log.csv`; chạy script và QC không trừ ngân sách này.

## 4. Khi nào dừng, khi nào kết luận

- Script cảnh báo một lô: mở tối đa 3 box để xác nhận; xem view bên và camera khi cảnh báo liên quan yaw, độ cao hoặc vật bị che.
- Chỉ sửa cả lô khi có lỗi lặp trên nhiều box cùng class và có bằng chứng số liệu so với Bảng 4.3, mặt đất, điểm LiDAR hoặc lô khác.
- Sau sửa phải mở ít nhất 2 box khác, chạy lại `batch_checks.py`, rồi ghi chỉ số trước/sau vào `fix_log.csv`.
- Coi lô không có lỗi hàng loạt khi cảnh báo không lặp trên cùng class, hoặc khác biệt được giải thích bởi model/cảnh vật và mẫu xem không xác nhận lỗi.
- Kết luận là lỗi hàng loạt khi `batch_report_sau_sua.json` vẫn cảnh báo cùng một mã `L-*` trên một class có đủ box, độ lệch rõ hơn các lô khác, hoặc QC xác nhận lỗi lặp.
- Không kết luận lỗi cả lô chỉ từ một box, một cảnh báo ít bằng chứng, hoặc lỗi xuất hiện tương tự ở các lô khác của cùng model.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

-
