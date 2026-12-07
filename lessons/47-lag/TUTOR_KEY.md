# Tutor only — bài 47
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Không; là độ trễ áp dụng WAL.
- Quiz 2: kiểm tra học viên giải thích đúng: Async commit không đợi standby; sync có thể tăng latency và block khi standby không sẵn sàng. Lag có nhiều giai đoạn sent/write/flush/replay, byte lag khác time lag.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Giải thích async mất dữ liệu khi failover, sync đổi availability lấy durability; không bật sync nếu không hiểu timeout. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
