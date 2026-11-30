# Chapter 06 — In-Memory Rollout SLA ETL & Dashboard

> **Role in the Operational Belt:** **Stage 6 (Field Execution & SLA Observability)** — Closes the loop by tracking daily deployment logs (`New` and `Reuse`) against the synchronized schedule from Chapter 03, computing clean active-cycle durations and visual dashboards without touching desktop Excel recalculations.

---

## The Real-World Pain & Development Journey

Field deployment tracking generated daily semicolon-delimited `.txt`/`.csv` exports for both `New` and `Reuse` site workflows. Originally, analysts manually imported each text file into a heavy `.xlsm` workbook (`QueryTables`), typed snapshot dates by hand, cross-referenced regional schedules with fragile lookups, and waited minutes for Excel to recalculate across multi-day accumulations.

### Engineering Resolution
- Automated **filename regex date extraction** (`(\d{8})-[^\/]+$`) and UTF-8 ingestion directly in RAM (`pd.concat` + `drop_duplicates`), resolving heterogeneous site keys dynamically via `np.where(Reuse -> ACTIVITY, STATION)`.
- Merged daily snapshots with the master regional schedule via `pd.merge` and computed per-stage SLA metrics while **excluding terminal administrative close-out stages** (`23` in New; `27` in Reuse) so management cycle averages reflect true field engineering execution time.
- Exported a clean multi-sheet `.xlsx` deliverable (`New_Flow_Details`, `Reuse_Flow_Details`, `SLA_Dashboard`) anchored with native OpenPyXL `BarChart` visualizations.

```mermaid
flowchart TD
    A["Daily Semicolon Logs<br/>(ddmmyyyy-new.csv / reuse.csv)"] --> B["Regex Date Extraction<br/>(\\d{8})-[^\\/]+$"]
    B --> C["Vectorized Site Key Resolution<br/>np.where(Reuse -> ACTIVITY, STATION)"]
    C --> D["In-Memory Concat & Deduplication<br/>pd.concat + drop_duplicates"]
    E["Master Rollout Schedule (.xlsx)<br/>Filtered by REG_CENTRAL / REG_SOUTH"] --> F["Inner Relational Merge<br/>pd.merge on SITE_ID"]
    D --> F
    F --> G["Vectorized SLA Aggregation<br/>Exclude Terminal Stages (23 / 27)"]
    G --> H["OpenPyXL Workbook Export<br/>Details Tabs + SLA_Dashboard + BarCharts"]
```

---

## Standalone CLI Quickstart

```bash
python data/mock/generate_mock_data.py
python -m src.06_rollout_sla_etl_dashboard.pipeline \
  --log New=data/mock/23112026-new_flow.csv \
  --log Reuse=data/mock/23112026-reuse_flow.csv \
  --schedule data/mock/master_rollout_schedule.xlsx \
  --sites data/mock/target_sites.csv \
  --output data/output/consolidated_sla_dashboard.xlsx
```
