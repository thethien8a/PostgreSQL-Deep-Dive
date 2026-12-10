# Nhật ký học tập
Mỗi entry: ngày | bài | giả thuyết | lệnh | kết quả quan sát | giải thích | điểm | câu hỏi còn vướng | bước tiếp theo. Không lưu mật khẩu hoặc dữ liệu thật.

## 2026-12-09 — Bài 01: Setup & persistence
- **Ngày**: 2026-12-09 (bắt đầu 2026-12-07, hoàn thành 2026-12-09)
- **Bài**: 01 — Setup & persistence (`lessons/01-setup/README.md`)
- **Trạng thái**: Hoàn thành (Đạt)
- **Giả thuyết**: Dự đoán đúng `down` (không `-v`) giữ dữ liệu nhờ named volume `pgdata`, `data_directory` là `/var/lib/postgresql/data`, prompt superuser `=#`, `127.0.0.1:55432->5432/tcp`; ban đầu nhầm lý do biến môi trường không tạo DB mới sau khi có volume (đã đính chính: entrypoint bỏ qua init khi `PGDATA` đã có cluster).
- **Lệnh & kết quả quan sát**:
  - `docker info --format '{{.NCPU}} {{.MemTotal}}'` → `10 12599537664` (`10 vCPU`, `~11.7 GiB RAM`).
  - `df -h .` → `/dev/disk3s5`, `460Gi` total, `145Gi` Avail (`67%` used).
  - `docker compose ls` → trống; `docker compose up -d --wait` & `docker compose ps` → `pg-engineering-lab-pg-1` (`postgres:17`), `Up (healthy)`, `127.0.0.1:55432->5432/tcp`.
  - `SELECT version(), current_database(), current_user; SHOW data_directory;` → `PostgreSQL 17.12 (Debian 17.12-1.pgdg13+1) on aarch64-unknown-linux-gnu`, `ecommerce`, `lab_admin`, `/var/lib/postgresql/data`.
  - `CREATE TABLE IF NOT EXISTS public.persistence_probe(id int PRIMARY KEY); INSERT INTO public.persistence_probe VALUES (1) ON CONFLICT DO NOTHING;` → `CREATE TABLE`, `INSERT 0 1`, `SELECT` trả về `id=1`.
  - `docker compose down` → `docker compose up -d --wait` → log xác nhận `PostgreSQL Database directory appears to contain a database; Skipping initialization` và `SELECT * FROM public.persistence_probe;` vẫn trả về `id=1`.
  - `docker compose exec -T pg psql -U lab_admin -d ecommerce -v ON_ERROR_STOP=1 -f datasets/ecommerce.sql` → `CREATE SCHEMA`, 6 bảng `shop.*` (`1000` customers, `100` products, `10000` orders, `20000` order_items, `10000` payments, `10000` events), `setval`, `ANALYZE`; `SELECT count(*) FROM shop.orders;` → `10000`.
- **Lỗi / lưu ý đã xử lý**: Gõ đường dẫn tương đối `datasets/ecommerce.sql` vẫn chạy vì `WORKDIR=/`, đã lưu ý luôn dùng đường dẫn tuyệt đối `/datasets/ecommerce.sql` trong script DE. Cập nhật `AGENTS.md` để quiz cuối bài dùng dạng trắc nghiệm (multiple-choice).
- **Giải thích nguyên lý chính**: Named volume `pgdata` độc lập vòng đời container; `PGDATA` chứa cả cluster (`base/`, `global/`, `pg_wal/`, config, `PG_VERSION`); entrypoint chỉ chạy `initdb` + `POSTGRES_*` + `/docker-entrypoint-initdb.d/` khi `PGDATA` trống; `restart` giữ spec container cũ còn `recreate` áp dụng spec mới; setup 1 container + 1 volume chưa có HA và chưa có backup ngoài máy.
- **Điểm**: **90/100** (Lab: 38/40, Exercise: 22/30, Quiz trắc nghiệm: 30/30 — 5/5 đúng: 1B, 2B, 3C, 4C, 5A).
- **Câu hỏi còn vướng**: Không có.
- **Bước tiếp theo**: Đọc `lessons/02-architecture/README.md` và bắt đầu **Bài 02 — Cluster, database, schema**.

## 2026-12-10 — Bài 02: Cluster, database, schema
- **Ngày**: 2026-12-09 (bắt đầu), 2026-12-10 (hoàn thành).
- **Trạng thái**: Hoàn thành (Đạt).
- **Giả thuyết**: Học viên dự đoán đúng: job kết nối `postgres` không đọc được bảng `shop.orders` đã seed trong `ecommerce` vì bảng thuộc database khác. Khi giả sử `postgres` cũng có `shop.orders` với 5 dòng, học viên chọn đúng kết quả `COUNT(*)` là 5. Học viên giải thích đúng rằng có thể JOIN `shop.orders` với `staging.orders` trong cùng `ecommerce`.
- **Minh họa**: Học viên dự đoán đúng với path `staging, shop`: `FROM orders` đọc `shop.orders` khi chưa có `staging.orders`, rồi đọc `staging.orders` sau khi bảng này xuất hiện.
- **Lệnh & kết quả quan sát**:
  - `docker compose ls` → `pg-engineering-lab`, `running(1)`, đúng `compose.yaml` tại root.
  - `docker compose ps` → `pg-engineering-lab-pg-1`, service `pg`, image `postgres:17`, `Up 23 hours (healthy)`, `127.0.0.1:55432->5432/tcp`.
  - `docker compose exec pg psql -U lab_admin -d ecommerce` → psql client `17.12`, prompt `ecommerce=#`.
  - `SELECT datname FROM pg_database;` → 4 dòng: `postgres`, `ecommerce`, `template1`, `template0`. Từ session `ecommerce` đọc được metadata tên database của cluster.
  - `SELECT current_database(), current_schema();` → `ecommerce`, `public`.
  - `SHOW search_path;` → `"$user", public`. `"$user"` đại diện cho role hiện tại; `public` là schema cấu hình đầu tiên có hiệu lực trong session, khớp với `current_schema()`.
  - `CREATE SCHEMA IF NOT EXISTS lab_arch;` → `CREATE SCHEMA`; tạo namespace riêng trong `ecommerce`.
  - `CREATE TABLE IF NOT EXISTS lab_arch.probe(id int);` → `CREATE TABLE`; bảng thử được đặt rõ trong schema `lab_arch`.
  - `SET search_path = lab_arch, public;` → `SET`; session ưu tiên `lab_arch` trước `public`.
  - `SELECT * FROM probe;` → cột `id`, `(0 rows)`; PostgreSQL phân giải được `lab_arch.probe`, bảng đang rỗng.
  - `RESET search_path;` → `RESET`; trả setting của session về giá trị mặc định.
  - `\l` → cùng 4 database (`ecommerce`, `postgres`, `template0`, `template1`); đều có owner `lab_admin` và encoding `UTF8`.
  - `\dn` → `lab_arch` và `shop` thuộc `lab_admin`, `public` thuộc `pg_database_owner`. `shop` xuất hiện trong danh sách schema dù nằm ngoài `search_path` mặc định.
  - `\dt shop.*` → 6 bảng đúng dataset: `customers`, `events`, `order_items`, `orders`, `payments`, `products`; prompt `ecommerce=#`.
- **Exercise (2026-12-10)**:
  - `CREATE SCHEMA lab_arch_stage;` → `CREATE SCHEMA`.
  - `CREATE TABLE lab_arch_stage.probe (id int);` → `CREATE TABLE`.
  - `INSERT INTO lab_arch_stage.probe (id) VALUES (42);` → `INSERT 0 1`.
  - `SELECT * FROM lab_arch.probe;` → cột `id`, `(0 rows)`.
  - `SELECT * FROM lab_arch_stage.probe;` → `id = 42`, `(1 row)`.
  - Trade-off (quiz câu 5): ghi rõ schema giúp chọn đúng bảng độc lập với `search_path` nhưng gắn SQL với tên schema.
- **Lỗi / lưu ý**: Prompt `ecommerce-#` trước `\dn` cho thấy còn input SQL chưa hoàn tất; chưa biết nội dung đó. Output của `\dt shop.*` đã cho thấy prompt trở về `ecommerce=#`.
- **Giải thích nguyên lý**: Một cluster có thể chứa nhiều database; mỗi connection chọn một database. Schema là namespace trong database, nên `shop.orders` và `staging.orders` có thể là hai bảng riêng trong cùng `ecommerce`. Với tên bảng không kèm schema, PostgreSQL chọn bảng đầu tiên khớp theo `search_path` có hiệu lực của session.
- **Điểm**: **100/100** (Lab: 40/40, Exercise: 30/30, Quiz: 30/30 — đúng 5/5: 1C, 2A, 3D, 4B, 5C).
- **Câu hỏi còn vướng**: Học viên đã xác nhận hiểu mục đích sau khi liên hệ lab với việc kiểm tra job ETL vào đúng database và đọc đúng bảng khi tên trùng.
- **Bước tiếp theo**: Đọc `lessons/03-process/README.md` và bắt đầu **Bài 03 — Process & connections**.

## 2026-12-10 — Bài 03: Process & connections
- **Trạng thái**: Đang học, chưa chấm điểm; chưa chạy lab.
- **Dự đoán mở đầu**: Học viên giải thích đúng rằng hai phiên `psql` kết nối trực tiếp tới `ecommerce` có PID khác nhau vì mỗi kết nối có backend process riêng.
- **Vòng đời client backend**: Học viên giải thích đúng job giữ 8 client backend khi có 8 kết nối trực tiếp còn mở, dù chỉ 2 kết nối đang chạy SQL.
- **Trạng thái và row lock**: Học viên xác định đúng job ETL chờ API sau `UPDATE` trong transaction là `idle in transaction`, và job khác cập nhật cùng dòng phải chờ lock.
- **Tiến trình nền**: Học viên chưa biết `checkpointer`; đã giải thích checkpoint ghi các trang dữ liệu cần ghi xuống đĩa và tạo mốc phục hồi. Học viên xác định đúng chỉ hai client backend kết thúc khi hai phiên `psql` thoát và server vẫn chạy.
- **Checkpoint**: Bắt đầu kiểm tra môi trường lab bằng `docker compose ls`; chưa có output.
