# Tutor only — bài 57
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Có nếu sink không idempotent.
- Quiz 2: kiểm tra học viên giải thích đúng: Airflow orchestration không tự đảm bảo exactly once; sink upsert và checkpoint transaction giúp retry an toàn. Watermark phải xử lý dữ liệu trễ.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Mô phỏng lỗi giữa sink write và checkpoint, chứng minh rollback. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
