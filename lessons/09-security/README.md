# Bài 09 — Roles, grants & authentication

**Tuần 2 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Role có LOGIN hoặc không. pg_hba kiểm soát xác thực kết nối; GRANT kiểm soát quyền đối tượng. Default privileges áp cho object tạo về sau bởi role cụ thể.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `CREATE ROLE lab_reader LOGIN PASSWORD 'reader_lab_only'; GRANT CONNECT ON DATABASE ecommerce TO lab_reader; GRANT USAGE ON SCHEMA shop TO lab_reader; GRANT SELECT ON ALL TABLES IN SCHEMA shop TO lab_reader;` Chỉ tạo role nếu chưa có (`\du`).
2. SQL: `SET ROLE lab_reader; SELECT count(*) FROM shop.orders; RESET ROLE;`
3. SQL: `SELECT has_table_privilege('lab_reader','shop.orders','INSERT'); SHOW hba_file;`

## Bài tập tự làm
Thiết kế quyền ETL read-only và CDC; kiểm tra bằng has_table_privilege.

## Quiz (không xem đáp án trước)
1. GRANT SELECT đủ truy cập schema chưa?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/user-manag.html
