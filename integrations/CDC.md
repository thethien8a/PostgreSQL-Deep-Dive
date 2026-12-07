# CDC lab
Core compose phải chạy. Tạo publication trong core psql `CREATE PUBLICATION course_pub FOR TABLE shop.orders;`. Dùng Kafka + Kafka Connect (Debezium PostgreSQL plugin) local: theo https://debezium.io/documentation/reference/stable/tutorial.html và https://debezium.io/documentation/reference/stable/connectors/postgresql.html ; chọn tag tương thích CPU/architecture (không dùng production broker). Connect container phải tham gia network `pg-engineering-lab_default` để resolve `pg`; kiểm tra `docker network inspect pg-engineering-lab_default`. Connect REST chỉ bind localhost 8083 (đổi nếu trùng). Đã kèm `infrastructure/cdc/compose.yaml` dùng Debezium 3.4; dựa trên https://github.com/debezium/debezium-examples/blob/main/tutorial/docker-compose-postgres.yaml và https://debezium.io/documentation/reference/3.4/tutorial.html . Tutor kiểm tra image architecture/port trước khi chạy.
```sh
docker compose up -d --wait
docker compose -f infrastructure/cdc/compose.yaml up -d
docker compose -f infrastructure/cdc/compose.yaml logs --tail=80 connect
```
Chờ REST ready rồi đăng ký connector. Kafka chạy single-broker chỉ cho lab. Dùng `docker compose -f infrastructure/cdc/compose.yaml exec kafka /kafka/bin/kafka-console-consumer.sh --bootstrap-server kafka:9092 --topic course.shop.orders --from-beginning --max-messages 3` (kiểm tra path bằng ls nếu image đổi). Sau cleanup connector và slot đã xác nhận, dừng stack CDC bằng `docker compose -f infrastructure/cdc/compose.yaml down`. Không dùng stack này cho dữ liệu thật. Nếu image không hỗ trợ ARM64, xác minh OrbStack emulation hoặc dùng tag phù hợp theo docs.
```sh
curl -fsS http://localhost:8083/connector-plugins
curl -fsS -X POST http://localhost:8083/connectors -H 'Content-Type: application/json' --data @integrations/cdc-connector.json
curl -fsS http://localhost:8083/connectors/course-postgres/status
```
Consume `course.shop.orders` bằng kafka-console-consumer tương ứng Kafka image đã chọn. Quan sát snapshot op=r, thay đổi status trên một đơn riêng để có op=u. Pause: `curl -fsS -X PUT http://localhost:8083/connectors/course-postgres/pause`; SQL UPDATE nhỏ; kiểm tra `pg_replication_slots` như bài 49. Resume `curl -fsS -X PUT http://localhost:8083/connectors/course-postgres/resume`; chờ status và event. Khi cleanup, delete connector trước, xác minh inactive slot course_cdc rồi quyết định drop; không tự drop slot không thuộc lab. Bài 49 có lab slot standalone nếu không đủ RAM hoặc chưa dựng được Kafka. CDC connector dùng superuser giả để đơn giản; production least privilege. Không khẳng định end-to-end CDC đạt nếu chỉ chạy slot standalone.
