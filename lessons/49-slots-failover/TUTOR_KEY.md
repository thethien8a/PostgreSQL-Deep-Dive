# Tutor only — bài 49
Không tiết lộ trước khi học viên trả lời.
- Quiz 1: Consumer có thể mất vị trí resume và phải snapshot lại.
- Quiz 2: kiểm tra học viên giải thích đúng: Slot giữ WAL theo restart_lsn và logical slot có confirmed_flush_lsn. Khi consumer ngừng, retention tăng; cap có thể làm slot invalid. Promote thay đổi timeline; fencing chống split brain.
- Quiz 3: yêu cầu nêu hạn chế cụ thể, ví dụ từ output, và phương pháp xác minh.
- Exercise: Viết checklist trước/ sau failover và chiến lược rejoin primary cũ. Chấm theo tính đúng, evidence, trade-off; không có giá trị benchmark cố định.
- Khi lỗi: xác minh version/context, phân tích log và từng bước, không tự tạo kết quả giả.
