# Báo cáo pre-label · Nhóm 062

## Phạm vi

Đã kiểm tra 6 lô `lo1`–`lo6`, mỗi lô 6 frame. Tổng số box pre-label ban đầu là 1.092 box.

## Số lượng theo lô

| Lô | Car | Truck | Bus | Cyclist | Pedestrian | Tổng |
|---|---:|---:|---:|---:|---:|---:|
| lo1 | 142 | 0 | 0 | 69 | 9 | 220 |
| lo2 | 82 | 11 | 4 | 34 | 14 | 145 |
| lo3 | 138 | 0 | 0 | 38 | 7 | 183 |
| lo4 | 135 | 0 | 0 | 30 | 5 | 170 |
| lo5 | 123 | 0 | 0 | 49 | 10 | 182 |
| lo6 | 128 | 0 | 0 | 59 | 5 | 192 |

## Chẩn đoán ban đầu

- Nghi ngờ lỗi lệch độ cao và lệch vị trí ở nhiều lô: cần kiểm tra bằng `L-Z` và `L-XY`.
- Có dấu hiệu sai kích thước ở lo4 và lo5: cần kiểm tra `L-SIZE` theo từng class.
- Có dấu hiệu ngược hướng ở lo3 và lo6: cần kiểm tra `L-YAW`.
- Các box Cyclist/Pedestrian có khả năng bị nhầm với vật thể nền/thực vật và một số Car có khả năng là box thừa; đây là giả thuyết cần xác minh trực tiếp trong CVAT.

## Phép sửa và quyết định

- Các box đã được ghi nhận sửa trong `fix_log.csv` và file cuối `lo5_fixed.json`, `lo6_fixed.json`.
- Báo cáo sau sửa vẫn còn cảnh báo ở cả 6 lô, vì vậy quyết định hiện tại trong `decision.md` là `Rework` cho cả 6 lô.
- Chưa kết luận nguyên nhân cảm biến; nguyên nhân `model` trong `diagnosis.json` là giả thuyết dựa trên mẫu lỗi lặp.

## Giới hạn bằng chứng

QC mẫu đã được rút đủ 60 dòng trong `qc.csv`, nhưng các cột reviewer/code/level/note chưa hoàn tất. Do đó chưa được coi là QC đã thực hiện và chưa đủ điều kiện khóa bài.
