import os,time
from pyspark.sql import SparkSession
from pyspark.sql import functions as F
spark=SparkSession.builder.master('local[4]').appName('pg-course-jdbc').getOrCreate()
try:
    n=int(os.getenv('LAB_PARTITIONS','1'))
    if not 1<=n<=8: raise ValueError('lab partitions must be 1..8')
    start=time.monotonic()
    df=(spark.read.format('jdbc').option('url',os.getenv('LAB_JDBC_URL','jdbc:postgresql://127.0.0.1:55432/ecommerce')).option('dbtable','bench.orders').option('user','lab_admin').option('password',os.getenv('LAB_PG_PASSWORD','lab_only_password')).option('driver','org.postgresql.Driver').option('partitionColumn','id').option('lowerBound','1').option('upperBound',os.getenv('LAB_UPPER','100000')).option('numPartitions',str(n)).option('fetchsize','1000').load())
    # Disable pushdown of aggregation where supported, force reading payload via RDD; no collection of rows.
    result=df.select('id','amount','payload').rdd.mapPartitions(lambda rows: iter([(sum(1 for _ in rows))])).sum()
    print('rows:',result,'partitions:',df.rdd.getNumPartitions(),'seconds:',round(time.monotonic()-start,2))
finally:
    spark.stop()
