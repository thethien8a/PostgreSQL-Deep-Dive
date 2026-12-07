# Tutor only — bài 17
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Không chạy executor của query chính; ANALYZE thì có.
- Quiz 2: kiểm tra học viên giải thích đúng: Cost không phải ms. actual rows/time và loops cần đọc theo node; buffers hit/read không đồng nghĩa chính xác với disk physical I/O. EXPLAIN ANALYZE thực thi query.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Đọc plan join shop.orders và order_items từ lá lên root. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
