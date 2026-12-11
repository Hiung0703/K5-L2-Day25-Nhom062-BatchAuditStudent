# Quyết định cho 6 batch · Nhóm 062

Seed QC: `random.seed("062")` · nguồn quyết định: `batch_report_sau_sua.json`, `audit_log.csv`, `fix_log.csv`

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---:|---:|---|---|
| lo1 | Rework | L-Z, L-XY | chưa QC đủ | chưa QC đủ | model (giả thuyết) | 2 cảnh báo batch |
| lo2 | Rework | L-XY | chưa QC đủ | chưa QC đủ | model (giả thuyết) | 1 cảnh báo batch |
| lo3 | Rework | L-Z, L-YAW | chưa QC đủ | chưa QC đủ | model (giả thuyết) | 2 cảnh báo batch |
| lo4 | Rework | L-Z, L-SIZE, L-OTHER | chưa QC đủ | chưa QC đủ | model (giả thuyết) | 3 cảnh báo batch |
| lo5 | Rework | L-SIZE | chưa QC đủ | chưa QC đủ | model (giả thuyết) | 1 cảnh báo batch |
| lo6 | Rework | L-Z | chưa QC đủ | chưa QC đủ | model (giả thuyết) | 1 cảnh báo batch |

Luật quyết định: nếu `batch_report_sau_sua.json` vẫn cờ lỗi cấp lô sau khi áp dụng file cuối thì chọn `Rework`; chỉ chọn `Release` khi cảnh báo cấp lô đã hết. Nguyên nhân `model` là giả thuyết từ mẫu lỗi lặp, cần xác minh thêm bằng CVAT/QC trước khi chốt nguyên nhân kỹ thuật.
