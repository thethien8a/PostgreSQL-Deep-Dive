# Tutor only — bài 03
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Giữ transaction/snapshot hoặc lock lâu, cản cleanup.
- Quiz 2: kiểm tra học viên giải thích đúng: PostgreSQL dùng backend process cho mỗi connection; postmaster quản lý server và background workers. Session idle khác idle in transaction.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Mở 3 sessions, ghi số backend thay đổi sau khi thoát. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
