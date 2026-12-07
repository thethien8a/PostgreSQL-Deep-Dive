# An toàn lab
- Chỉ dùng compose project pg-engineering-lab và các project pg-recovery-lab / pg-repl-lab. Kiểm tra `docker compose ls` và `docker compose ps` trước thao tác.
- Kubernetes: `kubectl config current-context`, `kubectl get nodes`, `kubectl get ns pg-lab`. Chỉ dùng context k3d-pg-course hoặc context lab học viên xác nhận. Không thực hiện failover trên cluster công ty.
- Backup trước thao tác phá hủy; restore vào đích khác. Chỉ DROP bảng riêng của lab, không DROP shop.* trừ khi đã sao lưu và xác nhận. Đừng xóa pg_wal để giải phóng dung lượng.
- EXPLAIN ANALYZE thực thi câu SQL, kể cả DML. Chỉ dùng SELECT hoặc transaction có rollback (không bảo vệ mọi side effect như sequence). Đặt statement_timeout / lock_timeout trong session khi thử.
- Giới hạn pgbench 30 giây, 2–8 clients. Đo disk trước khi seed và backup. Không ép full disk. Khi slot giữ WAL, dừng workload, kiểm tra consumer trước khi xóa slot; xóa slot có thể mất khả năng resume CDC.
- Không coi replica là backup. Trước promote manual, ngăn primary cũ nhận write; không tự start lại primary cũ. k3d trên một máy không chứng minh khả năng chịu mất máy vật lý.
