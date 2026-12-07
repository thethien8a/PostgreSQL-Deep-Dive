# Bài 22 — Isolation levels

**Tuần 5 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Read Committed snapshot theo statement; Repeatable Read snapshot theo transaction (sau statement đầu tiên thích hợp); Serializable có thể abort để bảo toàn serializability, ứng dụng cần retry. PostgreSQL không dirty read kể cả READ UNCOMMITTED.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. A: `BEGIN ISOLATION LEVEL READ COMMITTED; SELECT balance FROM public.lab_accounts WHERE id=1;`
2. B: `UPDATE public.lab_accounts SET balance=balance+1 WHERE id=1;` (autocommit). A SELECT lại rồi COMMIT.
3. Lặp lại với A `BEGIN ISOLATION LEVEL REPEATABLE READ;` và SELECT trước khi B update; A SELECT lại rồi ROLLBACK.

## Bài tập tự làm
Lập bảng giá trị lần đọc đầu/sau ở hai isolation levels.

## Quiz (không xem đáp án trước)
1. Repeatable Read luôn ngăn mọi anomaly?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/transaction-iso.html
