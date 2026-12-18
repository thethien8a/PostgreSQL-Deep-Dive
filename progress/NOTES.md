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
- **Trạng thái**: Hoàn thành (Đạt).
- **Dự đoán mở đầu**: Học viên giải thích đúng rằng hai phiên `psql` kết nối trực tiếp tới `ecommerce` có PID khác nhau vì mỗi kết nối có backend process riêng.
- **Vòng đời client backend**: Học viên giải thích đúng job giữ 8 client backend khi có 8 kết nối trực tiếp còn mở, dù chỉ 2 kết nối đang chạy SQL.
- **Trạng thái và row lock**: Học viên xác định đúng job ETL chờ API sau `UPDATE` trong transaction là `idle in transaction`, và job khác cập nhật cùng dòng phải chờ lock.
- **Tiến trình nền**: Học viên chưa biết `checkpointer`; đã giải thích checkpoint ghi các trang dữ liệu cần ghi xuống đĩa và tạo mốc phục hồi. Học viên xác định đúng chỉ hai client backend kết thúc khi hai phiên `psql` thoát và server vẫn chạy.
- **Cách học**: Học viên muốn nhịp nhanh hơn và luôn có lệnh hoàn chỉnh để chạy, ghi rõ shell hay psql. Giải thích gọn, tập trung vào cơ chế và cách đọc kết quả; tra cú pháp khi cần.
- **Lệnh & kết quả quan sát**:
  - `docker compose ls` → `pg-engineering-lab`, `running(1)`, đúng `compose.yaml` tại root.
  - `docker compose ps` → `pg-engineering-lab-pg-1`, service `pg`, image `postgres:17`, `Up 39 hours (healthy)`, `127.0.0.1:55432->5432/tcp`.
  - `docker compose exec pg psql -U lab_admin -d ecommerce` → `psql 17.12`, prompt `ecommerce=#` ở phiên A.
  - A: `SELECT pg_backend_pid();` → `201888`.
  - B (`psql -c`): `SELECT pid, backend_type, state, wait_event_type, wait_event FROM pg_stat_activity ORDER BY pid;` → hai lần đều 8 dòng. A (`201888`) là `client backend`, `active`, `Timeout/PgSleep`; PID quan sát của B lần lượt là `202204` và `202224`. `checkpointer` có PID `26`; PID `120247` là `client backend` `idle`, `Client/ClientRead`.
  - `docker compose top pg` → `postgres: checkpointer` có PID `21402`, đối chiếu với PID `26` trong `pg_stat_activity`; hai góc nhìn dùng PID namespace khác nhau.
- **Exercise**: `SELECT count(*) AS client_backends FROM pg_stat_activity WHERE backend_type = 'client backend';` → học viên báo số đếm `2 → 5 → 2` trước, trong và sau khi mở thêm 3 phiên `psql`; đã gửi output mốc `5`.
- **Trade-off của exercise**: Học viên giải thích được kết nối rảnh vẫn giữ tài nguyên và có thể ảnh hưởng các job khác. Đã làm rõ lợi ích của việc dùng lại là giảm số lần xác thực và tạo backend khi mở kết nối đến PostgreSQL; phiên `idle` vẫn chiếm connection slot.
- **Điểm**: **86/100** (Lab: 40/40; Exercise: 28/30 — số đo đúng, cần diễn đạt chính xác hơn lợi ích của việc dùng lại kết nối; Quiz: 18/30 — đúng 3/5: `2B`, `3C`, `5B`).
- **Điểm cần củng cố**: Câu 1 chọn `C` thay vì `D`: 3 worker × 2 kết nối mở = 6 client backend. Câu 4 chọn `D` thay vì `A`: PID `26` và `21402` là góc nhìn của hai namespace lên cùng tiến trình `checkpointer`.
- **Bước tiếp theo**: Đọc `lessons/04-memory/README.md` và bắt đầu **Bài 04 — Memory architecture**.

## 2026-12-10 — Bài 04: Memory architecture
- **Trạng thái**: Hoàn thành (Đạt) ngày 2026-12-12.
- **Dự đoán mở đầu**: Học viên dự đoán đúng: worker B có thể dùng lại page của `shop.orders` mà worker A đã đọc, nếu page vẫn nằm trong vùng đệm dùng chung của PostgreSQL.
- **Lý thuyết**: Các backend của cùng một PostgreSQL instance truy cập vùng đệm dùng chung. `shared_buffers` quy định kích thước vùng đệm; tìm được page ở đó là shared buffer hit.
- **Vòng đời vùng đệm**: Học viên dự đoán đúng B vẫn có thể gặp shared buffer hit sau khi A đóng kết nối, nhưng chưa nêu được lý do. Đã giải thích rằng backend A kết thúc, còn vùng đệm dùng chung tồn tại cùng PostgreSQL instance; B có thể đọc lại page nếu page vẫn ở đó.
- **OS page cache**: Học viên dự đoán một shared buffer miss luôn cần đọc ổ đĩa vật lý. Đã giải thích rằng hệ điều hành có thể trả dữ liệu từ file cache trong RAM khi PostgreSQL yêu cầu đọc.
- **Bộ đếm đọc**: Học viên chọn đúng `shared read` trong ví dụ OS page cache nhưng phản hồi chưa hiểu nghĩa của hai nhãn. Đã quay lại giải thích `shared hit` là lượt tìm được block trong vùng đệm dùng chung và `shared read` là lượt phải nạp block vào vùng đệm đó, với ví dụ `Buffers: shared hit=8 read=2`.
- **Cách học**: Học viên yêu cầu trình bày kỹ lý thuyết trước khi hỏi vận dụng hoặc giao thao tác. Mỗi khái niệm cần có định nghĩa, mục đích, cơ chế và liên hệ DE. Ưu tiên kèm hình hoặc sơ đồ có hướng dẫn cách đọc khi giúp học viên dễ hình dung; tiếp tục mỗi lượt một khái niệm theo `AGENTS.md`.
- **Lý thuyết `shared_buffers`**: Trình bày lại dung lượng cache theo instance, đơn vị lưu là page, cách nạp và thay page, và việc hai truy vấn khác nhau có thể dùng lại cùng page dù backend nạp page đã thoát.
- **Lý thuyết OS page cache**: Minh họa bằng sơ đồ đường đọc từ shared buffers qua OS page cache tới tầng lưu trữ. Hai vùng đệm được quản lý riêng; page đã rời vùng đệm PostgreSQL vẫn có thể được Linux trả từ RAM, khi đó PostgreSQL ghi `shared read` vì phải nạp page.
- **Các cấu hình bộ nhớ**: `work_mem` là ngân sách cơ sở theo operation; nhiều sort hoặc worker có thể dùng RAM cùng lúc. `maintenance_work_mem` áp dụng theo lệnh bảo trì; `effective_cache_size` chỉ là giả định cache cho planner. Đã minh họa cách phân biệt `quicksort`/`Memory` với `external merge`/`Disk` và block tạm.
- **Chuẩn bị lab**: `docker compose ls` xác nhận `pg-engineering-lab`, `running(1)` và đúng `compose.yaml`. Tutor kiểm tra `docker compose ps` → service `pg` `healthy`; kết nối `ecommerce` và xác nhận `shop.order_items`; volume dữ liệu lab báo `176G` khả dụng.
- **Lệnh & kết quả quan sát (hoàn thành lab 2026-12-11)**:
  - `SHOW shared_buffers;` → `128MB`; `SHOW work_mem;` → `4MB`; `SHOW maintenance_work_mem;` → `64MB`; `SHOW effective_cache_size;` → `4GB`.
  - Cùng `EXPLAIN (ANALYZE, BUFFERS) SELECT * FROM shop.order_items ORDER BY unit_price;`, sau `SET work_mem` trong mỗi phiên; cả hai sắp xếp `20000` dòng và bước `Seq Scan` báo `shared hit=167`.
  - `64kB` → `external merge`, `Disk: 896kB`, `temp read=218 written=244`, `Execution Time: 7.127 ms`.
  - `16MB` → `quicksort`, `Memory: 1862kB`, không có temp blocks được báo cáo, `Execution Time: 3.053 ms`; `RESET work_mem;` → `RESET`.
- **Điểm lab**: **40/40**; có output cho các setting và hai lần chạy, không ghi nhận lỗi. Thời gian là số đo của từng lần chạy.
- **Exercise**: Học viên tính đúng gần `160 MB` cho 10 bước sort cùng dùng gần hết `16MB`, nêu lần chạy nhanh hơn và cần cân nhắc RAM còn trống. Phản hồi: viện dẫn việc hết spill làm bằng chứng và so RAM khả dụng lúc tải cao với nhu cầu của các bước có thể dùng RAM đồng thời.
- **Điểm**: **90/100** (Lab: 40/40; Exercise: 26/30; Quiz: 24/30 — đúng 4/5: `1B`, `2C`, `3D`, `5B`).
- **Điểm cần củng cố**: Câu 4 chọn `C` thay vì `A`. `maintenance_work_mem` là ngân sách cho cả lệnh `CREATE INDEX` song song, chia giữa các tiến trình tham gia.
- **Bước tiếp theo**: Đọc `lessons/05-week-01/README.md` và bắt đầu **Bài 05 — Assessment 1: foundation**.

## 2026-12-13 — Bài 05: Assessment 1 — Foundation
- **Trạng thái**: Bắt đầu 2026-12-12, hoàn thành (Đạt) ngày 2026-12-13.
- **Lý thuyết: 25/30**. Giải thích đúng named volume được gắn lại sau khi tạo container mới (10/10) và transaction `idle in transaction` giữ lock khiến lần cập nhật cùng dòng phải chờ (10/10). Bác đúng phép tính `3 × 64 MB` nhưng nhầm `maintenance_work_mem` chỉ dành cho backend chính (5/10); sau phản hồi tính đúng tổng ngân sách `128 MB` cho hai lệnh `CREATE INDEX` độc lập, mỗi lệnh `64MB`.
- **Chuẩn bị**: Xác nhận project `pg-engineering-lab`, service `pg` `healthy`, PostgreSQL `17.12`, kết nối vào `ecommerce`, dữ liệu mẫu và volume `pg-engineering-lab_pgdata`.
- **Lệnh và kết quả thực hành**:
  - Tạo `public.week01_persistence_marker (id integer PRIMARY KEY)` → `CREATE TABLE`. `INSERT ... VALUES (501) RETURNING id;` → `501`, `INSERT 0 1`.
  - `docker compose up -d --force-recreate --wait --wait-timeout 30 pg` → `Healthy`. `docker inspect` xác nhận container ID `28242db65d90` đổi thành `3cf3b9bb9339`, vẫn gắn volume `pg-engineering-lab_pgdata` tại `/var/lib/postgresql/data`.
  - `SELECT id FROM public.week01_persistence_marker WHERE id = 501;` sau khi tạo lại container → `501` (1 dòng).
  - `pg_backend_pid()` và `current_setting('work_mem')` → A: `297`, `8MB` (đặt qua `PGOPTIONS`); B: `37348`, `4MB` (mặc định của lab). Một truy vấn `pg_stat_activity` thấy đồng thời hai `client backend`: `week01_a` `idle`, `week01_b` `active`.
  - Tutor dump đúng bảng đánh dấu trước khi dọn. `DROP TABLE public.week01_persistence_marker;` → `DROP TABLE`; học viên thoát hai phiên bằng `\q`. Kiểm tra lại: `to_regclass(...) IS NULL` → `t`, còn `0` kết nối mang tên hai phiên lab.
- **Thực hành: 50/50** (thao tác: 20/20; minh chứng: 20/20; khả năng lặp lại và cleanup: 10/10). Không ghi nhận lỗi thực hành.
- **Sơ đồ lab bằng lời**: Hai kết nối `psql` vào `ecommerce` có hai client backend trong service `pg`, mỗi phiên có giá trị `work_mem` riêng. Bảng đánh dấu thuộc schema `public` trong `ecommerce`; PostgreSQL lưu các file dữ liệu trên volume `pg-engineering-lab_pgdata`.
- **Phân tích: 15/20**. Giải thích đúng A nhận `8MB` lúc mở kết nối còn B giữ mặc định `4MB` (10/10). Quyết định đúng là vẫn cần backup riêng vì `docker compose down -v` có thể xóa volume, nhưng chưa nêu cách kiểm chứng khôi phục và chi phí (5/10). Đã giải thích cách thử restore vào một PostgreSQL lab riêng, kiểm tra dữ liệu bằng truy vấn và tính thời gian, dung lượng cho lần thử.
- **Điểm cuối: 90/100 (Đạt)** — lý thuyết 25/30, thực hành 50/50, phân tích 15/20; có minh chứng thực hành trọng tâm.
- **Bước tiếp theo**: Đọc `lessons/06-types/README.md` và bắt đầu **Bài 06 — Data types**.

## 2026-12-14 — Bài 06: Data types
- **Trạng thái**: Bắt đầu 2026-12-13; hoàn thành (Đạt) ngày 2026-12-14.
- **Lý thuyết**: Học viên giải thích đúng `0.125 = 1/8` biểu diễn chính xác trong hệ nhị phân; `0.1` và `0.2` cần làm tròn với `float8`. Xác định đúng đầu vào `timestamptz` thiếu offset được hiểu theo UTC khi `TimeZone` của phiên là UTC. Chọn cột riêng cho `campaign_id` khi trường này trở thành bắt buộc với event quảng cáo và dùng thường xuyên để `JOIN`.
- **Chuẩn bị**: Xác nhận context OrbStack `orbstack`, project `pg-engineering-lab`, service `pg` `healthy`, PostgreSQL `17.12`, kết nối `ecommerce` và có dữ liệu mẫu trong `shop.events` với `payload` kiểu `jsonb`.
- **Lệnh và kết quả thực hành**:
  - `SELECT 0.1::numeric + 0.2::numeric AS numeric_sum, 0.1::float8 + 0.2::float8 AS float8_sum;` → `0.3` và `0.30000000000000004`.
  - `SELECT current_setting('TimeZone') AS session_timezone, timestamptz '2025-01-01 00:00+00' AS event_time;` → `Etc/UTC`, `2025-01-01 00:00:00+00`. Chạy `SET TIME ZONE 'Asia/Ho_Chi_Minh';` → `SET`. Lặp lại truy vấn → `Asia/Ho_Chi_Minh`, `2025-01-01 07:00:00+07`. `RESET TIME ZONE;` → `RESET`.
  - `SELECT payload ->> 'device' AS device, count(*) AS event_count FROM shop.events GROUP BY 1 ORDER BY device;` → `desktop | 5000`, `mobile | 5000` (2 nhóm).
- **Lab: 40/40**. Có output cho cả ba phép thử; không ghi nhận lỗi.
- **Exercise: 25/30**:
  - `amount numeric(9,2)` (7/8): chọn đúng `numeric` và điền đúng precision, scale sau khi được gợi ý cách biểu diễn thập phân và đếm chữ số.
  - `event_time timestamptz` (8/8): quy đổi đúng `2026-12-13 17:30+00` và `2026-12-14 00:30+07` về cùng thời điểm; đã sửa tên kiểu viết sai.
  - `user_id bigint` (5/7): ban đầu chọn `numeric(10,0)`; sau khi đối chiếu `10 000 000 000` có 11 chữ số, chọn `bigint` cho khóa nguyên ở cả hai bảng.
  - `metadata jsonb` (5/7): chọn đúng kiểu, xác định đúng khóa thiếu cho SQL `NULL`. Đã giải thích `-->` chứa dấu bắt đầu comment `--`; dùng `metadata ->> 'app_version'` để lấy `text`.
- **Quiz: 24/30**. Đúng 4/5: `1B`, `2D`, `4C`, `5B`. Câu 3 chọn `C` thay vì `A`: chuỗi `2025-01-01 08:00` thiếu offset được hiểu lần lượt là `08:00+00` và `08:00+07` (`01:00+00`) ở hai phiên. Có thể đối chiếu bằng cách đọc cả hai dưới cùng `TimeZone`; đổi múi giờ sau khi nhập không sửa thời điểm đã lưu.
- **Điểm cuối: 89/100 (Đạt)** — lab 40/40, exercise 25/30, quiz 24/30.
- **Bước tiếp theo**: Đọc `lessons/07-constraints/README.md` và bắt đầu **Bài 07 — Constraints & identity**.

## 2026-12-15 — Bài 07: Constraints & identity
- **Trạng thái**: Hoàn thành lab ngày 2026-12-15; hoàn thành bài (Đạt) ngày 2026-12-18.
- **Dự đoán và lý thuyết**: Học viên giải thích đúng vì sao FK mặc định chặn khi thêm đơn trước khách, vì sao index trên `order_id` không tra trực tiếp theo `customer_id`, và vì sao `PRIMARY KEY` chặn ID được gửi trùng dù cột là identity. Trong ví dụ rollback, xác định đúng dòng của B và C còn lại; đã làm rõ ID lần lượt là `102`, `103` vì sequence không thu hồi `101`. Phân biệt được cách `UNIQUE`, `CHECK` và `NOT NULL` xử lý `NULL`.
- **Chuẩn bị**: Xác nhận Docker context `orbstack`, project `pg-engineering-lab`, service `pg` `healthy`, PostgreSQL `17.12`; kết nối `ecommerce`, có dữ liệu trong `shop.orders` và `shop.customers`, không có khách với `customer_id = -1`.
- **Lệnh và kết quả thực hành**:
  - `\d shop.orders` → `order_id` là `generated by default as identity`; `orders_pkey` là B-tree trên `order_id`; `orders_customer_id_fkey` tham chiếu `shop.customers(customer_id)`; `orders_status_check` giới hạn `new`, `paid`, `cancelled`.
  - `BEGIN; INSERT INTO shop.orders (customer_id, status) VALUES (-1, 'paid'); ROLLBACK;` → lỗi dự kiến tại `orders_customer_id_fkey`: `Key (customer_id)=(-1) is not present in table "customers".` Sau lỗi, `ROLLBACK` kết thúc transaction.
  - `SELECT tablename, indexname, indexdef FROM pg_indexes WHERE schemaname = 'shop' ORDER BY tablename, indexname;` → `7` index; `customers_pkey` là unique B-tree trên `shop.customers(customer_id)`. `shop.orders` chỉ có `orders_pkey` trên `order_id`, dù có FK trên `customer_id`.
- **Lab: 40/40**. Có output cả ba bước, bao gồm lỗi FK dự kiến và `ROLLBACK`.
- **Exercise: 28/30**:
  - Mã đơn nguồn (15/15): chọn đúng `external_order_code text NOT NULL UNIQUE` và giải thích được vì sao hai lần thử ghi có thể nhận ID tự sinh khác nhau.
  - Số lượng (13/15): chọn đúng `NOT NULL` và điều kiện `> 0`, dự đoán đúng `-2` gây lỗi. Đã bổ sung cú pháp `quantity integer NOT NULL CHECK (quantity > 0)` và làm rõ rằng một dòng vi phạm làm thất bại cả câu `INSERT` nhiều dòng. Đây là bài thiết kế, chưa chạy SQL.
- **Quiz: 24/30**. Đúng 4/5: `1C`, `2A`, `3D`, `5C`. Câu 4 chọn `A` thay vì `B`: `0 > 0` là `FALSE` nên bị `CHECK` chặn; `NULL > 0` cho kết quả không xác định nên được cho qua nếu thiếu `NOT NULL`.
- **Điểm cuối: 92/100 (Đạt)** — lab 40/40, exercise 28/30, quiz 24/30.
- **Bước tiếp theo**: Đọc `lessons/08-design/README.md` và bắt đầu **Bài 08 — OLTP, normalization & analytics**.
