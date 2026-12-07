# Bài 26 — Physical storage, page, tuple, TOAST

**Tuần 6 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Heap relation chứa pages (thường 8 KiB); CTID chỉ vị trí tuple version và thay đổi khi update. TOAST nén/chuyển giá trị lớn ra ngoài.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `SHOW block_size; SELECT pg_relation_filepath('shop.orders'),pg_relation_size('shop.orders'),pg_total_relation_size('shop.orders');`
2. SQL: `CREATE EXTENSION IF NOT EXISTS pageinspect; SELECT * FROM page_header(get_raw_page('shop.orders',0)); SELECT lp,t_xmin,t_xmax FROM heap_page_items(get_raw_page('shop.orders',0)) LIMIT 5;`
3. SQL: `SELECT reltoastrelid::regclass FROM pg_class WHERE oid='shop.events'::regclass;`

## Bài tập tự làm
Tạo bảng riêng với text dài, so sánh pg_column_size và total size.

## Quiz (không xem đáp án trước)
1. CTID có dùng làm business key lâu dài?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/storage.html
