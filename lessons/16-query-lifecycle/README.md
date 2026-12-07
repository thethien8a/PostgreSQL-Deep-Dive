# Bài 16 — Parser, rewrite, planner, executor

**Tuần 4 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Parser phân tích cú pháp, analyzer resolve tên/kiểu, rewrite áp dụng rule/view, planner chọn path, executor thực thi. View không materialized không giữ bản sao dữ liệu.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `CREATE OR REPLACE VIEW shop.paid_orders AS SELECT * FROM shop.orders WHERE status='paid'; EXPLAIN (VERBOSE) SELECT * FROM shop.paid_orders WHERE customer_id=42;`
2. SQL: `EXPLAIN SELECT * FROM shop.orders WHERE status='paid' AND customer_id=42;`
3. SQL: `SELECT * FROM shop.paid_orders LIMIT 3;`

## Bài tập tự làm
Vẽ đường đi một SQL từ client tới data page; phân biệt planning/execution.

## Quiz (không xem đáp án trước)
1. View thường có lưu dữ liệu riêng?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/query-path.html
