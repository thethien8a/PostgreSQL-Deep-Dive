# Tutor only — bài 28
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Không; ước lượng số row versions.
- Quiz 2: kiểm tra học viên giải thích đúng: UPDATE tạo version mới; HOT có thể tránh index update khi không sửa indexed columns và có chỗ trên page. Dead tuple không đồng nghĩa chính xác bloat.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: So sánh update cột không index với cột có index trên bảng riêng. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
