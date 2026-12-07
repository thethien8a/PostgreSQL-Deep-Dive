# Bài 47 — Sync, async & replication lag

**Tuần 10 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Async commit không đợi standby; sync có thể tăng latency và block khi standby không sẵn sàng. Lag có nhiều giai đoạn sent/write/flush/replay, byte lag khác time lag.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. Đọc REPLICATION.md phần B. Pause replay trên standby, ghi nhỏ trên primary, đo byte lag, resume.
2. Quan sát `SELECT application_name,pg_wal_lsn_diff(pg_current_wal_lsn(),replay_lsn) AS replay_bytes,sync_state FROM pg_stat_replication;`

## Bài tập tự làm
Giải thích async mất dữ liệu khi failover, sync đổi availability lấy durability; không bật sync nếu không hiểu timeout.

## Quiz (không xem đáp án trước)
1. Replay lag = downtime?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/warm-standby.html
