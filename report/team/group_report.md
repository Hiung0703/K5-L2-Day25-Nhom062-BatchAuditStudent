
# Báo cáo nhóm · Day 25 · Nhóm 062

## Phân công

Phân công và MSSV được ghi trong [TEAM.md](../../TEAM.md). Nhóm sử dụng 6 lô `lo1`–`lo6` và ngân sách audit 40 lượt mở box.

## Kết quả kỹ thuật

- T1: đã tổng hợp số lượng pre-label trong [prelabel_report.md](../../ket-qua/prelabel_report.md).
- T2: kế hoạch kiểm định nằm trong [audit_plan.md](../../ket-qua/audit_plan.md).
- T3: script và báo cáo batch nằm trong `src/batch_checks.py`, `batch_report.json`, `flags.csv`.
- T4: nhật ký audit, log sửa và file cuối nằm trong `audit_log.csv`, `fix_log.csv`, `batch_report_sau_sua.json`, `lo5_fixed.json`, `lo6_fixed.json`.
- T5: báo cáo lỗi model và ba ticket nằm trong `model_defect_report.md` và `tickets/`.
- T6: quyết định hiện tại là `Rework` cho cả sáu lô vì báo cáo sau sửa vẫn còn cảnh báo.

## Giới hạn và việc còn lại

`qc.csv` đã có mẫu 60 box nhưng chưa được điền kết quả review thật. Vì vậy checkpoint `lock` chưa thể coi là đạt. Cần hoàn tất các cột reviewer, code, level và note sau khi xem box trong CVAT; sau đó chạy lại `check_qc.py`, `qc_sample.py summary` và checkpoint lock.
