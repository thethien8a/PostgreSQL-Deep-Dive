# Bài 27 — WAL, checkpoint & crash recovery

**Tuần 6 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
WAL ghi redo information trước data pages cần flush. Checkpoint giới hạn phần WAL cần replay. Crash recovery replay WAL; WAL không phải backup đầy đủ.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `SELECT pg_current_wal_lsn(); SHOW fsync; SHOW synchronous_commit;`
2. SQL: `CREATE TABLE IF NOT EXISTS public.wal_probe(id int PRIMARY KEY); INSERT INTO public.wal_probe VALUES(1) ON CONFLICT DO NOTHING; SELECT pg_current_wal_lsn(); CHECKPOINT; SELECT * FROM pg_stat_checkpointer;`
3. Shell (chỉ lab, sau xác nhận): `docker compose kill -s SIGKILL pg; docker compose up -d --wait; docker compose logs --tail=80 pg`. Kiểm tra wal_probe.

## Bài tập tự làm
Tính pg_wal_lsn_diff giữa hai LSN đã ghi; phân biệt checkpoint và commit.

## Quiz (không xem đáp án trước)
1. WAL có chứa toàn bộ database từ đầu không?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/wal-intro.html
