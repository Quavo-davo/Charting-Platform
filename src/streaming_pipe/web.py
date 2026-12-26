from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
from datetime import datetime, timezone
from urllib.parse import urlsplit, parse_qs
from streaming_pipe.db import get_conn, fetch_since

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parts = urlsplit(self.path)

        if parts.path == "/":
            body = Path(__file__).with_name("chart.html").read_bytes()
            ctype = "text/html"

        elif parts.path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return

        elif parts.path == "/points":
            since_str = parse_qs(parts.query).get("since", [None])[0]
            since = (datetime.fromisoformat(since_str) if since_str
                     else datetime(1970, 1, 1, tzinfo=timezone.utc))

            conn = get_conn()
            try:
                rows = fetch_since(conn, since, "BTC/USD", 1)
            finally:
                conn.close()

            candles = [{
                "symbol": r["symbol"],
                "open": float(r["open"]), "high": float(r["high"]),
                "low": float(r["low"]), "close": float(r["close"]),
                "volume": float(r["volume"]), "vwap": float(r["vwap"]),
                "trade_count": int(r["trade_count"]),
                "interval_begin": r["interval_begin"].isoformat(),
                "interval_min": int(r["interval_min"]),
            } for r in rows]

            body = json.dumps(candles).encode()
            ctype = "application/json"

        else:
            self.send_error(404)
            return

        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
ThreadingHTTPServer(("localhost", 8000), Handler).serve_forever()
