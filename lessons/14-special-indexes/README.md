# Bài 14 — Partial, expression, GIN, GiST, BRIN

**Tuần 3 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Partial chỉ index hàng thỏa predicate; expression cần biểu thức tương thích query. GIN phù hợp containment JSONB; BRIN tóm tắt block range, tốt khi dữ liệu tương quan vật lý; GiST là framework hỗ trợ nhiều operator class.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `CREATE INDEX IF NOT EXISTS ix_b_cancel ON bench.orders(customer_id) WHERE status='cancelled'; CREATE INDEX IF NOT EXISTS ix_events_json ON shop.events USING gin(payload); CREATE INDEX IF NOT EXISTS ix_b_brin ON bench.orders USING brin(created_at);`
2. SQL: `EXPLAIN (ANALYZE,BUFFERS) SELECT * FROM bench.orders WHERE status='cancelled' AND customer_id=100; EXPLAIN SELECT * FROM shop.events WHERE payload @> '{"device":"mobile"}';`
3. SQL: `EXPLAIN SELECT * FROM bench.orders WHERE created_at BETWEEN '2025-01-01' AND '2025-01-02';`

## Bài tập tự làm
Tạo expression index trên lower(email), giải thích Hash chỉ phù hợp equality và chọn B-tree/GIN/BRIN cho 3 workload.

## Quiz (không xem đáp án trước)
1. BRIN có index từng row?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/indexes-types.html
