# Bài 57 — Incremental ingestion & idempotency

**Tuần 12 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Airflow orchestration không tự đảm bảo exactly once; sink upsert và checkpoint transaction giúp retry an toàn. Watermark phải xử lý dữ liệu trễ.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. Đọc integrations/AIRFLOW.md; chạy script incremental hai lần trong Python venv, kiểm tra count và checkpoint.
2. Thực hiện update source rồi chạy lại, kiểm chứng target. Sau đó dùng DAG mẫu nếu có Airflow 3 local.

## Bài tập tự làm
Mô phỏng lỗi giữa sink write và checkpoint, chứng minh rollback.

## Quiz (không xem đáp án trước)
1. Retry task có thể tạo duplicate không?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html
