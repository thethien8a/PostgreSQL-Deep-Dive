# Bài 41 — Backup strategy, RPO & RTO

**Tuần 9 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Logical backup chứa object/data SQL, physical backup chứa cluster files. RPO là dữ liệu có thể mất; RTO là thời gian khôi phục mục tiêu. Backup chỉ có giá trị khi restore kiểm chứng.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `SELECT current_database(),pg_size_pretty(pg_database_size(current_database()));`
2. Shell: `mkdir -p artifacts/backups; df -h .`
3. Lập bảng RPO 5 phút/RTO 30 phút giả định; chọn backup và archive WAL, kiểm thử restore.

## Bài tập tự làm
Thiết kế lịch backup và retention, ghi vị trí bản sao độc lập.

## Quiz (không xem đáp án trước)
1. Replica thay thế backup?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/backup.html
