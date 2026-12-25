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
        "interval": 5
    }
}
ws.send(json.dumps(params, indent=6))

for _ in range(11):
    test = ws.recv()
    print(test)

ws.close()
