# Tutor only — bài 56
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Không; WAL có thể tích tụ.
- Quiz 2: kiểm tra học viên giải thích đúng: Logical decoding chuyển WAL thành row changes; snapshot ban đầu và stream offsets phối hợp. Slot giữ WAL khi connector dừng. Tombstone hỗ trợ log compaction; không đồng nghĩa row delete event.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Giải thích snapshot, event before/after/op, tombstone, slot retention. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
