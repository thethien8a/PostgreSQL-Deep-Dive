# Bài 08 — OLTP, normalization & analytics

**Tuần 2 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
OLTP ưu tiên integrity và ghi; analytics ưu tiên scan/aggregation. Denormalization tạo dư thừa, cần chiến lược đồng bộ.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `SELECT o.order_id,sum(i.quantity*i.unit_price) FROM shop.orders o JOIN shop.order_items i USING(order_id) GROUP BY 1 LIMIT 10;`
2. Shell: chạy `docker compose exec -T pg psql -U lab_admin -d ecommerce -f /datasets/tpch-queries.sql`.
3. Vẽ quan hệ customers/orders/items/products/payments; kiểm tra cardinality bằng count.

## Bài tập tự làm
Thiết kế bảng fact order_item và dimension customer/product; xác định grain.

## Quiz (không xem đáp án trước)
1. Vì sao giữ unit_price trong order_items dù products có price?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/ddl.html
