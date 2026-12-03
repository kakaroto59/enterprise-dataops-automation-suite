# Enterprise DataOps, Automation & AI Engineering — Portfolio Hub

Python, Pandas, and NumPy pipelines built across 2G–5G telecom operations, paired with personal R&D projects in Rust (`PyO3`) and Model Context Protocol (MCP) tooling.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-In--Memory%20ETL-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-Vectorized%20Compute-013243?logo=numpy&logoColor=white)](https://numpy.org/)
[![CI](https://img.shields.io/github/actions/workflow/status/kakaroto59/enterprise-dataops-automation-suite/ci.yml?label=CI%20Pytest&logo=github)](./.github/workflows/ci.yml)
[![Compliance](https://img.shields.io/badge/Privacy-LGPD%20%2F%20NDA%20Sanitized-teal)](#privacy--sanitization-notice)

---

## Navigation

I'm João Vitor Ferreira Oliveira ([LinkedIn](https://www.linkedin.com/in/joaovitorengredes/)), based in Brasília, Brazil. I hold an ADS degree (UCB), study Network Engineering (UnB), and work across data engineering, process automation, and applied AI.

This repository separates work-driven telecom pipelines from outside-work systems study so each track stays clear:

1. **[Part I — Telecom DataOps Belt (`src/01_...` to `src/06_...`)](#part-i--telecom-dataops-belt):** Six standalone Python, Pandas, and NumPy scripts built one at a time for 2G–5G rollout operations. Together they cover the full station workflow from RF maps to SLA reporting.
2. **[Part II — Personal R&D Projects](#part-ii--personal-rd-projects):** Outside-work engineering repos built to learn Rust and AI agent infrastructure, led by **[computer-use-mcp-orchestrator](https://github.com/kakaroto59/computer-use-mcp-orchestrator)** (low-latency Rust Win32 capture and grayscale visual compression).
3. **[Part III — Roadmap](#part-iii--roadmap):** Track reserved for sanitized releases from my current regulatory data work (Single-Table data modeling, Dual-Stream audit logs, static AST checks) and new personal labs.

---

## Part I — Telecom DataOps Belt

### How the 6 Modules Grew

Nobody sat down on day one to architect all six chapters together. Each script was written to fix one immediate operational bottleneck while the rest of the team workflow still ran manually in Excel and VBA:

1. **Chapter 01 (Geospatial KML):** Planning teams needed sector coverage checks in Google Earth. Legacy VBA relied on fixed column offsets and split states like `"DF "` into duplicate folders, so I moved column matching and 2D sector geometry into Pandas and NumPy.
2. **Chapter 02 (Spectrum Inventory):** Tracking licensed 2G–5G bands used nested `VLOOKUP` chains and static `aux` tables that returned `#VALUE!` when array widths drifted. I replaced those lookups with column-wise flag evaluation and `$A:$WL`-aligned Excel formulas.
3. **Chapter 03 (Schedule Sync):** Filtering rollout schedules in Excel locked workstations in $O(N^2)$ `Row.Delete` loops. Moving that match to an $O(N)$ Python set lookup alongside row-sized `=COUNTIF` and `=XLOOKUP` formulas cut the freeze.
4. **Chapter 04 (Frequency Validation):** Checking requested solutions against installed bands still ran in nested VBA loops. I rewrote the rules as a vectorized **Explode-Merge-Reduce** pipeline handling whitespace headers and dual-carrier flags.
5. **Chapter 05 (Compliance Audit):** Raw compliance sheets exported two separate columns named `OBSERVATION`, overwriting engineering notes, while partial sector approvals broke station submissions. Positional header mapping and `groupby('SITE_ID').transform('all')` fixed both bugs.
6. **Chapter 06 (SLA Reporting):** Analysts imported daily rollout `.csv`/`.txt` exports via Excel `QueryTables` and waited for recalculation. The ETL reads those logs straight into RAM, extracts dates by regex, drops administrative close-out stages (`23`/`27`), and writes `BarChart` tabs via OpenPyXL.

Each module runs standalone via CLI or an `xlwings` Excel button. Once the sixth script landed, the inputs and outputs naturally lined up across the station lifecycle.

### Architecture Flow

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

### Module Catalog (Chapters 01–06)

| Chapter | Module | Bottleneck Fixed | Tech Stack | Link |
| :-: | :--- | :--- | :--- | :--- |
| **01** | **RF Geospatial & Vectorized KML Generator** | Fixed-column copies, `"DF "` folder splits, 2G/5G (`N1/N7/N40/N78`) parsing, and 21-point sector polygons via 2D NumPy broadcasting with $\cos(\text{lat})$ scaling. | Python, Pandas, NumPy | [Chapter 01](./src/01_rf_geospatial_kml_generator/README.md) |
| **02** | **Dynamic Spectrum Inventory Consolidator** | Replaces nested `VLOOKUP` + static `aux` tables with vectorized license consolidation (`TIER_1`..`TIER_4`) and aligned `=TEXTJOIN`/`=INDEX($A:$WL)` formulas without `#VALUE!`. | Python, Pandas, NumPy, OpenPyXL | [Chapter 02](./src/02_spectrum_inventory_consolidator/README.md) |
| **03** | **Schedule Hash-Join Synchronizer** | Replaces $O(N^2)$ `Row.Delete` loops and COM errors (`-2146827284`) with an $O(N)$ `Series.isin` hash join and row-sized `=COUNTIF` / `=XLOOKUP` formulas. | Python, Pandas, OpenPyXL, xlwings | [Chapter 03](./src/03_schedule_hash_join_synchronizer/README.md) |
| **04** | **Vectorized Frequency Matrix Validator** | Rewrites row-loop checks into an Explode-Merge-Reduce pass supporting Tier-3 aliases, `ALPHA`/`BETA` dual carriers, `EXT_BW` rules, and whitespace headers. | Python, Pandas, NumPy, OpenPyXL, xlwings | [Chapter 04](./src/04_vectorized_frequency_validator/README.md) |
| **05** | **Atomic Multi-Sector Compliance Auditor** | Keeps canonical `OBSERVATION` at index `5`, validates `New [18..22]` / `Reuse [7..16]` stage bounds, and promotes sites atomically via `groupby('SITE_ID').transform('all')`. | Python, Pandas, NumPy, OpenPyXL, xlwings | [Chapter 05](./src/05_atomic_compliance_auditor/README.md) |
| **06** | **In-Memory Rollout SLA ETL & Dashboard** | Replaces manual Excel `QueryTables` imports with regex filename dates, `np.where` site keys, exclusion of stages `23`/`27`, and OpenPyXL `BarChart` outputs. | Python, Pandas, OpenPyXL | [Chapter 06](./src/06_rollout_sla_etl_dashboard/README.md) |

See [Architecture & Design Trade-Offs](./docs/architecture_tradeoffs_telecom_dataops.md) for the exact data structures, edge cases, and Excel formula alignment rules behind each module.

---

## Part II — Personal R&D Projects

Outside work, I build low-level systems and AI tooling projects in Rust and Python.

### [`computer-use-mcp-orchestrator`](https://github.com/kakaroto59/computer-use-mcp-orchestrator)

- **Why I built it:** Pure-Python desktop automation agents hit four walls on Windows: Python GIL stalls during frame capture, DPI scaling coordinate drift (125%/150%), focus hijacking from background shells, and oversized RGB image payloads. I wrote this project independently to learn Rust (`PyO3`/`abi3`), Win32 GDI internals, and MCP (`2.x`).
- **Implementation:**
  - **`actuator_core` (Rust + `PyO3`):** Runs `BitBlt` + `GetDIBits` and JPEG encoding inside `py.allow_threads` under `HIGH_PRIORITY_CLASS`. Binds subprocess threads to `WinSta0\default` via `OpenInputDesktop` + `SetThreadDesktop`, locks physical input with RAII `InputBlockGuard`, and handles Z-order via `manage_window`.
  - **`mcp_daemon` (Python `asyncio`):** Exposes 8 stdio MCP tools using `[0.0, 1.0]` normalized coordinates mapped with NumPy and a `1024px` 8-bit grayscale `LANCZOS` JPEG compression pipeline.
- **Measured Benchmarks (`1920x1080` Per-Monitor DPI v2):**

| Metric | Baseline (`dev` RGB) | Optimized (`--release` + 1024px Grayscale) | Gain |
| :--- | :---: | :---: | :---: |
| **Native Rust Capture + Encode** | `940.73 ms` | **`140.36 ms`** | **-85.1% ($6.7\times$ faster)** |
| **End-to-End Capture + LLM Pipeline** | `940.73 ms` | **`253.46 ms`** | **-73.1% ($3.7\times$ faster)** |
| **Base64 Visual Payload** | `197.88 KB` | **`49.93 KB`** | **-74.8% tokens/traffic** |
| **MCP Tools JSON Schema** | `5,419 bytes` | **`3,400 bytes`** | **-37.3% fixed overhead** |

Docs: [Repository ↗](https://github.com/kakaroto59/computer-use-mcp-orchestrator) · [Architecture & Win32 RCA](https://github.com/kakaroto59/computer-use-mcp-orchestrator/blob/master/docs/architecture_and_rca.md) · [Performance Benchmarks](https://github.com/kakaroto59/computer-use-mcp-orchestrator/blob/master/docs/performance_benchmarks.md) · [DPI Resilience & Z-Order](https://github.com/kakaroto59/computer-use-mcp-orchestrator/blob/master/docs/dpi_resilience_and_z_order.md)

---

## Part III — Roadmap

Upcoming modules and personal repos will go here without changing Part I's six-chapter structure:

| Track | Scope | Status |
| :--- | :--- | :--- |
| **Regulatory Data Governance & Quality** | Single-Table data modeling, Dual-Stream log parsers, static AST checks, and automated quality gates | *Sanitizing* |
| **Personal R&D Labs** | FastAPI + Pydantic v2 services, SQL window-function benchmarks, RAG document pipelines, and Dockerized `dbt` + Airflow stacks | *In Progress* |

---

## Repository Structure (Part I)

```text
enterprise-dataops-automation-suite/
├── .github/workflows/ci.yml                   # Automated CI running mock generation + pytest
├── .env.example
├── .gitignore
├── README.md                                  # Portfolio Hub overview (Parts I, II & III)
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

## Quickstart (Part I — Synthetic Mock Suite)

```bash
pip install -r requirements.txt
cp .env.example .env
python data/mock/generate_mock_data.py
python -m pytest -v
```

---

## Privacy & Sanitization Notice

Column aliases, frequency tags, regional identifiers, and synthetic mock workbooks (`SITE-1001`, `REG_CENTRAL`, `ALPHA`/`BETA`, `TIER_1`–`TIER_4`) are anonymized to comply with **LGPD** and corporate **NDA** rules while keeping production logic and algorithmic complexity intact.
