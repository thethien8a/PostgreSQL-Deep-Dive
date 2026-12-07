# Bài 28 — Dead tuples, HOT & bloat

**Tuần 6 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
UPDATE tạo version mới; HOT có thể tránh index update khi không sửa indexed columns và có chỗ trên page. Dead tuple không đồng nghĩa chính xác bloat.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `CREATE TABLE IF NOT EXISTS public.bloat_probe(id int PRIMARY KEY,payload text) WITH (fillfactor=70); INSERT INTO public.bloat_probe SELECT g,repeat('x',100) FROM generate_series(1,50000) g ON CONFLICT DO NOTHING;`
2. SQL: `UPDATE public.bloat_probe SET payload=repeat('y',100); SELECT pg_size_pretty(pg_total_relation_size('public.bloat_probe'));`
3. SQL: `SELECT n_tup_upd,n_tup_hot_upd,n_dead_tup FROM pg_stat_user_tables WHERE relname='bloat_probe';` (stats có độ trễ, chạy lại sau transaction).

## Bài tập tự làm
So sánh update cột không index với cột có index trên bảng riêng.

## Quiz (không xem đáp án trước)
1. Dead tuple count có phải số bytes bloat?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/storage-hot.html
