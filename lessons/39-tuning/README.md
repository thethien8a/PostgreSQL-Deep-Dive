# Bài 39 — Benchmark, tuning & monitoring

**Tuần 8 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Tuning là vòng đo → giả thuyết → thay đổi một yếu tố → đo lại. TPS và latency phụ thuộc workload/concurrency; tránh chỉnh theo công thức cứng.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. Shell: `docker compose exec pg createdb -U lab_admin pgbench_lab` (nếu đã có thì bỏ qua); `docker compose exec pg pgbench -U lab_admin -i -s 1 pgbench_lab`; `docker compose exec pg pgbench -U lab_admin -c 2 -j 2 -T 30 pgbench_lab`; lặp với -c 8 -j 2.
2. Shell: `docker stats --no-stream $(docker compose ps -q pg)`; SQL quan sát pg_stat_activity và pg_stat_io.
3. Đọc integrations/MONITORING.md để triển khai exporter/Grafana tùy tài nguyên.

## Bài tập tự làm
Ghi TPS, latency, concurrency, CPU, memory, disk; đề xuất một thay đổi có lý do.

## Quiz (không xem đáp án trước)
1. Tăng max_connections có chắc tăng TPS?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/pgbench.html
