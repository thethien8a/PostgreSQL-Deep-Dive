# Bài 51 — Stateful workloads & persistent storage

**Tuần 11 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
StatefulSet cung cấp identity ổn định và PVC template; không tự hiểu PostgreSQL primary/replica. StorageClass và PV ảnh hưởng attach/recovery.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. Shell: `k3d cluster list; kubectl config current-context; kubectl get storageclass; kubectl get nodes` (chỉ lab).
2. Đọc infrastructure/kubernetes/README.md; tạo cluster lab nếu cần. Apply `stateful-demo.yaml` sau kiểm tra context, đọc PVC, xóa pod demo và kiểm tra marker.

## Bài tập tự làm
Giải thích PVC retention, node-local storage và giới hạn k3d.

## Quiz (không xem đáp án trước)
1. StatefulSet replicas=3 tạo HA PostgreSQL?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/
