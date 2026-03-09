# AI Agents Design

## Objective

Define a practical multi-agent architecture that transforms market data and external context into explainable medium to long-term investment opportunities for B3-listed assets.

## Core Principles

- Deterministic pipelines for data/model stages; probabilistic reasoning only in agent synthesis
- Clear separation between retrieval, analysis, critique, and reporting responsibilities
- Structured outputs (JSON/Pydantic) to reduce ambiguity and improve automation
- Human-auditable evidence links for every recommendation

## Agent Topology

### 1. Orchestrator Agent

Responsibilities:

- Coordinate execution flow across specialist agents
- Enforce run configuration (date, universe, horizon)
- Aggregate intermediate outputs into final decision package

Inputs:

- Job configuration, ticker universe, model outputs

Outputs:

- Run manifest with status and artifact pointers

### 2. Quant Analyst Agent

Responsibilities:

- Interpret model scores and factor exposures
- Produce structured opportunity/risk summaries per ticker
- Flag contradictory signals and unstable predictions

Inputs:

- Feature snapshots, model predictions, backtest diagnostics

Outputs:

- Quant summary objects with confidence annotations

### 3. Research Agent (RAG)

Responsibilities:

- Retrieve relevant external context (news, filings, macro events)
- Summarize evidence related to each candidate asset
- Ground statements with citations and timestamps

Inputs:

- Ticker, sector, query intents, retrieval index

Outputs:

- Evidence bundle with scored relevance and recency

### 4. Risk Agent

Responsibilities:

- Evaluate downside scenarios, concentration, and volatility risk
- Check exposure limits and risk policy constraints
- Issue risk verdict for each proposed opportunity

Inputs:

- Portfolio constraints, volatility/factor metrics, event context

Outputs:

- Risk assessment with hard/soft constraint outcomes

### 5. Thesis Writer Agent

Responsibilities:

- Convert quantitative and qualitative inputs into concise investment theses
- Produce standardized recommendation templates
- Emit rationale, horizon, catalysts, and invalidation conditions

Inputs:

- Quant summary, evidence bundle, risk assessment

Outputs:

- Final thesis document in structured and markdown forms

## Execution Workflow

1. Orchestrator initializes run and candidate universe.
2. Quant Analyst scores and ranks opportunities.
3. Research Agent retrieves supporting/contradicting evidence.
4. Risk Agent validates constraints and scenario risks.
5. Thesis Writer builds final opportunity briefs.
6. Orchestrator exports report artifacts.

## Data Contracts

Recommended message schema fields:

- `run_id`
- `ticker`
- `horizon_months`
- `signal_score`
- `confidence`
- `evidence`
- `risk_verdict`
- `recommendation`
- `generated_at`

Use Pydantic models to enforce schema consistency between agents.

## Guardrails

- No recommendation without explicit evidence references
- No high-confidence output when evidence is stale beyond configured thresholds
- Mandatory risk review before final publication
- Full trace logging for reproducibility and auditing

## Observability

Track per-run metrics:

- Agent latency and failure rates
- Retrieval hit quality (relevance/recency)
- Recommendation acceptance/rejection rates
- Drift indicators for model and data pipelines

## Initial Implementation Plan

- Implement typed interfaces for agent inputs/outputs
- Build mock orchestrator with deterministic stubs
- Add integration tests for end-to-end message flow
- Introduce retrieval-backed research agent after core pipeline stabilizes
