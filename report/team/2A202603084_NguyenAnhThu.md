# Báo cáo cá nhân · Nguyễn Anh Thư · P2

## Phần việc

Phụ trách script `batch_checks.py`, kiểm tra số liệu và hỗ trợ sửa lô; audit lo3/lo4 ở vòng 1.

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
|---|---|---|---|
| T1 · Frame đo mốc đối chiếu | Cần dùng median theo class và không gộp các class khác kích thước | Báo cáo có các mốc base/size/XY riêng | Kiểm tra ngưỡng với mẫu box thực tế |
| Lô vòng 1: lo3, lo4 | lo3 có L-Z/L-YAW; lo4 có L-Z/L-SIZE/L-OTHER | Các evidence trong `batch_report_sau_sua.json` có median và rate | Mở camera để phân biệt lỗi model và lỗi lẻ |
| Lô vòng 2: lo1, lo2 | lo1 còn L-Z/L-XY; lo2 còn L-XY | Cảnh báo được xuất theo mã L-* | Kiểm tra các cảnh báo có lặp ở model khác không |
| Lô vòng 3: lo5, lo6 | Sau sửa vẫn còn cảnh báo | Báo cáo sau sửa còn L-SIZE ở lo5 và L-Z ở lo6 | Cần QC đủ mẫu trước khi đổi quyết định |
| Một cảnh báo script có thể nhầm | L-XY có thể bị ảnh hưởng bởi hình dạng point cloud | median lệch không tự chứng minh box sai | Dùng view Top và camera để xác minh |
| Một box phải xem kỹ lại | Box Car ngoài khoảng kích thước tham chiếu | lo4 có `in_range_rate_car=0.0` | Kiểm tra trước khi áp dụng co giãn cả lô |

## Exit ticket

1. Lỗi cả lô là lỗi lặp có thống kê vượt ngưỡng, không chỉ một box bất thường. Ví dụ lo4 có `in_range_rate_car=0.0` và bị cờ L-SIZE.
2. Bằng chứng giữ phép sửa là cảnh báo giảm và median tiến gần mốc tham chiếu, đồng thời box khác cùng class không bị xấu hơn. Nếu cảnh báo tăng thì hoàn tác.
3. Với 7 box QC hợp lệ, chọn Hold, ghi lý do `qc_shortfall` trong `diagnosis.json` và không dùng mẫu thiếu để kết luận Release.
