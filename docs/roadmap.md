# Roadmap

## Product Direction

Build a thematic market intelligence platform that monitors commodities, sectors, and strategic narratives, then links them to public-company exposure and explainable alerts.

The initial wedge is not "generic finance AI". It is:

- detect meaningful movement in a theme
- explain why it changed
- show who is exposed
- emit a report or alert that a user can act on

## Non-Goals for the MVP

Do not optimize for these too early:

- fully automated portfolio recommendations
- broad coverage of every asset class
- heavy predictive modeling before data quality is stable
- complex multi-agent orchestration before the first signal engine works

## Phase 1 - MVP Framing

- [ ] Define the initial theme catalog (3 to 5 themes)
- [ ] Choose the first user persona and delivery format
- [ ] Document the source inventory and freshness policy
- [ ] Define canonical schemas for themes, entities, and events

Exit criteria:

- Clear definition of what a "theme" is in the product
- First buyer/use case identified
- Structured contracts exist for theme events and reports

## Phase 2 - Data Backbone

- [ ] Implement commodity and proxy price collectors
- [ ] Implement theme-driven news ingestion
- [ ] Add DuckDB as the local analytical store
- [ ] Add validation checks for freshness, duplicates, and schema drift

Exit criteria:

- At least three themes can be updated end-to-end from raw data to normalized tables
- Data can be queried reliably by theme and date
- Broken or stale sources are detected automatically

## Phase 3 - Theme Intelligence

- [ ] Build the company exposure knowledge base
- [ ] Add deterministic signal rules (price shock, volatility spike, news burst)
- [ ] Rank impacted companies/entities per theme event
- [ ] Generate structured event records with evidence pointers

Exit criteria:

- The system can answer "what happened, why, and who is exposed?"
- Top impacted entities are ranked with a transparent reason
- Historical event replay works for debugging and demos

## Phase 4 - Explainability Layer

- [ ] Add research retrieval with citations and timestamps
- [ ] Implement thesis generation templates
- [ ] Add counter-argument and risk review step
- [ ] Log provenance for every published output

Exit criteria:

- Every brief contains supporting evidence and uncertainty notes
- Unsupported claims are blocked or downgraded
- Outputs are auditable by a human reviewer

## Phase 5 - Product Surface

- [ ] Generate daily theme reports
- [ ] Add configurable alerting thresholds per theme
- [ ] Build the first dashboard for themes, events, and impacted entities
- [ ] Add watchlists and saved monitor views

Exit criteria:

- A user can inspect theme health from one interface
- Daily reports and alerts run on schedule
- The monitor is useful without reading logs or raw tables

## Phase 6 - Commercial Readiness

- [ ] Create persona-specific output modes
- [ ] Measure alert precision and noise rate
- [ ] Document one paid workflow end-to-end
- [ ] Package demo datasets and a sales-ready walkthrough

Exit criteria:

- The product has a narrow and defensible first paid use case
- Utility can be demonstrated with real examples
- Delivery channel, SLA, and pricing assumptions can be discussed concretely

## Recommended Build Order

1. Theme registry and event schema
2. Price/news ingestion and DuckDB storage
3. Exposure mapping and rule-based signals
4. Daily report generation
5. Evidence-backed AI summaries
6. Alerts and dashboard

## Issue Planning

Use `docs/github_issue_backlog.md` to seed GitHub issues in execution order.
