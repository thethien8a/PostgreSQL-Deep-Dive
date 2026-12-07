# Bài 54 — Automated failover & recovery

**Tuần 11 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Operator phát hiện primary không sẵn sàng và điều phối promote tùy cấu hình. Connection có thể ngắt; client cần retry phù hợp. Backup riêng vẫn bắt buộc.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. Đọc infrastructure/kubernetes/README.md phần failover: tạo marker, quan sát primary, xóa đúng pod primary lab sau xác nhận, watch cluster/pods/endpoints; kết nối lại.
2. Thảo luận rolling update và plugin backup theo operator version; không áp config backup cũ chưa xác minh.

## Bài tập tự làm
Đo downtime và kiểm chứng marker; lập kế hoạch backup tới object storage độc lập.

## Quiz (không xem đáp án trước)
1. Failover tự động có đảm bảo zero downtime?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://cloudnative-pg.io/docs/current/failover/
