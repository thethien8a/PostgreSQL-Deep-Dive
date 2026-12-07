-- psql -v n=1000000 -f /datasets/benchmark.sql (recreates only bench.orders)
\if :{?n}
\else
\set n 100000
\endif
CREATE SCHEMA IF NOT EXISTS bench;
DROP TABLE IF EXISTS bench.orders;
CREATE TABLE bench.orders AS SELECT g::bigint AS id, (1+g%10000)::int AS customer_id, CASE WHEN g%100=0 THEN 'cancelled' WHEN g%5=0 THEN 'new' ELSE 'paid' END AS status, timestamptz '2025-01-01 00:00+00'+g*interval '1 minute' AS created_at, (g%100000)::numeric/100 AS amount, repeat(md5(g::text),2) AS payload FROM generate_series(1,:n) g;
ALTER TABLE bench.orders ADD PRIMARY KEY(id);
ANALYZE bench.orders;
SELECT count(*),pg_size_pretty(pg_total_relation_size('bench.orders')) FROM bench.orders;
