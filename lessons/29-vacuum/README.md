# Bài 29 — VACUUM & autovacuum

**Tuần 6 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
VACUUM tái sử dụng space và freeze XID; VACUUM FULL rewrite bảng, cần lock mạnh. Autovacuum threshold phụ thuộc số row, scale factor và các setting khác.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `SELECT pg_size_pretty(pg_total_relation_size('public.bloat_probe')); DELETE FROM public.bloat_probe WHERE id<=25000; VACUUM (VERBOSE,ANALYZE) public.bloat_probe; SELECT pg_size_pretty(pg_total_relation_size('public.bloat_probe'));`
2. SQL: `SELECT s.relname,s.n_dead_tup,s.last_autovacuum,age(c.relfrozenxid) FROM pg_stat_user_tables s JOIN pg_class c ON c.oid=s.relid WHERE s.relname='bloat_probe';`
3. Sau xác nhận lab: `VACUUM FULL public.bloat_probe;` đo size lại.

## Bài tập tự làm
Giữ snapshot A, update B, VACUUM C; so sánh trước và sau A kết thúc.

## Quiz (không xem đáp án trước)
1. VACUUM FULL có nên chạy định kỳ mọi bảng?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/routine-vacuuming.html
