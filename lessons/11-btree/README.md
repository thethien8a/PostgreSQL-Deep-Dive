# Bài 11 — B-tree fundamentals

**Tuần 3 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
B-tree hỗ trợ equality, range và ordering. Index giảm phạm vi tìm kiếm nhưng tốn storage và write amplification.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. Shell: `docker compose exec -T pg psql -U lab_admin -d ecommerce -v n=100000 -f /datasets/benchmark.sql` (tăng n=1000000 khi đủ RAM/disk).
2. SQL: `EXPLAIN (ANALYZE,BUFFERS) SELECT * FROM bench.orders WHERE customer_id=42; CREATE INDEX IF NOT EXISTS ix_b_customer ON bench.orders(customer_id); ANALYZE bench.orders;`
3. SQL: chạy lại EXPLAIN và `SELECT pg_size_pretty(pg_relation_size('bench.ix_b_customer'));`

## Bài tập tự làm
Đo 3 lần trước/sau index, ghi median và buffers.

## Quiz (không xem đáp án trước)
1. Vì sao index có thể làm INSERT chậm?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/indexes-types.html
