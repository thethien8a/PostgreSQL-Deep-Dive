#!/bin/bash
set -e
psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" <<'SQL'
CREATE ROLE repl_user WITH LOGIN REPLICATION PASSWORD 'replica_lab_only';
CREATE TABLE public.repl_marker(id bigint PRIMARY KEY, payload text);
SQL
printf '\nhost replication repl_user all scram-sha-256\n' >> "$PGDATA/pg_hba.conf"
