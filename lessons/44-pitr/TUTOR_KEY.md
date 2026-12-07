# Tutor only — bài 44
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Recovery không thể đạt target.
- Quiz 2: kiểm tra học viên giải thích đúng: PITR replay WAL từ base backup tới recovery target. Cần chuỗi archive liên tục; recovery target phải tới được. Dùng restore point có tên để lab dễ tái lập.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Tạo marker sau restore point và chứng minh marker đó không xuất hiện tại đích. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
