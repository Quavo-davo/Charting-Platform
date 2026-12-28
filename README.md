# Crypto Charting Platform

A crypto charting app that takes data from a Kraken endpoint, stores it in PostgreSQL and shows it as 1-minute candlesticks. The focus of this project is data engineering.

## What it does

- **Ingest:** Python gets market data for BTC/USD from Kraken.
- **Store:** the data is saved in PostgreSQL, running in Docker.
- **Display:** an HTML and JavaScript frontend shows 1-minute candlesticks.

![1-minute candlestick chart](https://github.com/Quavo-davo/Charting-Platform/blob/main/snapshot.png?raw=true)

*This screenshot is a snapshot.The frontend is intentionally minimal the goal of this project is the data pipeline behind it, not the UI but I was struggling to get it working like a real streaming chart .*

```
Kraken  ->  Python  ->  PostgreSQL (Docker)  ->  HTML/JS candlestick chart
```

## Tech stack

- Python
- PostgreSQL in Docker
- HTML and JavaScript

Data engineering highlights

Streaming ingestion from an external API — the collector continuously polls Kraken and handles the raw payload shape returned by the exchange.

Time-series storage in PostgreSQL — trades are persisted with timestamps and normalized fields suitable for downstream aggregation.

1-minute OHLCV candlestick aggregation — raw trade data is bucketed into 1-minute open/high/low/close/volume candles, the standard representation for financial time series, and transformed before it reaches the frontend.

Containerized database — PostgreSQL runs via docker compose, so the storage layer is reproducible and isolated from the host machine.

Separation of concerns — collector, database layer, and web server are split into distinct modules (collector.py, db.py, web.py) so each stage of the pipeline can be run and tested independently.

Reproducible environment — dependencies are pinned with uv.lock and pyproject.toml.

Incremental development with spike scripts — scripts/spike_feed.py and scripts/test_db.py were used to validate the Kraken feed and database writes before wiring them into the main pipeline.
    
## Project structure

```
├── README.md
├── compose.yaml
├── pyproject.toml
├── scripts
│   ├── spike_feed.py
│   └── test_db.py
├── src
│   └── streaming_pipe
│       ├── __init__.py
│       ├── chart.html
│       ├── collector.py
│       ├── db.py
│       └── web.py
└── uv.lock
```
## How to run

The script is run manually. You may need two terminals.

```bash
docker compose  up -d

# Terminal 1
uv run src/streaming_pipe/web.py

# Terminal 2
src/streaming_pipe/collector.py
```



## Design decisions

- **Manual runs.** I chose to only make it work when I run the script manually, due to my compute power.
- **Agent-built frontend.** Since I don't do web dev, my agent built the whole frontend so I could focus on the data engineering part of it.
## Limitations
One-off timeout: The pipeline runs reliably end to end, but a single connection timeout was observed on one run. The cause hasn't been investigated yet. Next step: diagnose the timeout and add retry/backoff handling around the Kraken client.

Frontend rendering: The frontend has gone through a few iterations — it started as a static snapshot, was briefly updating live once, but after further changes it stopped displaying data. Next step: rework the JS/HTML so the chart renders reliably and updates cleanly.

Observability: Add structured logging and basic metrics (rows ingested, last candle timestamp).
- You might have to use 2 terminals and it still might not work, but it was working before.
- The first time it worked it was a snapshot. The second time, with the 2 terminals, it was almost working as it should, but I got a connection timed out and haven't tried after that.
