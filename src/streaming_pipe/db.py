import psycopg2
import os 
from dotenv import load_dotenv
from psycopg2.extras import RealDictCursor
load_dotenv()

def get_conn():
    conn = psycopg2.connect(
            host='localhost',
            port=5433,
            user=os.getenv('POSTGRES_USER'),
            password=os.getenv('POSTGRES_PASSWORD'),
            dbname=os.getenv('POSTGRES_DB')
            )
    return conn

def init_db(conn):
    cur = conn.cursor()

    cur.execute(""" CREATE TABLE IF NOT EXISTS crypto_data(
    symbol TEXT NOT NULL,
    interval_min SMALLINT,
    interval_begin TIMESTAMPTZ,
    open NUMERIC,
    high NUMERIC,
    low NUMERIC,
    close NUMERIC,
    volume NUMERIC,
    vwap NUMERIC,
    trade_count INTEGER,
    PRIMARY KEY (symbol,interval_min,interval_begin)
    )
    """)
    cur.execute("TRUNCATE TABLE crypto_data")
    conn.commit()
    cur.close()

def upsert_candles(conn,candles):
    cur = conn.cursor()
    rows = list(candles.itertuples(index=False, name=None))

    cur.executemany(""" INSERT INTO crypto_data (symbol, open,high,low,close,volume,vwap,trade_count,interval_begin,interval_min) 
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    ON CONFLICT(symbol,interval_min,interval_begin)
    DO UPDATE SET open = EXCLUDED.open, high = EXCLUDED.high, low = EXCLUDED.low, close = EXCLUDED.close, volume = EXCLUDED.volume, vwap = EXCLUDED.vwap, trade_count = EXCLUDED.trade_count
    """, rows)
    conn.commit()
    cur.close()


def fetch_since(conn, since, symbol, interval_min):
    sql = """
        SELECT symbol, open, high, low, close, volume, vwap,
               trade_count, interval_begin, interval_min
        FROM crypto_data
        WHERE symbol = %s AND interval_min = %s AND interval_begin >= %s
        ORDER BY interval_begin
    """
    with conn.cursor(cursor_factory=RealDictCursor) as cur:
        cur.execute(sql, (symbol, interval_min, since))
        return cur.fetchall()
