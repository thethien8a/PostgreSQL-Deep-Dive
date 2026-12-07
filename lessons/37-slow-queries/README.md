# Bài 37 — Slow queries & pg_stat_statements

**Tuần 8 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
pg_stat_statements tổng hợp normalized query theo calls/time; total time khác mean time. pg_stat_activity cho session hiện tại. Logs có thể chứa dữ liệu nhạy cảm.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `CREATE EXTENSION IF NOT EXISTS pg_stat_statements; SELECT count(*) FROM bench.orders; SELECT avg(amount) FROM bench.orders;`
2. SQL: `SELECT calls,round(total_exec_time::numeric,2) AS total_ms,round(mean_exec_time::numeric,2) AS mean_ms,rows,left(query,120) FROM pg_stat_statements ORDER BY total_exec_time DESC LIMIT 10;`
3. SQL: `SET log_min_duration_statement=0; SELECT count(*) FROM shop.orders; RESET log_min_duration_statement;` Shell: `docker compose logs --tail=30 pg`.

## Bài tập tự làm
Phân biệt query tốn nhiều tổng thời gian và query latency cao; chọn ưu tiên.

## Quiz (không xem đáp án trước)
1. pg_stat_statements có lưu từng execution riêng?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/pgstatstatements.html
