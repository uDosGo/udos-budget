# udos-budget

Budget policy, token consumption metering, and cost guard plugin for the uDos ecosystem.

## Purpose

`udos-budget` provides local-first metering and enforcement for external LLM API and compute usage:
- **Usage Tracking:** Records token usage, request counts, and estimated cost per provider/model.
- **Budget Guardrails:** Enforces soft warnings and hard cutoffs to prevent unintended runaway spending.
- **Privacy & Sovereignty:** Aggregates accounting locally under `UDOS_HOME` without external telemetry.

## Routes

Exposed under `/api/budget` in uCore:
- `GET /api/budget/status` — Current spending against active limits and alert status.
- `GET /api/budget/usage` — Historical breakdown of model invocations and costs.
- `POST /api/budget/reload` — Reloads budget policies from local configuration.

## Installation

```bash
pip install -e .
```

## License

Apache 2.0.
