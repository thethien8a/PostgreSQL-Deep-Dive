CREATE SCHEMA IF NOT EXISTS bench;
DROP TABLE IF EXISTS bench.sensor;
CREATE TABLE bench.sensor AS SELECT g AS id, timestamptz '2025-01-01 00:00+00'+g*interval '1 minute' AS ts, g%100 AS device_id, sin(g::double precision) AS reading FROM generate_series(1,100000) g;
ANALYZE bench.sensor;
