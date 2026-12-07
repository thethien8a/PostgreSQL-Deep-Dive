# Tutor only — bài 34
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Rows đến muộn hoặc cùng timestamp, update timestamp không phản ánh commit order.
- Quiz 2: kiểm tra học viên giải thích đúng: UPSERT dùng unique conflict target; MERGE có semantics riêng. Watermark cần xử lý ties, late arrival và retry; keyset ổn định hơn offset sâu nếu ordering unique.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Thiết kế checkpoint (updated_at,id), overlap window và retry. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
