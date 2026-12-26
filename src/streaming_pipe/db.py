import psycopg2
import os 
from dotenv import load_dotenv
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
