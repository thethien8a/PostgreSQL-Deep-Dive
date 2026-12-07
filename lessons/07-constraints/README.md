# Bài 07 — Constraints & identity

**Tuần 2 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Constraint bảo vệ tính toàn vẹn bất kể client; FK không tự tạo index trên cột tham chiếu. Sequence có thể có khoảng trống và không rollback như dữ liệu bảng.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `\d shop.orders`
2. SQL: `BEGIN; INSERT INTO shop.orders(customer_id,status) VALUES (-1,'paid'); ROLLBACK;` Lỗi FK là dự kiến; nếu psql exit thì kết nối lại.
3. SQL: `SELECT indexname,indexdef FROM pg_indexes WHERE schemaname='shop';`

## Bài tập tự làm
Thiết kế unique constraint cho mã đơn hàng ngoài hệ thống và check số lượng.

## Quiz (không xem đáp án trước)
1. PK có đảm bảo số liên tục?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/ddl-constraints.html
