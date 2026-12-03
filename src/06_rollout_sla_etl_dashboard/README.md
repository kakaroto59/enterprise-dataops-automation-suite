# Chapter 06 — In-Memory Rollout SLA ETL & Dashboard

Reads daily `New` and `Reuse` deployment logs (`.csv`/`.txt`), joins them with Chapter 03's rollout schedule in RAM, and writes an SLA workbook with native OpenPyXL charts without Excel recalculations.

## Legacy `.xlsm` Bottleneck

Field tracking exported daily semicolon-delimited `.txt` and `.csv` logs for both `New` and `Reuse` workflows. Analysts had to load each file manually into a heavy `.xlsm` workbook through `QueryTables`, type snapshot dates by hand, run lookups against regional schedules, and wait minutes for Excel to recalculate accumulated days.

## RAM ETL & SLA Workbook

The pipeline pulls UTF-8 files straight into Pandas (`pd.concat` + `drop_duplicates`), parses snapshot dates from filenames via `(\d{8})-[^\/]+$`, and resolves site keys across both log schemas with `np.where(Reuse -> ACTIVITY, STATION)`.

After merging daily logs against the regional schedule on `SITE_ID`, SLA stage averages exclude terminal administrative close-out stages (`23` in New; `27` in Reuse) so cycle metrics reflect field engineering execution time. The final output exports `New_Flow_Details`, `Reuse_Flow_Details`, and `SLA_Dashboard` with OpenPyXL `BarChart` charts.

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

## Quickstart

```bash
python data/mock/generate_mock_data.py
python -m src.06_rollout_sla_etl_dashboard.pipeline \
  --log New=data/mock/23112026-new_flow.csv \
  --log Reuse=data/mock/23112026-reuse_flow.csv \
  --schedule data/mock/master_rollout_schedule.xlsx \
  --sites data/mock/target_sites.csv \
  --output data/output/consolidated_sla_dashboard.xlsx
```
