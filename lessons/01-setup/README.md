# Bài 01 — Setup & persistence

**Tuần 1 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Container là process cách ly; named volume tồn tại độc lập với vòng đời container. PGDATA chứa cluster, không phải một database đơn. Init image chỉ chạy khi data directory trống.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. Shell: `docker info --format '{{.NCPU}} {{.MemTotal}}'`; `df -h .`; `docker compose up -d --wait`; `docker compose ps`.
2. Shell: `docker compose exec pg psql -U lab_admin -d ecommerce`; trong psql: `SELECT version(), current_database(), current_user; SHOW data_directory;`
3. SQL: `CREATE TABLE IF NOT EXISTS public.persistence_probe(id int PRIMARY KEY); INSERT INTO public.persistence_probe VALUES (1) ON CONFLICT DO NOTHING;`
4. Shell: `docker compose down; docker compose up -d --wait`; kết nối lại và kiểm tra `SELECT * FROM public.persistence_probe;`. Không dùng -v.
5. Shell: `docker compose exec -T pg psql -U lab_admin -d ecommerce -v ON_ERROR_STOP=1 -f /datasets/ecommerce.sql`. Kiểm tra `SELECT count(*) FROM shop.orders;`.

## Bài tập tự làm
Giải thích stop, restart, recreate và mất volume; ghi số CPU/RAM/disk.

## Quiz (không xem đáp án trước)
1. Vì sao dữ liệu còn sau down/up?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/tutorial-start.html
