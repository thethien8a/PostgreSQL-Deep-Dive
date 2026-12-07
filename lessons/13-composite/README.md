# Bài 13 — Composite & covering indexes

**Tuần 3 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
B-tree nhiều cột hữu ích khi điều kiện trên cột đầu; INCLUDE cung cấp payload cho index-only nhưng không làm cột tìm kiếm.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `CREATE INDEX IF NOT EXISTS ix_b_c_time ON bench.orders(customer_id,created_at DESC) INCLUDE(amount); ANALYZE bench.orders;`
2. SQL: `EXPLAIN (ANALYZE,BUFFERS) SELECT created_at,amount FROM bench.orders WHERE customer_id=42 ORDER BY created_at DESC LIMIT 5;`
3. SQL: `EXPLAIN (ANALYZE,BUFFERS) SELECT * FROM bench.orders WHERE created_at>'2025-02-01';`

## Bài tập tự làm
Đảo thứ tự cột trong index thử nghiệm khác; so sánh plan và size.

## Quiz (không xem đáp án trước)
1. INCLUDE khác key column thế nào?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/indexes-multicolumn.html
