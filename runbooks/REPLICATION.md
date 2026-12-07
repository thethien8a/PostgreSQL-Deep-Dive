# Replication lab (stack riêng)
## A. Streaming
```sh
cd infrastructure/replication
docker compose up -d primary standby
docker compose logs --tail=60 standby
docker compose exec primary psql -U lab_admin -d repl_lab -c "SELECT application_name,state,sync_state FROM pg_stat_replication;"
docker compose exec primary psql -U lab_admin -d repl_lab -c "INSERT INTO repl_marker VALUES (1,'primary') ON CONFLICT DO NOTHING;"
docker compose exec standby psql -U lab_admin -d repl_lab -c "SELECT pg_is_in_recovery(), * FROM repl_marker;"
```
Chờ streaming/replay trước khi kiểm tra marker. Nếu standby lỗi, kiểm tra pg_hba.conf, role replication và log; không tự reset volume. Lab dùng password giả và mạng compose riêng.
## B. Lag
Standby psql: `SELECT pg_wal_replay_pause();`. Primary psql: `INSERT INTO repl_marker SELECT g,repeat('x',100) FROM generate_series(100,1000) g ON CONFLICT DO NOTHING; SELECT application_name,pg_wal_lsn_diff(pg_current_wal_lsn(),replay_lsn) AS replay_bytes FROM pg_stat_replication;`. Standby: `SELECT pg_wal_replay_resume();`. Kiểm tra count và replay lag về gần 0 khi workload dừng. Không dừng replay lâu.
## C. Logical replication
```sh
docker compose --profile logical up -d subscriber
docker compose exec primary psql -U lab_admin -d repl_lab -c 'CREATE PUBLICATION marker_pub FOR TABLE public.repl_marker;'
docker compose exec subscriber psql -U lab_admin -d repl_lab -c 'CREATE TABLE public.repl_marker(id bigint PRIMARY KEY,payload text);'
docker compose exec subscriber psql -U lab_admin -d repl_lab -c "CREATE SUBSCRIPTION marker_sub CONNECTION 'host=primary port=5432 dbname=repl_lab user=lab_admin password=lab_only_password' PUBLICATION marker_pub;"
docker compose exec subscriber psql -U lab_admin -d repl_lab -c 'SELECT * FROM pg_stat_subscription; SELECT count(*) FROM repl_marker;'
```
Chờ initial sync; UPDATE source rồi kiểm tra target. Lab dùng admin để đơn giản; production cần role tối thiểu. Khi kết thúc logical lab, drop subscription ở subscriber **khi primary đang hoạt động** để dọn slot của subscription. `DROP SUBSCRIPTION marker_sub;` chạy ngoài transaction; source `DROP PUBLICATION marker_pub;` nếu không dùng nữa.
## D. Slot retention (core stack)
Quay về root `cd ../..`. Trong core psql:
```sql
SELECT * FROM pg_create_logical_replication_slot('course_slot','pgoutput');
CREATE TABLE IF NOT EXISTS public.slot_probe(id int PRIMARY KEY,payload text);
INSERT INTO public.slot_probe SELECT g,repeat('x',100) FROM generate_series(1,1000) g ON CONFLICT DO NOTHING;
SELECT slot_name,active,restart_lsn,confirmed_flush_lsn,pg_wal_lsn_diff(pg_current_wal_lsn(),restart_lsn) AS retained_bytes FROM pg_replication_slots;
SELECT pg_drop_replication_slot('course_slot');
```
Chỉ drop slot course_slot do mình tạo, sau khi xác nhận inactive; cap không phải hard disk limit. Không bao giờ xóa WAL bằng rm.
## E. Manual failover (sau C và B đã cleanup/resume)
```sh
cd infrastructure/replication
docker compose exec standby psql -U lab_admin -d repl_lab -c 'SELECT pg_is_in_recovery();'
docker compose stop primary
docker compose ps -a
docker compose exec standby psql -U lab_admin -d repl_lab -c 'SELECT pg_promote(true,60);'
docker compose exec standby psql -U lab_admin -d repl_lab -c "SELECT pg_is_in_recovery(); INSERT INTO repl_marker VALUES(99999,'promoted');"
```
Chỉ promote khi primary cũ đã dừng và không thể nhận write. Không chạy `up` lại cả stack sau promote, vì primary cũ divergent. Thảo luận pg_rewind hoặc reinitialize từ primary mới; không tự chạy khi chưa kiểm tra. Kết thúc `docker compose --profile logical down` giữ volumes. Hai standby là mở rộng tùy chọn (mỗi volume riêng). Manual failover không phải HA tự động.
