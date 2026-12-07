# Bài 34 — UPSERT, MERGE, keyset & incremental

**Tuần 7 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
UPSERT dùng unique conflict target; MERGE có semantics riêng. Watermark cần xử lý ties, late arrival và retry; keyset ổn định hơn offset sâu nếu ordering unique.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `CREATE TABLE IF NOT EXISTS public.ingested_orders(id bigint PRIMARY KEY,status text,updated_at timestamptz); INSERT INTO public.ingested_orders SELECT order_id,status,updated_at FROM shop.orders ON CONFLICT(id) DO UPDATE SET status=excluded.status,updated_at=excluded.updated_at WHERE excluded.updated_at>=ingested_orders.updated_at;`
2. Chạy lại và so sánh count.
3. SQL: `EXPLAIN SELECT * FROM bench.orders ORDER BY id OFFSET 50000 LIMIT 100; EXPLAIN SELECT * FROM bench.orders WHERE id>50000 ORDER BY id LIMIT 100;`
4. SQL: `MERGE INTO public.ingested_orders t USING (SELECT order_id,status,updated_at FROM shop.orders LIMIT 10) s ON t.id=s.order_id WHEN MATCHED THEN UPDATE SET status=s.status,updated_at=s.updated_at WHEN NOT MATCHED THEN INSERT(id,status,updated_at) VALUES(s.order_id,s.status,s.updated_at);`

## Bài tập tự làm
Thiết kế checkpoint (updated_at,id), overlap window và retry.

## Quiz (không xem đáp án trước)
1. Watermark max(timestamp) có thể mất gì?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/sql-insert.html
