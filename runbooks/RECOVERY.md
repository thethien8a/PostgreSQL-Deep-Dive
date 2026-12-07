# Recovery lab (stack riêng, chạy từ root)
Đây là lab một lần trên named volumes mới, không rerun copy vào restore volume đã có dữ liệu. Không bind port ra host. Cần dung lượng cho 3 bản PGDATA và WAL. Mọi lệnh dưới đây đều dùng file compose riêng. Không dùng `down -v` để reset nếu chưa xác nhận.

## A. Khởi tạo
```sh
cd infrastructure/recovery
docker compose up -d --wait primary
docker compose exec -u root primary sh -c 'chown postgres:postgres /archive /backup /restore && chmod 700 /backup /restore'
docker compose exec primary psql -U lab_admin -d recovery_lab -c 'CREATE TABLE marker(id int PRIMARY KEY); INSERT INTO marker VALUES(1);'
```
## B. Base backup
```sh
docker compose exec -u postgres primary pg_basebackup -U lab_admin -D /backup/base -Fp -Xs -P
docker compose exec -u postgres primary pg_verifybackup /backup/base
```
Kiểm tra `pg_stat_archiver`, nếu archive permission fail thì sửa trước khi tiếp tục. Backup target phải trống. Local socket auth trong image lab mặc định; nếu cần password, dùng PGPASSWORD lab (không áp vào production).

## C. Tạo target trước lỗi
```sh
docker compose exec primary psql -U lab_admin -d recovery_lab -c "SELECT pg_create_restore_point('before_drop');"
docker compose exec primary psql -U lab_admin -d recovery_lab -c 'INSERT INTO marker VALUES(2);'
# Chỉ DROP bảng marker stack recovery, sau khi tutor kiểm tra backup
docker compose exec primary psql -U lab_admin -d recovery_lab -c 'DROP TABLE marker;'
docker compose exec primary psql -U lab_admin -d recovery_lab -c 'SELECT pg_switch_wal();'
docker compose exec primary psql -U lab_admin -d recovery_lab -c 'SELECT * FROM pg_stat_archiver;'
docker compose exec primary ls -l /archive
```
Chờ archiver hoàn tất và xác minh archive file cho segment của restore point; xem `SELECT pg_walfile_name(pg_current_wal_lsn());` trước switch nếu cần. Không start restore nếu archive chưa đầy đủ.

## D. Restore đích mới
```sh
docker compose exec -u postgres primary sh -c 'test -z "$(ls -A /restore)" && cp -a /backup/base/. /restore/ && touch /restore/recovery.signal && chmod 700 /restore'
docker compose --profile restore up -d restored
docker compose logs --tail=100 restored
docker compose exec restored psql -U lab_admin -d recovery_lab -c 'SELECT pg_is_in_recovery(), * FROM marker;'
```
Kỳ vọng chỉ id=1; marker 2 và DROP không được replay. `pg_is_in_recovery` false sau promote. Nếu failed target: kiểm tra archive, timeline, restore_command, permissions và logs. Không sửa target thành latest chỉ để test pass. Ghi RTO từ bắt đầu restore đến query thành công. Dừng stack bằng `docker compose --profile restore down` (giữ volumes), quay về root `cd ../..`. Base backup chứa WAL để tự nhất quán; archive tiếp nối tới target. Bài này không chứng minh archive bền vững ngoài máy.
