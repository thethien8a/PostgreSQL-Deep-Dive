# PostgreSQL Engineering — 12 tuần / 60 buổi

Giáo trình tiếng Việt dành cho Data Engineer + Data Platform Engineer đã biết SQL cơ bản, thực hành CTE/window functions, chưa có nhiều kinh nghiệm vận hành DB. 2 giờ/buổi, 5 buổi/tuần. Mục tiêu: giải thích cơ chế, đo hiệu năng, chẩn đoán, backup/restore, replication, Kubernetes và tích hợp DE. Không phải chứng chỉ DBA.

## Bắt đầu với LLM local
1. Giải nén và mở thư mục gốc trong công cụ LLM có quyền đọc workspace. Nếu chỉ có chat, dán `AGENTS.md`, `progress/STATE.md` và nội dung bài đang học; không cần nạp toàn bộ 60 bài cùng lúc.
2. Gửi: **Đọc AGENTS.md, ROADMAP.md, progress/STATE.md và bắt đầu bài 01. Dạy từng bước, chờ tôi trả lời hoặc gửi kết quả terminal.**
3. LLM cần đọc README bài hiện tại, lab và bài kiểm tra tuần tương ứng. Không đọc/tiết lộ đáp án cho học viên trước khi làm.
4. Sau mỗi bài cập nhật `progress/STATE.md` và ghi minh chứng trong `progress/NOTES.md`. Nếu LLM không có quyền ghi, tự lưu bản cập nhật nó cung cấp.

## Môi trường
macOS/OrbStack, Docker Compose v2 và k3d, PostgreSQL major 17 (tag có thể cập nhật minor). Chỉ chạy trong lab cá nhân. Không dùng kubeconfig production. Cổng PostgreSQL mặc định 55432 chỉ bind localhost. Mật khẩu trong compose là mật khẩu giả lập công khai, không dùng ở nơi khác. Một số bài cần tải image, chart, driver và package từ Internet lần đầu. Không yêu cầu GPU.

```sh
docker version
docker compose version
docker info --format '{{.NCPU}} CPUs / {{.MemTotal}} bytes'
df -h .
docker compose up -d --wait
docker compose exec -T pg psql -U lab_admin -d ecommerce -v ON_ERROR_STOP=1 -f /datasets/ecommerce.sql
docker compose exec pg psql -U lab_admin -d ecommerce
```
Trong psql dùng `\q` để thoát. SQL lab riêng chạy theo từng block trong psql, không paste nguyên file Markdown vào shell. Lệnh shell chạy từ root repository. Cú pháp `docker compose exec -T pg psql -U lab_admin -d ecommerce -v ON_ERROR_STOP=1 -c 'SELECT 1;'` dùng cho lệnh không tương tác.

Benchmark từ 100k, tăng 1M khi đủ tài nguyên, sau đó 5M/20M nếu có chỗ trống. Giữ ít nhất 20% disk trống và dự trù index, WAL, backup; dừng tải nếu swap, disk hoặc CPU quá cao. Không bắt buộc 100M rows. Không dùng `docker system prune`, `down -v`, `kubectl delete namespace` nếu chưa xác nhận đúng tài nguyên lab.

`docker compose down` dừng/xóa container nhưng giữ named volume. `docker compose up -d --wait` khởi động lại. Reset dữ liệu là thao tác riêng, phải được xác nhận. Tuần 9–10 dùng stack riêng; tuần 11 dùng k3d riêng. Đọc `runbooks/SAFETY.md` trước thao tác phá lỗi.

## Tài liệu
- `AGENTS.md`: quy tắc tutor/LLM; `ROADMAP.md`: 60 buổi; `HANDBOOK.md`: kiến thức nền bổ sung đọc offline.
- `lessons/`: mỗi bài có lý thuyết, lab theo bước, exercise, quiz và rubric.
- `assessments/`: 12 bài kiểm tra, đáp án/rubric tách riêng.
- `datasets/`: ecommerce, benchmark, time-series và bài SQL kiểu TPC-H (không phải benchmark TPC-H chuẩn).
- `infrastructure/`, `integrations/`: cấu hình và hướng dẫn lab mở rộng.
- `runbooks/`: hướng dẫn thao tác nâng cao, nguồn tham khảo, an toàn.

## Giới hạn bản phát hành
Đây là tài liệu tự học được soạn cho máy cá nhân, không phải deployment production. Không kiểm thử runtime toàn bộ stack trên OrbStack/k3d của bạn; LLM phải chạy preflight, kiểm tra phiên bản và điều chỉnh tài nguyên. Bài lab nâng cao có bước cài đặt thủ công/điều chỉnh theo phiên bản, không phải hệ thống tích hợp tự chạy bằng một lệnh. Không điền kết quả benchmark giả. Tài liệu tham khảo là liên kết, không phải bản sao offline.
