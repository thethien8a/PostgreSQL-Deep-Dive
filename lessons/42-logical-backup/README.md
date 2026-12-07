# Bài 42 — pg_dump & pg_restore

**Tuần 9 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
pg_dump snapshot một database; globals như role cần pg_dumpall --globals-only. Custom format hỗ trợ selective restore. Restore vào đích khác để kiểm chứng.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. Shell: `mkdir -p artifacts/backups; docker compose exec -T pg pg_dump -U lab_admin -Fc ecommerce > artifacts/backups/ecommerce.dump`
2. Shell: `docker compose exec -T pg pg_restore -l < artifacts/backups/ecommerce.dump | head -30`
3. Shell: `docker compose exec pg createdb -U lab_admin ecommerce_restore` (chọn tên mới nếu đã tồn tại); `docker compose exec -T pg pg_restore -U lab_admin --exit-on-error -d ecommerce_restore < artifacts/backups/ecommerce.dump`
4. SQL trên restore: `SELECT count(*) FROM shop.orders;` đối chiếu source.

## Bài tập tự làm
Thử restore riêng schema shop vào database mới; ghi thời gian.

## Quiz (không xem đáp án trước)
1. pg_dump có hỗ trợ PITR không?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/app-pgdump.html
