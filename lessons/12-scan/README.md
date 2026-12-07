# Bài 12 — Scan types

**Tuần 3 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Planner chọn scan theo chi phí. Bitmap scan gom vị trí heap; index-only vẫn có thể cần heap fetch để kiểm tra visibility.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `EXPLAIN (ANALYZE,BUFFERS) SELECT * FROM bench.orders WHERE customer_id=42;`
2. SQL: `EXPLAIN (ANALYZE,BUFFERS) SELECT * FROM bench.orders WHERE status='paid';`
3. SQL: `VACUUM (ANALYZE) bench.orders; EXPLAIN (ANALYZE,BUFFERS) SELECT customer_id FROM bench.orders WHERE customer_id=42;`

## Bài tập tự làm
Tìm query có seq scan dù có index; giải thích cardinality.

## Quiz (không xem đáp án trước)
1. Index-only scan luôn không đọc heap?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/indexes-index-only-scans.html
