# Tutor only — bài 22
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Không; có thể serialization anomaly.
- Quiz 2: kiểm tra học viên giải thích đúng: Read Committed snapshot theo statement; Repeatable Read snapshot theo transaction (sau statement đầu tiên thích hợp); Serializable có thể abort để bảo toàn serializability, ứng dụng cần retry. PostgreSQL không dirty read kể cả READ UNCOMMITTED.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Lập bảng giá trị lần đọc đầu/sau ở hai isolation levels. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
