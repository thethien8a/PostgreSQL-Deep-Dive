# Bài 19 — Join algorithms & parallel execution

**Tuần 4 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Nested loop tốt khi outer nhỏ và inner lookup rẻ; hash join cần hash table; merge join dùng input có thứ tự. Parallel có overhead, không phải query nào cũng nhanh.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `EXPLAIN (ANALYZE,BUFFERS) SELECT c.customer_id,count(*) FROM shop.customers c JOIN shop.orders o USING(customer_id) GROUP BY 1;`
2. SQL: `SET enable_hashjoin=off; EXPLAIN (ANALYZE,BUFFERS) SELECT c.customer_id,count(*) FROM shop.customers c JOIN shop.orders o USING(customer_id) GROUP BY 1; RESET enable_hashjoin;`
3. SQL: `EXPLAIN (ANALYZE,BUFFERS) SELECT status,sum(amount) FROM bench.orders GROUP BY 1;`

## Bài tập tự làm
Thử nested loop/merge với session GUC, reset; giải thích chi phí.

## Quiz (không xem đáp án trước)
1. Tắt hash join toàn hệ thống để sửa một query?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/planner-optimizer.html
