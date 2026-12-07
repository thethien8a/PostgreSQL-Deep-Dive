import os
import psycopg
DSN=os.getenv('LAB_DSN','postgresql://lab_admin:lab_only_password@127.0.0.1:55432/ecommerce')
# Deliberately small full-overlap example: bounded overlap mitigates but cannot guarantee late data completeness.
def run():
    with psycopg.connect(DSN) as conn:
        with conn.cursor() as cur:
            cur.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ")
            cur.execute("CREATE TABLE IF NOT EXISTS public.batch_sink(id bigint PRIMARY KEY,status text,updated_at timestamptz)")
            cur.execute("CREATE TABLE IF NOT EXISTS public.batch_checkpoint(name text PRIMARY KEY, watermark timestamptz NOT NULL)")
            cur.execute("INSERT INTO public.batch_checkpoint VALUES('orders','1970-01-01 UTC') ON CONFLICT DO NOTHING")
            cur.execute("SELECT watermark FROM public.batch_checkpoint WHERE name='orders' FOR UPDATE")
            watermark=cur.fetchone()[0]
            cur.execute("""INSERT INTO public.batch_sink SELECT order_id,status,updated_at FROM shop.orders WHERE updated_at >= %s - interval '1 day' ON CONFLICT(id) DO UPDATE SET status=excluded.status,updated_at=excluded.updated_at WHERE excluded.updated_at >= batch_sink.updated_at""",(watermark,))
            affected=cur.rowcount
            if os.getenv('LAB_FAIL')=='1':
                raise RuntimeError('intentional lab failure before checkpoint')
            cur.execute("UPDATE public.batch_checkpoint SET watermark=greatest(watermark,(SELECT max(updated_at) FROM shop.orders)) WHERE name='orders'")
            print('affected:',affected)
if __name__=='__main__': run()
