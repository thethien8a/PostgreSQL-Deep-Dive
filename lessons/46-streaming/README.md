# Bài 46 — Physical streaming replication

**Tuần 10 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Standby nhận/replay WAL từ primary; hot standby hỗ trợ read-only. Physical replication ở mức cluster. Replication user cần quyền và pg_hba phù hợp.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. Đọc runbooks/REPLICATION.md phần A; dựng primary và standby bằng compose riêng.
2. SQL primary: `SELECT application_name,state,sync_state FROM pg_stat_replication;` standby: `SELECT pg_is_in_recovery(),pg_last_wal_replay_lsn();`

## Bài tập tự làm
Insert marker primary, xác minh trên standby và thử write trên standby (dự kiến lỗi).

## Quiz (không xem đáp án trước)
1. Physical replication có chọn từng table?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/warm-standby.html
