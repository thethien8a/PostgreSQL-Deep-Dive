# Bài 38 — Connections & PgBouncer

**Tuần 8 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Mỗi backend tốn tài nguyên; pool giới hạn backend. Session pooling giữ session; transaction pooling tái sử dụng backend giữa transaction, có hạn chế session state.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `SHOW max_connections; SELECT state,count(*) FROM pg_stat_activity WHERE backend_type='client backend' GROUP BY state;`
2. Mở vài terminal với `SELECT pg_sleep(15);`, quan sát lại.
3. Đọc integrations/POOLING.md; nếu đủ tài nguyên, cài PgBouncer local và so sánh client/backend.

## Bài tập tự làm
Thiết kế pool cho 10 ứng dụng có 20 clients/app, DB max_connections 50; giữ headroom.

## Quiz (không xem đáp án trước)
1. Transaction pooling có bảo toàn mọi SET session?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/runtime-config-connection.html
