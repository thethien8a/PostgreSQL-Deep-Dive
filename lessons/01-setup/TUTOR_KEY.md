# Tutor only — bài 01
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Volume giữ PGDATA; container writable layer không phải nơi lưu bền.
- Quiz 2: kiểm tra học viên giải thích đúng: Container là process cách ly; named volume tồn tại độc lập với vòng đời container. PGDATA chứa cluster, không phải một database đơn. Init image chỉ chạy khi data directory trống.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Giải thích stop, restart, recreate và mất volume; ghi số CPU/RAM/disk. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
