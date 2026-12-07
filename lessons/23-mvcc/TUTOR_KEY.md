# Tutor only — bài 23
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Không; writers/DDL vẫn có locks.
- Quiz 2: kiểm tra học viên giải thích đúng: MVCC giữ nhiều row versions để reader/writer thường không chặn nhau. xmin/xmax là system columns, không phải API lịch sử đáng tin cậy. Snapshot xác định version visible.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Giải thích version cũ sống bao lâu và vai trò VACUUM. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
