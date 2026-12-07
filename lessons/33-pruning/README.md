# Bài 33 — Partition pruning & retention

**Tuần 7 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Pruning loại partition dựa trên bounds, không phụ thuộc index. Detach/drop partition hỗ trợ retention nhưng cần đánh giá lock, backup, FK.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `EXPLAIN (ANALYZE,BUFFERS) SELECT count(*) FROM bench.events_p WHERE ts>='2025-02-01' AND ts<'2025-03-01';`
2. SQL: `CREATE INDEX IF NOT EXISTS ix_events_device ON bench.events_p(device_id,ts); EXPLAIN SELECT * FROM bench.events_p WHERE device_id=3 AND ts>='2025-02-01' AND ts<'2025-03-01';`
3. Sau xác nhận, dùng transaction `BEGIN; ALTER TABLE bench.events_p DETACH PARTITION bench.events_jan; SELECT count(*) FROM bench.events_p; ROLLBACK;`.

## Bài tập tự làm
So sánh query có/không predicate partition key; giải thích retention.

## Quiz (không xem đáp án trước)
1. Partition index có thay thế pruning không?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/ddl-partitioning.html
