# Bài 23 — MVCC, snapshots, xmin/xmax

**Tuần 5 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
MVCC giữ nhiều row versions để reader/writer thường không chặn nhau. xmin/xmax là system columns, không phải API lịch sử đáng tin cậy. Snapshot xác định version visible.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. A: `BEGIN ISOLATION LEVEL REPEATABLE READ; SELECT xmin,xmax,ctid,balance FROM public.lab_accounts WHERE id=1;`
2. B: `UPDATE public.lab_accounts SET balance=balance+1 WHERE id=1; SELECT xmin,xmax,ctid,balance FROM public.lab_accounts WHERE id=1;`
3. A đọc lại rồi COMMIT. Sau đó SELECT lần nữa.

## Bài tập tự làm
Giải thích version cũ sống bao lâu và vai trò VACUUM.

## Quiz (không xem đáp án trước)
1. MVCC có loại bỏ mọi lock?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://www.postgresql.org/docs/17/mvcc.html
