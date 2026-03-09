# Market Monitor

AI-powered thematic market intelligence system for commodities, sectors, and company exposure.

## Project Description

Market Monitor is an open-source platform designed to monitor investable themes such as oil, iron ore, niobium, energy transition, and other supply-chain narratives. Instead of only tracking price series, the system connects commodity signals, macro context, news flow, and public-company exposure to produce actionable market intelligence.

The product goal is to answer questions such as:

- What changed in a theme today?
- Which companies are most exposed to that move?
- What evidence supports the change?
- Should this become an alert, a watchlist item, or a research brief?

## System Architecture

The repository follows a modular architecture:

- `src/collectors/`: data ingestion from market and alternative sources
- `src/features/`: feature engineering and factor pipelines
- `src/models/`: predictive and ranking models for opportunity detection
- `src/agents/`: AI agents for analysis orchestration and decision support
- `src/reports/`: report generation and communication artifacts
- `data/`: local storage for raw, intermediate, and curated datasets
- `configs/`: runtime and model configuration files
- `jobs/`: scheduled and batch workflows
- `docs/`: technical documentation and design decisions
- `tests/`: automated test suite

High-level flow:

1. Collect theme-relevant data (prices, macro, news, company exposure, filings)
2. Build normalized datasets and thematic feature sets
3. Detect events, trend shifts, and exposure changes
4. Use AI agents to synthesize signals into explainable briefs
5. Generate alerts, reports, and monitoring dashboards

## Installation

### 1. Clone repository

```bash
git clone <your-repo-url>
cd market-monitor
```

### 2. Create virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install --upgrade pip
pip install -e .
```

### 4. Run tests

```bash
pytest
```

## Example Usage

Example (initial price collection module):

```python
from src.collectors.price_collector import PriceCollector

collector = PriceCollector(data_dir="data")
df = collector.download(
    tickers=["PETR4.SA", "VALE3.SA"],
    start="2020-01-01",
    end="2025-01-01",
    interval="1d",
    save_parquet=True,
)

print(df.head())
```

## Roadmap

- [ ] Theme registry and source catalog
- [ ] Commodity and proxy price collectors
- [ ] News and event ingestion pipeline
- [ ] Company exposure knowledge base
- [ ] Signal engine for anomaly and catalyst detection
- [ ] AI research and thesis generation agents
- [ ] Alerting, dashboard, and customer-facing reports

See detailed plans in `docs/roadmap.md` and the issue seed list in `docs/github_issue_backlog.md`.

## License

This project is licensed under the MIT License. See `LICENSE` for details.
