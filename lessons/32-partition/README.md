# Bài 32 — Declarative partitioning

**Tuần 7 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Partition range dùng biên dưới inclusive và trên exclusive; parent routing tới child. Unique/PK trên parent phải chứa partition key.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `CREATE SCHEMA IF NOT EXISTS bench; CREATE TABLE IF NOT EXISTS bench.events_p(id bigint,ts timestamptz NOT NULL,device_id int,PRIMARY KEY(id,ts)) PARTITION BY RANGE(ts); CREATE TABLE IF NOT EXISTS bench.events_jan PARTITION OF bench.events_p FOR VALUES FROM ('2025-01-01') TO ('2025-02-01'); CREATE TABLE IF NOT EXISTS bench.events_feb PARTITION OF bench.events_p FOR VALUES FROM ('2025-02-01') TO ('2025-03-01');`
2. SQL: `INSERT INTO bench.events_p SELECT g,timestamptz '2025-01-01 00:00+00'+g*interval '1 minute',g%100 FROM generate_series(1,80000) g ON CONFLICT DO NOTHING;` (SET TIME ZONE UTC trước khi tạo nếu cần).
3. SQL: `SELECT tableoid::regclass,count(*) FROM bench.events_p GROUP BY 1;`

## Bài tập tự làm
Tạo thêm partition tháng 3 và thử insert đúng biên.

## Quiz (không xem đáp án trước)
1. Partitioning có phải sharding?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/ddl-partitioning.html
