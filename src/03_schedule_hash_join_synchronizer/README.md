# Chapter 03 — Schedule Hash-Join Synchronizer & Formula Injection

> **Role in the Operational Belt:** **Stage 3 (Master Schedule Ingestion)** — Executes standalone to synchronize national rollout schedules (`PN_SCHEDULE`) with technical scopes (`SOLUTIONS`), ensuring Chapter 04 validates against up-to-date interventions instead of stale copies.

---

## The Real-World Pain & Development Journey

Synchronizing regional rollout schedules with multi-thousand-row technical solution sheets originally required opening massive workbooks, filtering by region in the Excel UI, copying visible slices, and running sequential loops deleting unmatched rows one by one.

While moving that workflow from VBA into Python + Excel bridges, **three real-world hurdles shaped the design**:
1. **$O(N^2)$ `Row.Delete` Freezes:** Deleting non-matching rows inside Excel triggers layout recalculations and memory shifts on every iteration.
2. **Cross-Process COM Errors (`-2146827284`) & Formatting Loss:** Passing massive tables directly over COM or overwriting pre-formatted sheets stripped operational colors/borders or collided with active worksheet event listeners.
3. **Broken Downstream Formulas When Row Counts Change:** Human coordinators edit status cells in the synchronized sheet all day, so static hardcoded counts broke daily tracking.

### Engineering Resolution
- Replaced sequential row deletion with an **$O(N)$ in-memory hash-set join** (`valid_keys = set(...)` + `Series.isin(valid_keys)`), emitting only matching rows cleanly.
- Synthesized **row-dimensioned dynamic Excel formulas** (`build_schedule_control_formulas` and `build_solution_relational_formulas`) calibrating `=COUNTIF(...)` and `=XLOOKUP(...)` precisely to rows `2..N+1`, injecting relational columns into `A..E` while preserving raw payload alignment at Column `F`.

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

---

## Standalone CLI Quickstart

```bash
python data/mock/generate_mock_data.py
python -m src.03_schedule_hash_join_synchronizer.synchronizer \
  --source data/mock/secondary_rollout_source.xlsx \
  --output data/output/synchronized_rollout_control.xlsx \
  --regions REG_CENTRAL REG_SOUTH
```
