# PgBouncer (optional local)
Nếu có Homebrew: `brew info pgbouncer`, `brew install pgbouncer`. Dùng pgbouncer trên host cùng PostgreSQL core port 55432. Tạo file cấu hình lab ở thư mục này, không commit credentials thật:
```ini
[databases]
ecommerce = host=127.0.0.1 port=55432 dbname=ecommerce
[pgbouncer]
listen_addr = 127.0.0.1
listen_port = 56432
auth_type = plain
auth_file = userlist.txt
pool_mode = transaction
default_pool_size = 3
max_client_conn = 20
admin_users = lab_admin
```
`userlist.txt`: `"lab_admin" "lab_only_password"`. chmod 600 hai file. Chạy từ thư mục chứa file: `pgbouncer pgbouncer.ini`. Nếu port core khác, đổi config. Mở các terminal bằng psql host `psql -h 127.0.0.1 -p 56432 -U lab_admin -d ecommerce`; dùng `SHOW POOLS;` trên database `pgbouncer`; so sánh pg_stat_activity trực tiếp với clients. Chỉ dùng plain auth loopback lab; production dùng SCRAM/TLS phù hợp. Dừng PgBouncer bằng Ctrl-C; xóa file password lab nếu muốn. Nếu không có psql host, cài client phù hợp hoặc dùng GUI. Docs https://www.pgbouncer.org/config.html
