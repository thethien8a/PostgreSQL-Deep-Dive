# Bài 58 — Spark JDBC parallel read

**Tuần 12 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
numPartitions giới hạn số JDBC partitions/connections; lowerBound/upperBound xác định stride không tự lọc dữ liệu. Fetch size giảm round trips; nhiều connections có thể quá tải DB; snapshot giữa connections không mặc định nhất quán.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. Đọc integrations/SPARK.md; chạy PySpark local với 1 rồi 4 partitions, cùng query và row count.
2. Quan sát pg_stat_activity, CPU và timing; tránh chạy cùng Kafka nếu máy yếu.

## Bài tập tự làm
Thêm predicate filter rõ ràng, so sánh kết quả và latency.

## Quiz (không xem đáp án trước)
1. lowerBound=100 có tự bỏ rows id<100?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://spark.apache.org/docs/latest/sql-data-sources-jdbc.html
