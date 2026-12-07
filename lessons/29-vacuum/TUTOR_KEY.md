# Tutor only — bài 29
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Không; rewrite, lock và disk cost.
- Quiz 2: kiểm tra học viên giải thích đúng: VACUUM tái sử dụng space và freeze XID; VACUUM FULL rewrite bảng, cần lock mạnh. Autovacuum threshold phụ thuộc số row, scale factor và các setting khác.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Giữ snapshot A, update B, VACUUM C; so sánh trước và sau A kết thúc. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
