# Bài 02 — Cluster, database, schema

**Tuần 1 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Một server PostgreSQL phục vụ một cluster dữ liệu gồm nhiều database; connection chọn một database. Schema là namespace trong database; search_path chi phối tên không đầy đủ.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `SELECT datname FROM pg_database; SELECT current_database(),current_schema(); SHOW search_path;`
2. SQL: `CREATE SCHEMA IF NOT EXISTS lab_arch; CREATE TABLE IF NOT EXISTS lab_arch.probe(id int); SET search_path=lab_arch,public; SELECT * FROM probe; RESET search_path;`
3. psql: `\l` rồi `\dn` rồi `\dt shop.*`.

## Bài tập tự làm
Tạo schema thứ hai có bảng probe cùng tên; truy vấn rõ schema.

## Quiz (không xem đáp án trước)
1. Database khác schema thế nào?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/ddl-schemas.html
