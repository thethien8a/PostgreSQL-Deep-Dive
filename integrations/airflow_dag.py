# Airflow 3 example. Place in a DAG bundle together with incremental.py or install module in task runtime.
from datetime import datetime, timezone
from airflow.sdk import dag, task
@dag(schedule=None,start_date=datetime(2025,1,1,tzinfo=timezone.utc),catchup=False,tags=['pg-lab'])
def pg_incremental_lab():
    @task
    def ingest():
        from incremental import run
        run()
    ingest()
pg_incremental_lab()
