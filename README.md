# Crypto Charting Platform

A crypto charting app that takes data from a Kraken endpoint, stores it in PostgreSQL and shows it as 1-minute candlesticks. The focus of this project is data engineering.

## What it does

- **Ingest:** Python gets market data for BTC/USD from Kraken.
- **Store:** the data is saved in PostgreSQL, running in Docker.
- **Display:** an HTML and JavaScript frontend shows 1-minute candlesticks.

![1-minute candlestick chart](https://github.com/Quavo-davo/Charting-Platform/blob/main/snapshot.png?raw=true)

*This screenshot is a snapshot. I was struggling to get it working like a real streaming chart.*

```
Kraken  ->  Python  ->  PostgreSQL (Docker)  ->  HTML/JS candlestick chart
```

## Tech stack

- Python
- PostgreSQL in Docker
- HTML and JavaScript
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

- You might have to use 2 terminals and it still might not work, but it was working before.
- The first time it worked it was a snapshot. The second time, with the 2 terminals, it was almost working as it should, but I got a connection timed out and haven't tried after that.
