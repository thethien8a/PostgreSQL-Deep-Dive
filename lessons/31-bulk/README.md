# Bài 31 — Bulk load: INSERT vs COPY

**Tuần 7 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
COPY giảm overhead protocol/parser; batch insert giảm round trips. Index, constraint và WAL vẫn có chi phí; benchmark cùng số hàng và cùng durability.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `CREATE TABLE IF NOT EXISTS public.load_probe(id int PRIMARY KEY, payload text); TRUNCATE public.load_probe;`
2. psql: `\timing on` rồi `INSERT INTO public.load_probe SELECT g,md5(g::text) FROM generate_series(1,100000) g;`
3. psql: `\copy public.load_probe TO /tmp/lab_load.csv CSV` rồi `TRUNCATE public.load_probe;` và `\copy public.load_probe FROM /tmp/lab_load.csv CSV`. Ghi time và count.

## Bài tập tự làm
So sánh COPY và insert theo batch; không coi thời gian export là import.

## Quiz (không xem đáp án trước)
1. COPY có bỏ qua constraints?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/populate.html
