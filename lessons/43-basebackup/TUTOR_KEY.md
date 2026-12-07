# Tutor only — bài 43
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Không; cần tương thích major/platform.
- Quiz 2: kiểm tra học viên giải thích đúng: Base backup là bản sao cluster nhất quán khi có WAL cần thiết. pg_verifybackup kiểm tra manifest và file nhưng không thay thế khởi động/restore test.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Giải thích vì sao không copy PGDATA live bằng cp; thực hiện restore kiểm tra. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
