# JDBC benchmark
Host Java + Spark/PySpark compatible versions needed. Check `java -version`, `spark-submit --version`; install in separate venv according to Spark docs if absent. Use PostgreSQL JDBC driver compatible with Java/Spark from https://jdbc.postgresql.org/download/ ; choose verified version. Set `LAB_UPPER` to max(id) in bench.orders; use 100k before scaling. Example shell (replace version placeholder):
```sh
LAB_PARTITIONS=1 spark-submit --packages org.postgresql:postgresql:<JDBC_VERSION> integrations/spark_jdbc.py
LAB_PARTITIONS=4 spark-submit --packages org.postgresql:postgresql:<JDBC_VERSION> integrations/spark_jdbc.py
```
Compare same row count, 3 repeated runs, note cache/driver start overhead. Script forces data iteration; Spark Connect does not support RDD, so use local classic Spark for this lab. Monitor pg_stat_activity during runs; limit concurrency and do not collect all rows. JDBC bounds set stride, not filter. If no runtime installed, do not claim benchmark; use EXPLAIN and design exercise while preparing. Docs https://spark.apache.org/docs/latest/sql-data-sources-jdbc.html .
