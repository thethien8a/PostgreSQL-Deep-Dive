# Bài 53 — Deploy PostgreSQL HA on k3d

**Tuần 11 · 120 phút**

## Mục tiêu
Sau buổi học, giải thích được nguyên lý dưới đây bằng lời của mình, chạy lab và dùng evidence trả lời exercise.

## Lý thuyết
Cluster có primary và replicas; mỗi instance cần storage độc lập. Pod health không đồng nghĩa dữ liệu đã đồng bộ.

## Chuẩn bị
Đọc `AGENTS.md` và `runbooks/SAFETY.md`. Từ bài 02 đến 40, mặc định dùng database ecommerce trong core compose đã seed ở bài 01. SQL trong psql với `docker compose exec pg psql -U lab_admin -d ecommerce`; shell ở root. Bài 41 trở đi theo runbook chỉ định. Kiểm tra đúng context; các thao tác tạo mới không idempotent cần kiểm tra object đã tồn tại. Tutor chia từng lệnh thành một bước, đợi output trước khi tiếp tục. Dự đoán kết quả trước khi chạy.

## Lab theo bước
1. Đọc infrastructure/kubernetes/README.md phần CNPG; `kubectl apply --dry-run=server -f infrastructure/kubernetes/cluster.yaml`; apply khi hợp lệ.
2. Shell: `kubectl -n pg-lab get cluster,pod,svc,pvc; kubectl -n pg-lab get endpointslice` và dùng port-forward RW service.

## Bài tập tự làm
Tìm primary, replicas, RW/RO endpoints; kiểm tra read/write.

## Quiz (không xem đáp án trước)
1. Ba instance trên một máy vật lý chịu mất máy không?
2. Giải thích cơ chế chính trong bài và liên hệ một tình huống Data Engineering.
3. Chỉ ra một rủi ro hoặc giới hạn của cách làm trong lab; bạn kiểm chứng thế nào?

## Tiêu chí hoàn thành
- 40 điểm: chạy lab, ghi output và xử lý lỗi có căn cứ.
- 30 điểm: giải thích nguyên lý và trả lời quiz.
- 30 điểm: tự làm exercise, ghi kết quả và trade-off.
- Đạt từ 80/100 và có minh chứng lab. Lưu notes rồi chuyển bài.

## Tài liệu gốc
https://cloudnative-pg.io/docs/current/quickstart/
