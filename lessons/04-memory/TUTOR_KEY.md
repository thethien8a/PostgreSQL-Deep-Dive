# Tutor only — bài 04
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Không, là ước lượng cho planner.
- Quiz 2: kiểm tra học viên giải thích đúng: shared_buffers là vùng dùng chung; work_mem là budget cho mỗi sort/hash operation, có thể nhân theo worker và query; OS page cache khác shared buffer.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Giải thích vì sao không tăng work_mem toàn server tùy tiện. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
