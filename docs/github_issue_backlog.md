# GitHub Issue Backlog

This file translates the roadmap into a practical issue sequence for the initial product build. The order below is optimized for getting to a usable thematic monitor quickly, not for building the full long-term platform upfront.

## Epic 1 - Product Foundation

### Issue 1 - Define the initial theme catalog

Goal:

- Choose the first 3 to 5 themes for MVP (example: oil, iron ore, niobium, gold, soybeans)
- Define aliases, related assets, and business questions for each theme

Acceptance criteria:

- A versioned theme registry exists in `configs/themes/`
- Each theme includes `slug`, `name`, `description`, `keywords`, and `related_assets`
- README and docs mention the selected MVP themes

### Issue 2 - Create source inventory and freshness policy

Goal:

- List which sources feed each theme and how often each one must refresh

Acceptance criteria:

- Source inventory documented in `docs/`
- Every source has owner, cadence, schema expectation, and fallback plan
- Freshness SLA defined for price data, news, and exposure mappings

### Issue 3 - Standardize event schema

Goal:

- Define the canonical record for a theme event

Acceptance criteria:

- Pydantic model created for `ThemeEvent`
- Fields include `theme`, `timestamp`, `signal_type`, `headline`, `evidence`, `entities`, and `severity`
- Tests cover valid and invalid payloads

## Epic 2 - Data Ingestion

### Issue 4 - Add commodity and proxy price collectors

Goal:

- Ingest price series for themes directly or through liquid proxies

Acceptance criteria:

- Collector supports futures, ETFs, FX pairs, or public proxies when spot data is unavailable
- Output is normalized to the project schema
- Tests cover single-series and multi-series downloads

### Issue 5 - Add news ingestion pipeline for themes

Goal:

- Pull theme-specific headlines and store them with timestamps and source metadata

Acceptance criteria:

- News collector supports keyword-based theme queries
- Raw payloads and normalized records are persisted separately
- Duplicate detection is implemented

### Issue 6 - Persist normalized data in DuckDB

Goal:

- Stop relying only on loose files and create a queryable local analytical store

Acceptance criteria:

- DuckDB database stores prices, news, events, and entity mappings
- Load jobs are idempotent
- Basic validation queries are documented

## Epic 3 - Theme Intelligence

### Issue 7 - Build company exposure mapping

Goal:

- Connect each theme to listed companies, assets, suppliers, or downstream beneficiaries

Acceptance criteria:

- Exposure table exists with `entity`, `theme`, `exposure_type`, `confidence`, and `evidence`
- Initial mappings for at least 10 companies are documented
- Manual override workflow exists

### Issue 8 - Implement signal detection rules

Goal:

- Detect relevant changes before using any complex AI layer

Acceptance criteria:

- Rules cover price shock, volatility spike, news burst, and cross-source confirmation
- Signals generate structured event records
- Backfill run can produce historical examples

### Issue 9 - Rank impacted companies for a theme event

Goal:

- Convert a theme movement into a practical company watchlist

Acceptance criteria:

- Ranking combines exposure mapping, recent market behavior, and event strength
- Top impacted entities are returned with justification
- Output is reproducible for the same inputs

## Epic 4 - AI Layer

### Issue 10 - Implement research agent with citations

Goal:

- Summarize what happened without producing unsupported claims

Acceptance criteria:

- Agent returns structured evidence bundles with timestamps and source links
- Unsupported or stale evidence downgrades confidence
- Integration test covers at least one end-to-end research flow

### Issue 11 - Implement thesis writer for theme briefs

Goal:

- Turn signals and evidence into something sellable to a user

Acceptance criteria:

- Output includes summary, why it matters, impacted entities, risks, and invalidation conditions
- Markdown and JSON outputs are both supported
- Templates are consistent across themes

### Issue 12 - Add critic/risk review agent

Goal:

- Prevent shallow or one-sided conclusions

Acceptance criteria:

- Every generated brief includes counterpoints or uncertainty notes
- Missing evidence blocks high-confidence alerts
- Review step is visible in logs and artifacts

## Epic 5 - Product Surface

### Issue 13 - Create daily monitor report

Goal:

- Generate a daily digest per theme

Acceptance criteria:

- Report shows key moves, notable headlines, impacted companies, and recommended follow-up
- Output is generated from a single scheduled command
- Historical reports are stored

### Issue 14 - Add real-time or near-real-time alerts

Goal:

- Notify when a theme crosses an actionable threshold

Acceptance criteria:

- Alert thresholds are configurable per theme
- Alerts include evidence and impacted entities
- Duplicate alert suppression is implemented

### Issue 15 - Build MVP dashboard

Goal:

- Give users one place to inspect themes, signals, and companies

Acceptance criteria:

- Dashboard supports theme selection, event timeline, and impacted-entity view
- Freshness timestamps are visible
- Broken or stale sources are surfaced explicitly

## Epic 6 - Commercial Readiness

### Issue 16 - Add customer personas and output modes

Goal:

- Tailor the product for different buyers instead of one generic monitor

Acceptance criteria:

- At least three personas documented (trader, RI team, corporate strategy, buy-side analyst, etc.)
- Report modes vary by persona
- Example outputs exist for each persona

### Issue 17 - Measure precision of alerts

Goal:

- Validate whether the monitor is actually useful

Acceptance criteria:

- Post-event review workflow is defined
- Precision and noise metrics are tracked
- False positive examples are documented

### Issue 18 - Package the first sellable workflow

Goal:

- Define the narrow wedge you can charge for first

Acceptance criteria:

- One paid use case is documented end-to-end
- Inputs, outputs, SLA, and delivery channel are clear
- Demo script exists for sales conversations

## Suggested Milestones

### Milestone 1 - MVP data backbone

Issues:

- 1, 2, 3, 4, 5, 6

### Milestone 2 - First usable monitor

Issues:

- 7, 8, 9, 13

### Milestone 3 - Explainable intelligence

Issues:

- 10, 11, 12, 14

### Milestone 4 - Commercial packaging

Issues:

- 15, 16, 17, 18
