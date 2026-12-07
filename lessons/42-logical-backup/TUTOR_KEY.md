# Tutor only — bài 42
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Không; cần physical base backup + WAL.
- Quiz 2: kiểm tra học viên giải thích đúng: pg_dump snapshot một database; globals như role cần pg_dumpall --globals-only. Custom format hỗ trợ selective restore. Restore vào đích khác để kiểm chứng.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Thử restore riêng schema shop vào database mới; ghi thời gian. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
