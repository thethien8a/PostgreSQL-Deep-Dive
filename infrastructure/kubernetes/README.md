# Kubernetes lab
Chỉ dùng context lab. Tạo cluster mới nếu chưa có; nếu đã có cluster lab riêng, dùng context đó sau xác nhận. Không tự đổi context sang cluster công ty.
```sh
k3d cluster create pg-course --servers 1 --agents 2
kubectl config current-context # k3d-pg-course
kubectl get nodes
kubectl get storageclass
kubectl create namespace pg-lab --dry-run=client -o yaml | kubectl apply -f -
kubectl apply -f infrastructure/kubernetes/stateful-demo.yaml
kubectl -n pg-lab rollout status sts/pg-demo --timeout=180s
kubectl -n pg-lab exec pg-demo-0 -- psql -U postgres -c 'CREATE TABLE marker(id int); INSERT INTO marker VALUES (1);'
kubectl -n pg-lab get pvc
# Xác nhận chỉ pod demo rồi xóa
kubectl -n pg-lab delete pod pg-demo-0
kubectl -n pg-lab rollout status sts/pg-demo --timeout=180s
kubectl -n pg-lab exec pg-demo-0 -- psql -U postgres -c 'SELECT * FROM marker;'
```
Nếu máy yếu, scale demo về 0 trước CNPG (giữ PVC): `kubectl -n pg-lab scale sts/pg-demo --replicas=0`.

## CNPG
Cài operator theo tài liệu quickstart chính thức phù hợp version Kubernetes đang chạy: https://cloudnative-pg.io/docs/current/quickstart/ . Nếu có Helm, tham khảo chart repo https://cloudnative-pg.github.io/charts/ ; pin version sau `helm search repo cnpg/cloudnative-pg --versions` và kiểm tra compatibility. Ví dụ:
```sh
helm repo add cnpg https://cloudnative-pg.github.io/charts
helm repo update
helm search repo cnpg/cloudnative-pg --versions
# chọn <CHART_VERSION> đã kiểm tra, không copy nguyên placeholder
helm upgrade --install cnpg cnpg/cloudnative-pg -n cnpg-system --create-namespace --version <CHART_VERSION> --wait
kubectl api-resources --api-group=postgresql.cnpg.io
kubectl explain cluster.spec.imageName --api-version=postgresql.cnpg.io/v1
```
**Quan trọng:** cluster.yaml dùng image major 17 theo ví dụ chính thức https://cloudnative-pg.io/docs/1.27/postgres_upgrades/ . Tutor kiểm tra operator/Kubernetes/image architecture compatibility và server-side dry-run trước apply. Có thể pin minor/digest tương thích nếu cần reproducibility. Không dùng image Docker Hub postgres thường cho CNPG nếu chưa xác minh tương thích.
```sh
kubectl apply --dry-run=server -f infrastructure/kubernetes/cluster.yaml
kubectl apply -f infrastructure/kubernetes/cluster.yaml
kubectl -n pg-lab get cluster,pod,svc,pvc
kubectl -n pg-lab get endpointslice
kubectl -n pg-lab port-forward svc/ecommerce-pg-rw 55433:5432
```
Dùng psql host/GUI với user app, database ecommerce, password từ secret `ecommerce-pg-app` (chỉ secret lab; không lưu output vào notes): `kubectl -n pg-lab get secret ecommerce-pg-app -o jsonpath='{.data.password}' | base64 -d`. Chạy SQL `SELECT pg_is_in_recovery(), version(); CREATE TABLE IF NOT EXISTS marker(id int PRIMARY KEY); INSERT INTO marker VALUES(1) ON CONFLICT DO NOTHING;`. Port-forward có thể ngắt khi primary đổi; tạo lại.

## Failover
`kubectl -n pg-lab get cluster ecommerce-pg -o yaml` xem currentPrimary, status. Kiểm tra đúng context và workload không có dữ liệu thật. Chọn tên primary pod hiện tại từ status, xóa **chỉ pod đó** sau xác nhận, `kubectl -n pg-lab get pods -w`; quan sát status và RW endpoints. Xóa pod có thể chỉ restart instance hoặc trigger failover tùy trạng thái/controller; nếu không promote, nghiên cứu documented failover/switchover thao tác phù hợp version, không ép bằng xóa PV. Verify marker, đo outage. Đọc docs backup/plugin của version đang cài; không cung cấp cấu hình object store giả làm backup đã chạy. K3d trên một host không có fault-domain vật lý độc lập. Backup PITR thực hành ở tuần 9.
