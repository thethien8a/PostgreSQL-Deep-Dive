# Bài 49 — Slots, decoding & failover

**Tuần 10 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Slot giữ WAL theo restart_lsn và logical slot có confirmed_flush_lsn. Khi consumer ngừng, retention tăng; cap có thể làm slot invalid. Promote thay đổi timeline; fencing chống split brain.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. Đọc REPLICATION.md phần D. Tạo logical slot riêng trên core lab, sinh workload nhỏ, đo retention, drop đúng slot đã tạo.
2. Sau đó đọc phần E và chỉ promote khi primary cũ đã stop; kiểm tra pg_is_in_recovery.

## Bài tập tự làm
Viết checklist trước/ sau failover và chiến lược rejoin primary cũ.

## Quiz (không xem đáp án trước)
1. Xóa slot đang dùng có rủi ro gì?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/logicaldecoding-explanation.html
