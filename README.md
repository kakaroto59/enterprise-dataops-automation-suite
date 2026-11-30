# Enterprise DataOps & Vectorized Automation Suite

> **Production-grade Python, Pandas, and NumPy engineering pipelines** built to replace fragile spreadsheets, freezing legacy VBA macros, and $O(N^2)$ UI bottlenecks with vectorized $O(N)$ compute, atomic multi-sector audits, trigonometric KML geospatial generation, and automated Excel/KML delivery.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-In--Memory%20ETL-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-Vectorized%20Compute-013243?logo=numpy&logoColor=white)](https://numpy.org/)
[![CI](https://img.shields.io/github/actions/workflow/status/kakaroto59/enterprise-dataops-automation-suite/ci.yml?label=CI%20Pytest&logo=github)](./.github/workflows/ci.yml)
[![Compliance](https://img.shields.io/badge/Privacy-LGPD%20%2F%20NDA%20Sanitized-teal)](#privacy--sanitization-notice)

---

## About the Author

Hi, I'm **João Vitor Ferreira Oliveira** — a **Data & Automation Engineer** based in Brasília, Brazil ([LinkedIn](https://www.linkedin.com/in/joaovitorengredes/)).

With a background spanning **Systems Analysis and Development** (UCB), **Network Engineering** (UnB), enterprise **Data Center & Network Infrastructure**, **Telecom Data Operations (2G–5G)**, and **AI Agents / Model Context Protocol (MCP)** infrastructure, my focus is eliminating operational friction through clean data modeling, algorithmic vectorization, and deterministic quality gates.

If you arrived here from my resume or job portal profile, this repository tells the real engineering story behind my DataOps & Python automation work—while my companion repository, [`computer-use-mcp-orchestrator`](https://github.com/kakaroto59/computer-use-mcp-orchestrator), showcases my low-level **Rust (`PyO3`) + Python (`asyncio`)** infrastructure for autonomous AI agents.

---

## The Organic Storytelling: How 6 Standalone Fixes Became an End-to-End Belt

These six modules were **not** designed top-down on a whiteboard from day one. Each module was born independently out of a concrete operational bottleneck—built one at a time while adjacent stages of the business workflow were still manual:

1. **First came physical visibility (`Chapter 01`):** Network planners needed fast geospatial sector checks in Google Earth without fragile VBA column offsets splitting states like `"DF "` into duplicate folders.
2. **Next came inventory sanity (`Chapter 02`):** Tracking active licensed bands across 2G–5G stations relied on deeply nested `VLOOKUP` + static `aux` tables that failed with `#VALUE!` whenever matrix dimensions drifted.
3. **Then schedule synchronization (`Chapter 03`):** Filtering national rollout schedules and joining technical scopes in Excel froze workstations in $O(N^2)$ row-deletion loops—solved by an $O(N)$ in-memory hash join paired with live `=XLOOKUP`/`=COUNTIF` injection.
4. **Followed by technical validation (`Chapter 04`):** Cross-checking requested solutions against installed bands was refactored from stalling VBA loops into a 100% vectorized **Explode-Merge-Reduce** matrix engine.
5. **Then regulatory certification (`Chapter 05`):** Duplicate `OBSERVATION` headers and partial multi-sector approvals caused compliance audit rejections—solved via positional header disambiguation and atomic `groupby('SITE_ID').transform('all')` rollups.
6. **And finally field observability (`Chapter 06`):** Daily rollout `.txt`/`.csv` logs were ingested directly into RAM with regex date parsing, terminal-stage SLA filtering, and native OpenPyXL bar charts.

**Every chapter works 100% standalone** on its own inputs and CLI/Excel triggers. Only after completing all six pieces did the bigger picture emerge: **together, they form a continuous, organic 6-stage Telecom DataOps & RF Rollout Belt** connecting field planning, physical inventory, schedule control, technical validation, regulatory certification, and SLA delivery.

---

## End-to-End Operational Belt Architecture

```mermaid
flowchart LR
    subgraph Inputs["Raw Enterprise Inputs (2G–5G Operations)"]
        RNP["RNP Multi-Sheet Plan<br/>(Coordinates, Azimuths, NR Bands)"]
        STA["Master Site Inventory (STA)<br/>(Boolean License Flags)"]
        SCHED["National Schedule & Scopes<br/>(PN + SOLUTIONS)"]
        COMP["Compliance Export<br/>(Multi-Sector + Duplicate Headers)"]
        LOGS["Daily Field Rollout Logs<br/>(ddmmyyyy New & Reuse .csv/.txt)"]
    end

    subgraph Belt["6 Standalone Python / Pandas / NumPy Chapters"]
        C1["01. Geospatial KML Generator<br/>Dynamic Headers + 2D NumPy Trig"]
        C2["02. Spectrum Inventory Consolidator<br/>Column-Wise Matrix Join + Aligned INDEX"]
        C3["03. Schedule Hash-Join Synchronizer<br/>O(N) Set Join + Dynamic Formulas"]
        C4["04. Frequency Matrix Validator<br/>Explode-Merge-Reduce (Zero Loops)"]
        C5["05. Atomic Compliance Auditor<br/>Positional Headers + GroupBy All"]
        C6["06. Rollout SLA ETL & Dashboard<br/>Regex Dates + Active Cycle Charts"]
    end

    subgraph Outputs["Deliverables"]
        O1["5-Level Nested .kml"]
        O2["TIER_1..4 Spectrum Strings"]
        O3["Synced PN/SOL + XLOOKUP/COUNTIF"]
        O4["In-Place OK / NOK / SWAP Column"]
        O5["Promote & Regression Queues"]
        O6["SLA Workbook + BarCharts"]
    end

    RNP --> C1 --> O1
    STA --> C2 --> O2
    SCHED --> C3 --> O3
    O2 -.-> C4
    O3 -.-> C4
    C4 --> O4
    COMP --> C5 --> O5
    LOGS --> C6 --> O6
    O3 -.-> C6
```

---

## Project Portfolio Catalog (6 Chapters + Companion AI Repo)

| Chapter | Module | Standalone Pain Solved & Engineering Highlights | Tech Stack | Deep Dive |
| :-: | :--- | :--- | :--- | :--- |
| **01** | **RF Geospatial & Vectorized KML Generator** | Eliminates hardcoded column copies and trailing-space folder bugs (`"DF "`); maps 2G prefixes & 5G 3GPP bands (`N1/N7/N40/N78`); computes 21-point trigonometric antenna sector cones via 2D NumPy broadcasting with $\cos(\text{lat})$ correction into 5-level nested KML 2.2. | Python, Pandas, NumPy | [Chapter 01 README](./src/01_rf_geospatial_kml_generator/README.md) |
| **02** | **Dynamic Spectrum Inventory Consolidator** | Replaces spaghetti `VLOOKUP` + static `aux` tables (and prevents `#VALUE!` `INDEX` width mismatches) with vectorized license consolidation (`TIER_1`..`TIER_4`) and aligned `=TEXTJOIN`/`=INDEX` formula generation. | Python, Pandas, NumPy, OpenPyXL | [Chapter 02 README](./src/02_spectrum_inventory_consolidator/README.md) |
| **03** | **Schedule Hash-Join Synchronizer** | Eliminates $O(N^2)$ Excel `Row.Delete` freezes and cross-process COM crashes using an $O(N)$ in-memory hash-set join (`Series.isin`) paired with row-dimensioned `=COUNTIF` and `=XLOOKUP` injection. | Python, Pandas, OpenPyXL, xlwings | [Chapter 03 README](./src/03_schedule_hash_join_synchronizer/README.md) |
| **04** | **Vectorized Frequency Matrix Validator** | Refactors stalling VBA/row loops into a 100% vectorized **Explode-Merge-Reduce** engine evaluating multi-tier aliases, dual-carrier (`ALPHA`/`BETA`) constraints, and `EXT_BW` rules with whitespace-safe headers. | Python, Pandas, NumPy, OpenPyXL, xlwings | [Chapter 04 README](./src/04_vectorized_frequency_validator/README.md) |
| **05** | **Atomic Multi-Sector Compliance Auditor** | Disambiguates duplicate `OBSERVATION` headers by positional index, enforces flow-specific rollout bounds (`New [18..22]`, `Reuse [7..16]`), and prevents partial-sector promotions via `groupby('SITE_ID').transform('all')`. | Python, Pandas, NumPy, OpenPyXL, xlwings | [Chapter 05 README](./src/05_atomic_compliance_auditor/README.md) |
| **06** | **In-Memory Rollout SLA ETL & Dashboard** | Replaces manual `QueryTables` imports with regex filename date parsing, `np.where` site key resolution (`New` vs. `Reuse`), terminal-stage cycle exclusions (`23`/`27`), and automated OpenPyXL `BarChart` workbooks. | Python, Pandas, NumPy, OpenPyXL | [Chapter 06 README](./src/06_rollout_sla_etl_dashboard/README.md) |
| **07** | **[Native MCP GUI Actuator Daemon](https://github.com/kakaroto59/computer-use-mcp-orchestrator)** | Companion AI infrastructure repo: hybrid **Rust (`PyO3`/`abi3`) + Python (`asyncio`)** Model Context Protocol server (`stdio`) with GIL-free Win32 GDI capture (`-85.1%` latency), Per-Monitor DPI v2 $1:1$ precision, RAII `InputBlockGuard`, vectorized `[0.0, 1.0]` coordinate mapping, and `1024px` grayscale compression (`-74.8%` visual tokens). | Rust, PyO3, Win32 GDI, Python, MCP 2.x, NumPy | [External Repo ↗](https://github.com/kakaroto59/computer-use-mcp-orchestrator) |

### Architecture & System Design Trade-Offs
- **[Architecture & System Design Trade-Offs](./docs/architecture_tradeoffs_telecom_dataops.md)** — Engineering analysis of *2D NumPy Trigonometric Broadcasting vs. VBA XML Loops*, *Column-Wise Matrix Consolidation vs. Auxiliary Lookup Tables*, *Hash-Set Joins vs. Row Deletion*, *Explode-Merge-Reduce Vectorization vs. `iterrows()`*, and *Headless Decoupling vs. COM Lock-In*.

---

### Companion AI Infrastructure Showcase — [`computer-use-mcp-orchestrator`](https://github.com/kakaroto59/computer-use-mcp-orchestrator)

- **Problem Statement:** Pure-Python desktop automation agents suffer from GIL contention during screen capture, DPI coordinate drift under 125%/150% display scaling, background focus hijacking, and bloated 24-bit RGB payloads that inflate LLM token budgets.
- **Architecture & Engineering Highlights:**
  - **GIL-Free Native Core (`actuator_core` in Rust + `PyO3`):** Runs Win32 GDI capture (`BitBlt` + `GetDIBits`) and JPEG compression inside `py.allow_threads`, elevates OS priority (`HIGH_PRIORITY_CLASS`), attaches non-interactive subprocess threads cleanly to the active input desktop (`WinSta0\default` via `OpenInputDesktop` + `SetThreadDesktop`), protects physical input via RAII `InputBlockGuard`, and manages window Z-Order (`manage_window`).
  - **LLM-Optimized MCP Daemon (`mcp_daemon` in Python `asyncio`):** Exposes **8 stdio MCP tools** using normalized coordinates `[0.0, 1.0]` mapped vectorially via NumPy and a `1024px` 8-bit grayscale `LANCZOS` JPEG compression pipeline.
- **Measured Benchmarks (`1920x1080` Per-Monitor DPI v2):**

| Metric | Baseline (`dev` RGB) | Optimized (`--release` + 1024px Grayscale) | Gain |
| :--- | :---: | :---: | :---: |
| **Native Rust Capture + Encode** | `940.73 ms` | **`140.36 ms`** | **-85.1% ($6.7\times$ faster)** |
| **End-to-End Capture + LLM Pipeline** | `940.73 ms` | **`253.46 ms`** | **-73.1% ($3.7\times$ faster)** |
| **Base64 Visual Payload** | `197.88 KB` | **`49.93 KB`** | **-74.8% tokens/traffic** |
| **MCP Tools JSON Schema** | `5,419 bytes` | **`3,400 bytes`** | **-37.3% fixed overhead** |

---

## Repository Structure

```text
enterprise-dataops-automation-suite/
├── .github/workflows/ci.yml                   # Automated CI running mock generation + pytest
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
├── data/
│   └── mock/
│       └── generate_mock_data.py              # Synthetic LGPD/NDA-safe inputs & smoke runner (Ch. 01–06)
├── docs/
│   └── architecture_tradeoffs_telecom_dataops.md
├── src/
│   ├── 01_rf_geospatial_kml_generator/        # Chapter 01: RNP ETL & NumPy KML polygons
│   ├── 02_spectrum_inventory_consolidator/    # Chapter 02: License flags consolidation & aligned formulas
│   ├── 03_schedule_hash_join_synchronizer/    # Chapter 03: O(N) hash-join & XLOOKUP/COUNTIF injection
│   ├── 04_vectorized_frequency_validator/     # Chapter 04: Explode-Merge-Reduce 2G–5G validator
│   ├── 05_atomic_compliance_auditor/          # Chapter 05: Duplicate header disambiguation & atomic rollup
│   └── 06_rollout_sla_etl_dashboard/          # Chapter 06: Daily log ETL & OpenPyXL SLA charts
└── tests/
    ├── test_01_rf_geospatial_kml.py
    ├── test_02_spectrum_inventory.py
    ├── test_03_schedule_synchronizer.py
    ├── test_04_frequency_validator.py
    ├── test_05_compliance_auditor.py
    └── test_06_rollout_sla_etl.py             # Includes LGPD/NDA & anti-row-loop guardrails
```

---

## Quickstart (Synthetic Mock Suite)

Run all six standalone chapters end-to-end with zero proprietary data:

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure optional environment overrides
cp .env.example .env

# 3. Generate synthetic datasets & execute Chapters 01–06 into data/output/
python data/mock/generate_mock_data.py

# 4. Run the automated verification suite (all 6 chapters + sanitization + zero-loop checks)
python -m pytest -v
```

---

## Privacy & Sanitization Notice
All modules, column aliases, frequency tags, regional identifiers, and synthetic mock datasets in this repository have been strictly sanitized (`SITE-1001`, `REG_CENTRAL`, `ALPHA`/`BETA`, `TIER_1`–`TIER_4`) to ensure full compliance with **LGPD** and corporate **NDA** obligations while preserving exact production algorithms and complexity guarantees.
