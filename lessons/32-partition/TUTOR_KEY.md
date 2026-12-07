# Tutor only — bài 32
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Không; partition có thể cùng server, sharding phân tán.
- Quiz 2: kiểm tra học viên giải thích đúng: Partition range dùng biên dưới inclusive và trên exclusive; parent routing tới child. Unique/PK trên parent phải chứa partition key.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Tạo thêm partition tháng 3 và thử insert đúng biên. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
