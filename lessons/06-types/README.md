# Bài 06 — Data types

**Tuần 2 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
numeric chính xác theo decimal; float xấp xỉ. timestamptz lưu thời điểm và hiển thị theo timezone session. JSONB thuận tiện với thuộc tính linh hoạt nhưng không thay thế mọi schema.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `SELECT 0.1::numeric+0.2::numeric, 0.1::float8+0.2::float8;`
2. SQL: `SET TIME ZONE 'Asia/Ho_Chi_Minh'; SELECT timestamptz '2025-01-01 00:00+00'; RESET TIME ZONE;`
3. SQL: `SELECT payload->>'device',count(*) FROM shop.events GROUP BY 1;`

## Bài tập tự làm
Chọn kiểu cho amount, event timestamp, user ID và metadata; giải thích.

## Quiz (không xem đáp án trước)
1. timestamp và timestamptz khác gì?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/datatype.html
