# Báo cáo lỗi model · Nhóm 062

## 1. Tóm tắt

Báo cáo sau sửa vẫn phát hiện lỗi lặp theo lô ở cả sáu lô. Các nhóm lỗi chính là lệch độ cao `L-Z`, lệch vị trí `L-XY`, ngược hướng `L-YAW`, sai kích thước `L-SIZE` và lỗi khác `L-OTHER`. Kết quả hiện tại được dùng để mở phiếu cho đội model; chưa kết luận nguyên nhân cảm biến khi chưa có bằng chứng calibration. Các box đã được ghi nhận trong `fix_log.csv` chỉ là các box người review xác nhận cần loại/sửa.

## 2. Lỗi theo class × khoảng cách × batch

Khoảng cách chi tiết theo frame/box chưa có trong log hiện tại; bảng dưới ghi nhận phạm vi batch/class đã bị cờ để tránh suy diễn khoảng cách.

| Batch | Class/phạm vi | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car/Cyclist/Pedestrian | chưa tách | chưa tách | chưa tách | batch_report_sau_sua.json |
| lo2 | Car/Truck/Cyclist/Pedestrian | chưa tách | chưa tách | chưa tách | batch_report_sau_sua.json |
| lo3 | Car/Cyclist/Pedestrian | chưa tách | chưa tách | chưa tách | batch_report_sau_sua.json |
| lo4 | Car/Cyclist/Pedestrian | chưa tách | chưa tách | chưa tách | batch_report_sau_sua.json |
| lo5 | Car/Cyclist/Pedestrian | chưa tách | chưa tách | chưa tách | batch_report_sau_sua.json |
| lo6 | Car/Cyclist | chưa tách | chưa tách | chưa tách | batch_report_sau_sua.json |

## 3. Nguyên nhân gốc giả thuyết

| Batch | Nguyên nhân | Bằng chứng |
|---|---|---|
| lo1–lo6 | model | Các cảnh báo lặp theo class/lô trong `batch_report_sau_sua.json`; cần xác minh thêm bằng CVAT trước khi kết luận cảm biến. |

## 4. So với Day 24

Các lỗi hiện tại là lỗi lặp ở cấp batch, khác với lỗi đơn lẻ của từng box ở Day 24. Vì vậy cần sửa theo phép biến đổi cả lô hoặc trả về đội model, thay vì sửa thủ công từng box mà không kiểm tra nguyên nhân.

## 5. Chưa xem

Chưa có bằng chứng đủ để phân tích theo khoảng cách và xác minh lại toàn bộ 437 cờ box còn lại. Các kết luận về class Cyclist/Pedestrian bị nhầm với thực vật và Car bị thừa cần được xem trực tiếp trong CVAT trước khi đóng phiếu.
