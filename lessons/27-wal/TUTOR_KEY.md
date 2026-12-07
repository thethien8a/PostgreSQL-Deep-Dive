# Tutor only — bài 27
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Không; cần base backup và WAL phù hợp để recovery.
- Quiz 2: kiểm tra học viên giải thích đúng: WAL ghi redo information trước data pages cần flush. Checkpoint giới hạn phần WAL cần replay. Crash recovery replay WAL; WAL không phải backup đầy đủ.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Tính pg_wal_lsn_diff giữa hai LSN đã ghi; phân biệt checkpoint và commit. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
