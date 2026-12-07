# Tutor only — bài 14
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Không; tóm tắt range các block.
- Quiz 2: kiểm tra học viên giải thích đúng: Partial chỉ index hàng thỏa predicate; expression cần biểu thức tương thích query. GIN phù hợp containment JSONB; BRIN tóm tắt block range, tốt khi dữ liệu tương quan vật lý; GiST là framework hỗ trợ nhiều operator class.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Tạo expression index trên lower(email), giải thích Hash chỉ phù hợp equality và chọn B-tree/GIN/BRIN cho 3 workload. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
