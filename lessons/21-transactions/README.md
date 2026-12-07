# Bài 21 — Transactions & ACID

**Tuần 5 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Atomicity toàn bộ hoặc không; consistency phụ thuộc invariant/constraint; isolation điều phối đồng thời; durability dựa WAL và cấu hình đảm bảo ghi.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. SQL: `CREATE TABLE IF NOT EXISTS public.lab_accounts(id int PRIMARY KEY,balance int CHECK(balance>=0)); INSERT INTO public.lab_accounts VALUES(1,100),(2,100) ON CONFLICT DO NOTHING;`
2. SQL: `BEGIN; UPDATE public.lab_accounts SET balance=balance-10 WHERE id=1; SAVEPOINT s; UPDATE public.lab_accounts SET balance=balance+10 WHERE id=2; ROLLBACK TO s; ROLLBACK; SELECT * FROM public.lab_accounts;`
3. SQL: thử transfer hợp lệ trong BEGIN/COMMIT.

## Bài tập tự làm
Viết transfer bảo toàn tổng và rollback khi một update lỗi.

## Quiz (không xem đáp án trước)
1. COMMIT có ý nghĩa gì?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/tutorial-transactions.html
