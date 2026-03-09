# Architecture

## Purpose

Market Monitor is an AI-powered market intelligence system focused on the Brazilian stock market. It is designed to identify medium to long-term investment opportunities in the 6-month to 5-year horizon.

## Design Principles

- Modular boundaries between collection, processing, modeling, and reporting
- Reproducible pipelines with deterministic configurations
- Extensible AI agent framework for analysis and orchestration
- Testable components with clear input/output contracts
- Separation of raw data, engineered data, and model artifacts

## Component Overview

### 1. Data Collection Layer (`src/collectors/`)

Responsibilities:

- Download market data (OHLCV) and metadata from providers such as Yahoo Finance
- Ingest fundamentals, macroeconomic series, and news in future iterations
- Normalize schemas and timestamp handling

Inputs:

- Ticker universe, date range, interval, provider credentials

Outputs:

- Standardized tabular datasets in local storage (`data/`) and/or DuckDB

### 2. Feature Engineering Layer (`src/features/`)

Responsibilities:

- Compute technical, statistical, and factor-based features
- Build horizon-specific features for medium/long-term forecasting
- Validate feature quality and leakage constraints

Inputs:

- Clean historical market/fundamental/news data

Outputs:

- Training-ready feature matrices and feature metadata

### 3. Modeling Layer (`src/models/`)

Responsibilities:

- Train ranking/classification/regression models for opportunity scoring
- Support baseline ML and gradient boosting approaches (e.g., LightGBM)
- Evaluate performance by period, sector, and risk bucket

Inputs:

- Feature matrices, target definitions, split configuration

Outputs:

- Fitted models, evaluation metrics, and inference scores

### 4. AI Agents Layer (`src/agents/`)

Responsibilities:

- Orchestrate multi-step analytical workflows
- Combine quantitative outputs with qualitative context (news, filings)
- Produce explainable investment theses and risk flags

Inputs:

- Model outputs, retrieved context, strategy constraints

Outputs:

- Structured insights for reporting and decision support

### 5. Reporting Layer (`src/reports/`)

Responsibilities:

- Generate periodic opportunity reports and watchlists
- Create machine-readable and human-readable outputs
- Feed downstream dashboards and alerting channels

Inputs:

- Agent conclusions, model scores, attribution metrics

Outputs:

- Markdown/HTML reports, dataset exports, dashboard payloads

## Data Architecture

Storage conventions:

- `data/raw/`: unmodified external data pulls
- `data/processed/`: normalized and cleaned datasets
- `data/features/`: feature tables for training/inference
- `data/artifacts/`: model binaries, metadata, and diagnostics

Schema guidelines:

- Use normalized datetime index (`UTC`) when possible
- Include `ticker` as an explicit column for multi-asset datasets
- Keep OHLCV naming consistent: `open`, `high`, `low`, `close`, `volume`

## Execution Model

- Ad-hoc runs: local script/module execution for development
- Scheduled jobs: periodic ingestion/training/report generation via `jobs/`
- Configuration-first behavior using files in `configs/`

## Quality and Reliability

- Unit and integration tests in `tests/`
- CI workflow to run linting and test suite on pull requests
- Reproducible environments managed via `pyproject.toml`

## Security and Governance (Planned)

- Secret management through environment variables and `.env`
- Data source auditing and attribution metadata
- Model and signal provenance tracking for each report
