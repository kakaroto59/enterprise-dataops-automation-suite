# Chapter 03 — Schedule Hash-Join Synchronizer & Formula Injection

Synchronizes national rollout schedules (`PN_SCHEDULE`) with technical scope sheets (`SOLUTIONS`) so downstream validation runs against current regional interventions.

## Why Row-by-Row Deletion Stalled

Previously, syncing these multi-thousand-row workbooks meant opening Excel, filtering by region, copying visible rows, and deleting unmatched records inside a VBA loop. Moving out of Excel macros required handling three practical constraints:

- Calling `Row.Delete` inside Excel shifts worksheet memory and forces layout recalculation on every step ($O(N^2)$ worst case).
- Sending huge tables across COM or overwriting formatted tabs either strips status colors and borders or triggers `-2146827284` COM errors against active event handlers.
- Human coordinators update tracking columns manually during the day, so static counts go stale right away.

## Hash-Join & Formula Alignment

`valid_keys = set(...)` paired with `Series.isin(valid_keys)` filters matching rows in RAM in $O(N)$ instead of deleting rows one by one. For live tracking, `build_schedule_control_formulas` and `build_solution_relational_formulas` size `=COUNTIF(...)` and `=XLOOKUP(...)` ranges to rows `2..N+1`, placing formula columns in `A..E` while keeping raw payload alignment at Column `F`.

```mermaid
flowchart TD
    A["Rollout Workbook<br/>(PN_SCHEDULE + SOLUTIONS)"] --> B["Vectorized Regional Filter<br/>REGIONAL in (REG_CENTRAL, REG_SOUTH)"]
    B --> C["Build O(1) Hash Key Set<br/>valid_keys = set(INTERVENTION_ID)"]
    C --> D["O(N) In-Memory Hash Join<br/>solutions['INTERVENTION_ID'].isin(valid_keys)"]
    B --> E["Synthesize 6 Regional COUNTIF Columns"]
    D --> F["Synthesize 5 XLOOKUP/COUNTIF Columns<br/>Injected at A..E; Payload at F2"]
    E --> G["Synchronized Workbook<br/>(PN_REG_SYNC & SOL_REG_SYNC)"]
    F --> G
```

## Quickstart

```bash
python data/mock/generate_mock_data.py
python -m src.03_schedule_hash_join_synchronizer.synchronizer \
  --source data/mock/secondary_rollout_source.xlsx \
  --output data/output/synchronized_rollout_control.xlsx \
  --regions REG_CENTRAL REG_SOUTH
```
