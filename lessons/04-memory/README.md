# Bài 04 — Memory architecture

**Tuần 1 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
shared_buffers là vùng dùng chung; work_mem là budget cho mỗi sort/hash operation, có thể nhân theo worker và query; OS page cache khác shared buffer.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `SHOW shared_buffers; SHOW work_mem; SHOW maintenance_work_mem; SHOW effective_cache_size;`
2. SQL: `SET work_mem='64kB'; EXPLAIN (ANALYZE,BUFFERS) SELECT * FROM shop.order_items ORDER BY unit_price;`
3. SQL: `SET work_mem='16MB'; EXPLAIN (ANALYZE,BUFFERS) SELECT * FROM shop.order_items ORDER BY unit_price; RESET work_mem;` So sánh sort method/temp blocks.

## Bài tập tự làm
Giải thích vì sao không tăng work_mem toàn server tùy tiện.

## Quiz (không xem đáp án trước)
1. effective_cache_size có cấp RAM không?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/runtime-config-resource.html
