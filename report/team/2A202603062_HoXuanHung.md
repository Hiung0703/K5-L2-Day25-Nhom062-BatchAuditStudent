# Báo cáo cá nhân · Hồ Xuân Hùng · P1

## Phần việc

Lead nhóm 062; phụ trách kế hoạch, quy tắc lỗi, quyết định lô, nguyên nhân gốc, máy CVAT chung và QC lo1/lo2 ở vòng 1.

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
|---|---|---|---|
| T1 · Frame đo mốc đối chiếu | Sáu lô có phân bố class khác nhau; cần đo theo lô trước khi sửa | Báo cáo đếm cho thấy lo2 có Truck/Bus, các lô khác chủ yếu Car/Cyclist/Pedestrian | Xác minh bằng camera và point cloud ở các box đại diện |
| Lô vòng 1: lo1, lo2 | Có cảnh báo L-Z/L-XY ở lo1 và L-XY ở lo2 | `batch_report.json` có số box và median lệch vị trí | Mở mẫu QC và đối chiếu view Top/Side/Front |
| Lô vòng 2: lo5, lo6 | Cần chú ý box Pedestrian/Cyclist và L-SIZE/L-Z | `batch_report_sau_sua.json` vẫn còn cảnh báo lo5/lo6 | Kiểm tra lại sau file final |
| Lô vòng 3: lo3, lo4 | Có dấu hiệu L-YAW/L-SIZE/L-OTHER | lo3 còn L-YAW; lo4 còn L-SIZE và L-OTHER | Kiểm tra yaw và kích thước theo class |
| Một cảnh báo script có thể nhầm | L-XY của Cyclist/Pedestrian cần thận trọng | Điểm nhìn LiDAR có thể lệch tâm box tự nhiên | Không kết luận chỉ từ một median; xem camera |
| Một box phải xem kỹ lại | Box Car có cảnh báo kích thước | lo4 có `in_range_rate_car=0.0` | Đối chiếu cạnh box với Bảng 4.3 |

## Exit ticket

1. Lỗi cả lô khác lỗi một box vì cùng một sai lệch lặp trên nhiều box/class. Ví dụ lo3 có `L-YAW` với `reverse_rate=0.412` trên 17 cặp Cyclist-Car; đây là số liệu có thể kiểm tra trong `batch_report_sau_sua.json`.
2. Sau sửa, cần so sánh số cảnh báo và median trước/sau, rồi mở box khác cùng class để xác minh phép sửa không làm lô xấu hơn. Nếu vẫn còn cảnh báo batch thì giữ Rework.
3. Nếu lô chỉ có 7 box đủ điều kiện QC, chọn Hold và ghi `qc_shortfall` trong `diagnosis.json`; không coi mẫu thiếu là Release.
