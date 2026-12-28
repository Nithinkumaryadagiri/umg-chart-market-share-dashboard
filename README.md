# Chart and Market Share Dashboard

Compute label market share, share change in percentage points and label rankings for weekly market reporting.

Synthetic learning project built to practise the target role skills. No employer, artist or customer data is used.

## Architecture

```mermaid
flowchart LR
  A[Synthetic consumption data] --> B[SQL style aggregation and validation]
  B --> C[KPI and ranking output]
  C --> D[Dashboard review and monitoring]
```

## Run

```bash
python3 main.py
python3 -m unittest -v
```

## Metrics and monitoring

Unit tests cover the core calculation, edge cases and decision rules. In production I would log row completeness, duplicate rates, late platform files, KPI movement and alert precision, with human review before sharing market figures.
