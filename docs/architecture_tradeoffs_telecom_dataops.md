# Architecture & Design Trade-Offs: 6-Chapter Telecom DataOps Belt

Design notes and complexity trade-offs across the six standalone Python/Pandas/NumPy modules in `src/01_...` through `src/06_...`.

## System Overview

```mermaid
flowchart LR
    subgraph Inputs["Operational Data Sources"]
        RNP["RNP 2G–5G Plan"]
        STA["STA License Matrix"]
        SCHED["PN_SCHEDULE + SOLUTIONS"]
        AUDIT["Compliance Workbook"]
        LOGS["Daily New/Reuse Logs"]
    end

    subgraph Chapters["6 Vectorized Python Chapters"]
        C1["01. Geospatial KML"]
        C2["02. Spectrum Inventory"]
        C3["03. Hash-Join Synchronizer"]
        C4["04. Frequency Validator"]
        C5["05. Atomic Compliance Auditor"]
        C6["06. Rollout SLA ETL"]
    end

    subgraph Outputs["Automated Deliverables"]
        O1["5-Level KML Polygons"]
        O2["TIER_1..4 Spectrum Strings"]
        O3["Synced Sheets + Formulas"]
        O4["OK / NOK / OK SWAP"]
        O5["Promotion & Regression Queues"]
        O6["SLA Workbook + BarCharts"]
    end

    RNP --> C1 --> O1
    STA --> C2 --> O2
    SCHED --> C3 --> O3
    AUDIT --> C5 --> O5
    LOGS --> C6 --> O6
    O2 -.-> C4
    O3 -.-> C4
    C4 --> O4
    O3 -.-> C6
```

---

## Design Decisions & Constraints

### 1. Header Name Lookup Instead of Fixed Columns (Chapter 01)
Positional VBA copies (`Range("AP2:AP")`) break silently whenever planning teams insert or reorder columns in RNP sheets. Chapter 01 looks up `STATE`, `SITE_ID`, `CELL_NAME`, `LATITUDE`, `LONGITUDE`, `AZIMUTH`, and `FREQUENCY` by case-insensitive header aliases (`HEADER_ALIASES`) and runs `.str.strip()` before sorting. Without trimming, trailing spaces like `"DF "` split one state into duplicate KML folders.

### 2. 2D NumPy Trigonometric Broadcasting (Chapter 01)
Computing sector arcs row by row in VBA froze Excel on large regional sheets. Here, all `(N, 21)` arc vertices run in one 2D NumPy broadcast pass with frequency-tiered beamwidths (`40°` / `60°` / `70°`). Applying $\cos(\text{radians}(\text{lat}))$ scales longitude offsets properly away from the equator.

### 3. Column-Wise Matrix Consolidation vs. `aux` Lookup Tables (Chapter 02)
- **Implementation:** Evaluate license flags (`isin({'SIM','YES','TRUE','1'})`) directly across frequency columns and generate `$A:$WL`-anchored `TEXTJOIN`/`INDEX+MATCH` formulas when an Excel bridge is needed.
- **Reason:** Mixing full-width `$1:$1` header lookups with `$B:$WL` value matrices triggers `#VALUE!` width mismatches in Excel, and static `aux` tables break every time a new band combination shows up.

### 4. $O(N)$ In-Memory Hash-Set Filtering vs. `Row.Delete` (Chapter 03)
Deleting unmatched rows inside Excel forces layout shifts and full recalculation on every step ($O(N^2)$ worst case). Building a Python `set` of valid `INTERVENTION_ID` keys (`Series.isin(valid_keys)`) filters thousands of rows in milliseconds. Because coordinators still update tracking columns manually afterward, the writer emits live `=COUNTIF` and `=XLOOKUP` formulas in columns `A..E` sized to the filtered row count.

### 5. Explode-Merge-Reduce Validation (Chapter 04)
- **How it runs:** Priority overrides (`#N/A`, `NONE`, `0`) resolve first via `np.select`. Requested `SOLUTION` strings split and flatten via `.str.split().explode()`, map Tier-3 aliases (`LOWA -> LOW`, `HIGHA/HIGHB -> HIGH`, `MIDC -> MID`), merge against installed spectrum (`pd.merge(..., validate="many_to_one")`), and collapse per row via `.groupby(level=0).all()`.
- **Trade-off:** Flattening tokens into memory temporarily multiplies row counts during validation, but avoids slow `df.iterrows()` / COM round-trips and catches whitespace-padded headers (`" Tech Activity "`) before lookup.

### 6. Positional Header Index & Site-Level Atomic Rollup (Chapter 05)
Operational exports contain two different columns both named `OBSERVATION`: engineering notes live at Column `F` (`index 5`), while trailing metadata appears further right. Reading by position preserves index `5` as `OBSERVATION` and renames trailing duplicates so nothing gets overwritten. Multi-sector certification then aggregates via `groupby("SITE_ID")["ROW_COMPLIANT"].transform("all")`—if any sector misses `New [18..22]` or `Reuse [7..16]`, the entire station gets blocked or flagged under `AUDIT_REGRESSION_ALERT`.

### 7. RAM-Only ETL vs. External Database + `QueryTables` (Chapter 06)
- **Implementation:** Daily semicolon-delimited `.txt`/`.csv` logs concatenate in RAM, parse snapshot dates by regex, drop administrative close-out stages (`23`/`27`), and export `BarChart` sheets via OpenPyXL.
- **Constraint:** Optional `xlwings` hooks stay behind lazy imports so `pytest` runs deterministically in headless Linux/Windows CI without an Excel COM process.
- **When to Revisit:** If accumulated logs ever pass single-node RAM (~2–4 GB) or need concurrent multi-user writes, swap the ingestion layer to DuckDB or PostgreSQL while keeping the Pandas aggregation logic.
