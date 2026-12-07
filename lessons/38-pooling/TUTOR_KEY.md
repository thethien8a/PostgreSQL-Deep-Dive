# Tutor only — bài 38
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Không; cần kiểm tra tính tương thích.
- Quiz 2: kiểm tra học viên giải thích đúng: Mỗi backend tốn tài nguyên; pool giới hạn backend. Session pooling giữ session; transaction pooling tái sử dụng backend giữa transaction, có hạn chế session state.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Thiết kế pool cho 10 ứng dụng có 20 clients/app, DB max_connections 50; giữ headroom. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
