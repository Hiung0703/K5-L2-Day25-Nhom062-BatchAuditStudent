# Báo cáo cá nhân · Nguyễn Xuân Anh · P3

## Phần việc

Phụ trách audit/fix log, ngân sách 40 lượt, QC và tổng hợp báo cáo; audit lo5/lo6 ở vòng 1.

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
|---|---|---|---|
| T1 · Frame đo mốc đối chiếu | Pre-label có lỗi lẻ và lỗi lặp cấp lô; cần tách hai loại | `flags.csv` có mã box và báo cáo có mã L-* | Đối chiếu một số box với point cloud |
| Lô vòng 1: lo5, lo6 | Có nhiều box cần xác minh, nhưng sau sửa vẫn còn cảnh báo batch | lo5 còn L-SIZE; lo6 còn L-Z | Tiếp tục kiểm tra mẫu QC đại diện |
| Lô vòng 2: lo3, lo4 | Cần chú ý yaw và kích thước | lo3 L-YAW; lo4 L-SIZE/L-OTHER | Ghi ticket kèm frame/box cụ thể |
| Lô vòng 3: lo1, lo2 | Còn L-Z/L-XY | Các cảnh báo có evidence median và số box | Kiểm tra camera khi lệch XY lớn |
| Một cảnh báo script có thể nhầm | Cyclist/Pedestrian lệch tâm có thể do điểm nhìn | không nên suy diễn box ma từ median | Mở camera trước khi gán E6 |
| Một box phải xem kỹ lại | Box bị nghi là nền/thực vật | audit note ghi cần xác minh point cloud/camera | Chỉ xóa sau khi nhìn rõ không có vật thật |

## Exit ticket

1. Lỗi cả lô có cùng mã L-* lặp trên nhiều box; ví dụ lo1 có L-Z với median base Car `-1.627` so với mốc Car khoảng `-1.74` và nhiều class cùng lệch.
2. Sau phép sửa cần đối chiếu số box trước/sau trong `fix_log.csv`, chạy lại `batch_checks.py` và mở một box khác cùng class để xác minh.
3. Nếu chỉ có 7 box đủ điều kiện, chọn Hold và ghi `qc_shortfall` trong `diagnosis.json`; quy tắc này được kiểm tra ở checkpoint lock.
