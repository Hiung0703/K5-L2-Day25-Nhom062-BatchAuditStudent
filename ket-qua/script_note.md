# Ghi chú script · Nhóm 062

## 1. Quy tắc đo cả batch bắt được gì, với ngưỡng nào

- `L-Z`: trung vị `z - h/2` theo class, so với đáy tham chiếu; chỉ tính class có ít nhất 5 box và cảnh báo khi lệch hơn 0,25 m.
- `L-SIZE`: ghi trung vị dài/rộng/cao và tỷ lệ box nằm trong Bảng 4.3. Cảnh báo khi tỷ lệ trong bảng dưới 0,35 hoặc trung vị ra ngoài khoảng nới 15%.
- `L-XY`: ghi trung vị khoảng cách giữa tâm box và trung vị điểm LiDAR bên trong box. Do điểm LiDAR thường nằm lệch về mặt nhìn thấy, dùng ngưỡng 1,5 m cho Car, 1,0 m cho Truck/Bus và 0,3 m cho Cyclist/Pedestrian.
- `L-YAW`: với Cyclist có Car gần nhất trong bán kính 8 m, ghi tỷ lệ lệch yaw hơn 135°. Chỉ cảnh báo khi có ít nhất 5 cặp và tỷ lệ từ 0,35; phải xem camera để xác nhận.
- `L-OTHER`: tổng hợp tỷ lệ cảnh báo E1–E8 từ các rule box; chỉ cảnh báo mã có ít nhất 5 box và tỷ lệ từ 0,25.

## 2. Cảnh báo nhầm đã thấy hoặc cần xác minh

- `L-XY` ở `lo1` và `lo2` cần kiểm tra view bên/camera vì offset điểm LiDAR của Car có thể do điểm chỉ nằm trên một mặt vật thể, không đồng nghĩa box lệch.
- `L-SIZE` ở `lo5` trên Pedestrian có mẫu 10 box và tỷ lệ trong bảng 0,20; cần mở box để phân biệt lỗi kích thước lặp với ảnh hưởng che khuất.
- `L-Z` và `L-OTHER` không được kết luận chỉ từ report; cần đối chiếu mặt đất, mật độ điểm và ít nhất 3 box trong lô.

## 3. Thứ script không bắt được và cách nhóm bù bằng cách mở box

- Không phát hiện chắc chắn box ma, box thiếu, sai class hoặc occlusion sai nếu không có nhãn chuẩn; nhóm sẽ ghi các trường hợp này qua CVAT và QC.
- `L-YAW` chỉ là dấu hiệu tương đối giữa Cyclist và Car, không thay thế camera. Nhóm sẽ xem camera ít nhất 2 lần cho mỗi cảnh báo yaw.
- Điểm LiDAR thưa hoặc vật bị che có thể làm sai độ lệch tâm; nhóm sẽ mở box bị cảnh báo và box ngẫu nhiên đối chứng.
- Mọi thay đổi cả lô chỉ được thực hiện sau khi có bằng chứng lặp theo class và được ghi vào `fix_log.csv`.
