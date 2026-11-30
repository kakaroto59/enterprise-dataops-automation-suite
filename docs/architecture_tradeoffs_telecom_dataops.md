# Architecture & System Design Trade-Offs: 6-Chapter Telecom DataOps Belt

This document analyzes the core architectural decisions, complexity improvements, and engineering trade-offs across the **six standalone Python/Pandas/NumPy modules** that evolved organically into an end-to-end Telecom DataOps & RF Rollout automation belt.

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

## Core Design Trade-Offs

### 1. Dynamic Header Resolution vs. Hardcoded Spreadsheet Columns (Chapter 01)
- **Choice:** Resolve RNP columns (`STATE`, `SITE_ID`, `CELL_NAME`, `LATITUDE`, `LONGITUDE`, `AZIMUTH`, `FREQUENCY`) by case-insensitive header lookup and strip trailing whitespace prior to sorting.
- **Why:** Positional VBA copies (`Range("AP2:AP")`) break silently whenever upstream planners add or reorder a column, and trailing whitespace (e.g., `"DF "` vs. `"DF"`) splits state folders during KML control-break export.

### 2. 2D NumPy Trigonometric Broadcasting vs. Per-Row Math Loops (Chapter 01)
- **Choice:** Compute all `(N, 21)` sector arc vertices simultaneously in NumPy arrays with $\cos(\text{radians}(\text{lat}))$ meridian convergence scaling and frequency-tiered beamwidths (`40°` / `60°` / `70°`).
- **Why:** Eliminates interpreted row-by-row trigonometry loops inside Excel/VBA while keeping beam shapes geometrically accurate away from the equator.

### 3. Column-Wise Matrix Consolidation vs. Spaghetti Lookups & `aux` Tables (Chapter 02)
- **Choice:** Replace nested `VLOOKUP` + static combination tables (`aux`) with column-wise vectorized flag evaluation (`isin({'SIM','YES','TRUE','1'})`) and provide `$A:$WL`-aligned `TEXTJOIN`/`INDEX+MATCH` synthesis.
- **Why:** Eliminates `#VALUE!` dimension mismatches caused by mixing full-width `$1:$1` header rows with `$B:$WL` ranges, and prevents manual `aux` tables from breaking when new frequency combinations appear.

### 4. $O(N)$ In-Memory Hash-Set Filtering vs. Sequential `Row.Delete` (Chapter 03)
- **Choice:** Build an $O(1)$ lookup set of valid intervention IDs (`Series.isin(valid_keys)`) in RAM and emit synchronized slices alongside row-dimensioned live Excel formulas (`=COUNTIF`, `=XLOOKUP`).
- **Why:** Deleting non-matching rows inside Excel shifts memory offsets and forces full recalculation ($O(N^2)$ worst-case), whereas bulk hash filtering executes in milliseconds while preserving reactive control columns (`A..E`) for human operators editing downstream sheets.

### 5. Explode-Merge-Reduce Vectorization vs. Nested Row Iteration (Chapter 04)
- **Choice:** Replace legacy VBA loops and `df.iterrows()` with `np.select` priority masks, `.str.split().explode()` token flattening, `pd.merge(..., validate="many_to_one")`, and `.groupby(level=0).all()` reduction.
- **Why:** Reduces complexity from $O(N \times \text{COM\_latency})$ to C-level vectorized passes ($O(N)$) while handling whitespace-padded headers, Tier-3 aliases, dual-carrier constraints (`ALPHA`/`BETA`), and mandatory `EXT_BW` extension rules cleanly.

### 6. Positional Header Disambiguation & Atomic Rollups (Chapter 05)
- **Choice:** Disambiguate duplicate header names (`OBSERVATION`) by canonical index (`index 5`) and aggregate multi-sector compliance using `groupby("SITE_ID")["ROW_COMPLIANT"].transform("all")`.
- **Why:** Guarantees canonical engineering notes are never overwritten by trailing metadata exports, and enforces transactional station-level certification so a single non-compliant sector atomically blocks promotion or triggers a `AUDIT_REGRESSION_ALERT`.

### 7. In-Memory RAM ETL vs. External Database + Desktop `QueryTables` (Chapter 06)
- **Choice:** Ingest daily semicolon-delimited `.txt`/`.csv` rollout logs directly in RAM with filename regex snapshot parsing, exclude terminal administrative stages (`23`/`27`) from cycle averages, and export native OpenPyXL charts—leaving optional `xlwings` hooks decoupled via lazy imports.
- **Why:** Guarantees zero external database setup friction and 100% deterministic `pytest` execution in headless Linux/Windows CI environments without requiring an active Excel COM instance.
- **When to Revisit:** If daily log volumes exceed single-node RAM (> 2–4 GB) or require multi-user concurrent writes, swap the ingestion/storage edge to DuckDB or PostgreSQL while preserving the vectorized transform contracts.
