import pandas as pd
from datetime import datetime, timezone
from streaming_pipe.db import get_conn, init_db, upsert_candles

COLS = [
    "symbol", "open", "high", "low", "close",
    "volume", "vwap", "trade_count", "interval_begin", "interval_min",
]

def frame(rows):
    return pd.DataFrame(rows, columns=COLS)   # order matches your INSERT list

t0 = datetime(2026, 12, 25, 12, 0, tzinfo=timezone.utc)
t1 = datetime(2026, 12, 25, 12, 5, tzinfo=timezone.utc)

conn = get_conn()
init_db(conn)                                  # also truncates

upsert_candles(conn, frame([
    {"symbol": "BTC/USD", "open": 100, "high": 110, "low": 95, "close": 105,
     "volume": 12.5, "vwap": 102, "trade_count": 40,
     "interval_begin": t0, "interval_min": 5},
    {"symbol": "BTC/USD", "open": 105, "high": 112, "low": 104, "close": 108,
     "volume": 8.0, "vwap": 109, "trade_count": 21,
     "interval_begin": t1, "interval_min": 5},
]))

# Revised version of the SAME candle (same symbol/interval/time)
upsert_candles(conn, frame([
    {"symbol": "BTC/USD", "open": 100, "high": 115, "low": 95, "close": 111,
     "volume": 15.0, "vwap": 103, "trade_count": 55,
     "interval_begin": t0, "interval_min": 5},
]))

with conn.cursor() as cur:
    cur.execute("SELECT symbol, interval_begin, close, trade_count FROM crypto_data ORDER BY interval_begin")
    print(cur.fetchall())

conn.close()
