import pandas as pd
from streaming_pipe.db import get_conn, init_db, upsert_candles
from websocket import create_connection
import json

ws = create_connection("wss://ws.kraken.com/v2")
params = {
    "method": "subscribe",
    "params": {
        "channel": "ohlc",
        "symbol": [
            "BTC/USD"
        ],
        "interval": 1
    }
}
ws.send(json.dumps(params, indent=6))


def parsed(fd):
    df = pd.DataFrame(fd['data'])
    df = df.rename(columns={'trades': 'trade_count', 'interval': 'interval_min'})
    df['interval_begin'] = pd.to_datetime(df['interval_begin'], utc=True)
    df = df.dropna(subset=['interval_min','interval_begin','trade_count'])
    df = df[['symbol', 'open','high','low','close','volume','vwap','trade_count','interval_begin','interval_min']]
    return df 

conn = get_conn(); init_db(conn)

try:
    while True:
        raw = ws.recv()
        msg = json.loads(raw)
        if msg.get('channel') == 'ohlc':
            df = parsed(msg)
            upsert_candles(conn,df)
except KeyboardInterrupt:
    print("Process stopped manually.")

finally:
    ws.close()
    conn.close()
