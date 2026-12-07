# Tutor only — bài 46
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Không, cluster-wide.
- Quiz 2: kiểm tra học viên giải thích đúng: Standby nhận/replay WAL từ primary; hot standby hỗ trợ read-only. Physical replication ở mức cluster. Replication user cần quyền và pg_hba phù hợp.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Insert marker primary, xác minh trên standby và thử write trên standby (dự kiến lỗi). Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
