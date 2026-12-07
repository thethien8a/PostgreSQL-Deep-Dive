# Tutor only — bài 26
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Không.
- Quiz 2: kiểm tra học viên giải thích đúng: Heap relation chứa pages (thường 8 KiB); CTID chỉ vị trí tuple version và thay đổi khi update. TOAST nén/chuyển giá trị lớn ra ngoài.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Tạo bảng riêng với text dài, so sánh pg_column_size và total size. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
