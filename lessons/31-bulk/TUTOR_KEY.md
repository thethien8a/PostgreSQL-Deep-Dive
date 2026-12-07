# Tutor only — bài 31
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Không, thông thường constraints vẫn áp dụng.
- Quiz 2: kiểm tra học viên giải thích đúng: COPY giảm overhead protocol/parser; batch insert giảm round trips. Index, constraint và WAL vẫn có chi phí; benchmark cùng số hàng và cùng durability.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: So sánh COPY và insert theo batch; không coi thời gian export là import. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
