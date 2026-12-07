# Bài 56 — PostgreSQL + Debezium CDC

**Tuần 12 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Logical decoding chuyển WAL thành row changes; snapshot ban đầu và stream offsets phối hợp. Slot giữ WAL khi connector dừng. Tombstone hỗ trợ log compaction; không đồng nghĩa row delete event.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. Đọc integrations/CDC.md; chạy local Kafka/Connect nếu đủ tài nguyên, tạo publication và connector, consume topic.
2. Tạm stop connector 30 giây, ghi vài trăm rows, quan sát slot, resume và kiểm tra events. Không tạo nhiều WAL.

## Bài tập tự làm
Giải thích snapshot, event before/after/op, tombstone, slot retention.

## Quiz (không xem đáp án trước)
1. Pause connector có xóa slot?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://debezium.io/documentation/reference/stable/connectors/postgresql.html
