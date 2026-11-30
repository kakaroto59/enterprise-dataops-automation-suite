# Enterprise DataOps, Automation & AI Engineering — Portfolio Hub

> **Central Engineering Showcase by João Vitor Ferreira Oliveira** — uniting production-inspired **Python, Pandas & NumPy DataOps pipelines** built across real enterprise operations with **self-directed personal R&D projects** in **Rust (`PyO3`)**, systems programming, and **AI Agent / Model Context Protocol (MCP)** infrastructure.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-In--Memory%20ETL-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-Vectorized%20Compute-013243?logo=numpy&logoColor=white)](https://numpy.org/)
[![CI](https://img.shields.io/github/actions/workflow/status/kakaroto59/enterprise-dataops-automation-suite/ci.yml?label=CI%20Pytest&logo=github)](./.github/workflows/ci.yml)
[![Compliance](https://img.shields.io/badge/Privacy-LGPD%20%2F%20NDA%20Sanitized-teal)](#privacy--sanitization-notice)

---

## About the Author & How to Navigate This Portfolio

Hi, I'm **João Vitor Ferreira Oliveira** — a **Data & Automation Engineer** based in Brasília, Brazil ([LinkedIn](https://www.linkedin.com/in/joaovitorengredes/)).

My background combines **Systems Analysis and Development** (UCB), **Network Engineering** (UnB), enterprise **Data Center & Network Infrastructure**, **Telecom Data Operations (2G–5G)**, and **AI Agents / Quality Engineering**. If you arrived here from my resume or job application, this repository serves as my **central engineering showcase**, organized into distinct sections so you can clearly distinguish between what I built to solve real workplace bottlenecks and what I build on my own to keep learning:

1. **[Part I — Workplace Case Study: The 6-Chapter Telecom DataOps Belt (In This Repo)](#part-i--workplace-case-study-the-6-chapter-telecom-dataops-belt)**
   *How six standalone Python, Pandas & NumPy automations—built one by one out of daily operational necessity—evolved organically into an end-to-end 2G–5G rollout and compliance belt (`src/01_...` through `src/06_...`).*
2. **[Part II — Personal R&D & Continuous Learning Projects](#part-ii--personal-rd--continuous-learning-projects)**
   *Self-directed engineering projects built independently outside of work to push my skills into low-level systems and AI infrastructure—featuring my **[Hybrid Rust + Python MCP Computer Use Orchestrator](https://github.com/kakaroto59/computer-use-mcp-orchestrator)** (`-85.1%` capture latency, `-74.8%` visual tokens).*
3. **[Part III — Upcoming Workplace & R&D Additions (Roadmap)](#part-iii--upcoming-workplace--rd-additions)**
   *Dedicated space reserved for upcoming sanitized releases from my current regulatory governance & quality engineering cycle (Single-Table data modeling, Dual-Stream audit logs, static AST linters, and agentic quality gates) as well as new personal R&D labs.*

---

## Part I — Workplace Case Study: The 6-Chapter Telecom DataOps Belt

### Organic Storytelling: How 6 Standalone Fixes Became One End-to-End Belt

These six modules (`src/01_...` through `src/06_...`) were **not** designed top-down on a whiteboard on day one. Each module was built one at a time out of concrete operational necessity while adjacent stages of the business workflow were still manual:

1. **First came physical visibility (`Chapter 01`):** Network planners needed fast geospatial sector checks in Google Earth without fragile VBA column offsets splitting states like `"DF "` into duplicate folders.
2. **Next came inventory sanity (`Chapter 02`):** Tracking active licensed bands across 2G–5G stations relied on deeply nested `VLOOKUP` + static `aux` tables that failed with `#VALUE!` whenever matrix dimensions drifted.
3. **Then schedule synchronization (`Chapter 03`):** Filtering national rollout schedules and joining technical scopes in Excel froze workstations in $O(N^2)$ row-deletion loops—solved by an $O(N)$ in-memory hash join paired with live `=XLOOKUP`/`=COUNTIF` injection.
4. **Followed by technical validation (`Chapter 04`):** Cross-checking requested solutions against installed bands was refactored from stalling VBA loops into a 100% vectorized **Explode-Merge-Reduce** matrix engine.
5. **Then regulatory certification (`Chapter 05`):** Duplicate `OBSERVATION` headers and partial multi-sector approvals caused compliance audit rejections—solved via positional header disambiguation and atomic `groupby('SITE_ID').transform('all')` rollups.
6. **And finally field observability (`Chapter 06`):** Daily rollout `.txt`/`.csv` logs were ingested directly into RAM with regex date parsing, terminal-stage SLA filtering, and native OpenPyXL bar charts.

**Every chapter runs 100% standalone** via its own CLI or Excel trigger. Only once all six pieces were in place did the unified operational belt emerge—connecting field planning, physical inventory, schedule sync, frequency validation, regulatory compliance, and SLA reporting across the entire station lifecycle.

### End-to-End Operational Belt Architecture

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

### Part I Catalog (Chapters 01–06)

| Chapter | Module | Standalone Pain Solved & Engineering Highlights | Tech Stack | Deep Dive |
| :-: | :--- | :--- | :--- | :--- |
| **01** | **RF Geospatial & Vectorized KML Generator** | Eliminates hardcoded column copies and trailing-space folder bugs (`"DF "`); maps 2G prefixes & 5G 3GPP bands (`N1/N7/N40/N78`); computes 21-point trigonometric antenna sector cones via 2D NumPy broadcasting with $\cos(\text{lat})$ correction into 5-level nested KML 2.2. | Python, Pandas, NumPy | [Chapter 01 README](./src/01_rf_geospatial_kml_generator/README.md) |
| **02** | **Dynamic Spectrum Inventory Consolidator** | Replaces spaghetti `VLOOKUP` + static `aux` tables (and prevents `#VALUE!` `INDEX` width mismatches) with vectorized license consolidation (`TIER_1`..`TIER_4`) and aligned `=TEXTJOIN`/`=INDEX` formula generation. | Python, Pandas, NumPy, OpenPyXL | [Chapter 02 README](./src/02_spectrum_inventory_consolidator/README.md) |
| **03** | **Schedule Hash-Join Synchronizer** | Eliminates $O(N^2)$ Excel `Row.Delete` freezes and cross-process COM crashes using an $O(N)$ in-memory hash-set join (`Series.isin`) paired with row-dimensioned `=COUNTIF` and `=XLOOKUP` injection. | Python, Pandas, OpenPyXL, xlwings | [Chapter 03 README](./src/03_schedule_hash_join_synchronizer/README.md) |
| **04** | **Vectorized Frequency Matrix Validator** | Refactors stalling VBA/row loops into a 100% vectorized **Explode-Merge-Reduce** engine evaluating multi-tier aliases, dual-carrier (`ALPHA`/`BETA`) constraints, and `EXT_BW` rules with whitespace-safe headers. | Python, Pandas, NumPy, OpenPyXL, xlwings | [Chapter 04 README](./src/04_vectorized_frequency_validator/README.md) |
| **05** | **Atomic Multi-Sector Compliance Auditor** | Disambiguates duplicate `OBSERVATION` headers by positional index, enforces flow-specific rollout bounds (`New [18..22]`, `Reuse [7..16]`), and prevents partial-sector promotions via `groupby('SITE_ID').transform('all')`. | Python, Pandas, NumPy, OpenPyXL, xlwings | [Chapter 05 README](./src/05_atomic_compliance_auditor/README.md) |
| **06** | **In-Memory Rollout SLA ETL & Dashboard** | Replaces manual `QueryTables` imports with regex filename date parsing, `np.where` site key resolution (`New` vs. `Reuse`), terminal-stage cycle exclusions (`23`/`27`), and automated OpenPyXL `BarChart` workbooks. | Python, Pandas, OpenPyXL | [Chapter 06 README](./src/06_rollout_sla_etl_dashboard/README.md) |

- **Deep Dive:** **[Architecture & System Design Trade-Offs (Part I)](./docs/architecture_tradeoffs_telecom_dataops.md)** — Engineering trade-offs covering *2D NumPy Trigonometric Broadcasting*, *Matrix Consolidation vs. Lookup Tables*, *$O(N)$ Hash-Set Filtering*, *Explode-Merge-Reduce*, and *Headless CI Decoupling*.

---

## Part II — Personal R&D & Continuous Learning Projects

Beyond solving workplace operational bottlenecks, I dedicate personal time to **self-directed R&D**—studying systems programming, protocol design, and AI infrastructure from first principles.

### Personal Project 01: [`computer-use-mcp-orchestrator`](https://github.com/kakaroto59/computer-use-mcp-orchestrator) *(Self-Directed R&D)*

- **Motivation & Learning Goal:** Built completely outside work on my own time to master low-level **Rust (`PyO3`/`abi3`)**, Windows GDI kernel APIs, and the **Model Context Protocol (`MCP 2.x`)** while solving real bottlenecks in vision-based AI GUI agents (GIL lockups during capture, 125% DPI coordinate drift, background focus hijacking, and bloated 24-bit RGB payloads).
- **Architecture & Engineering Highlights:**
  - **GIL-Free Native Core (`actuator_core` in Rust + `PyO3`):** Runs Win32 GDI screen capture (`BitBlt` + `GetDIBits`) and JPEG encoding inside `py.allow_threads`, elevates OS priority (`HIGH_PRIORITY_CLASS`), attaches non-interactive subprocess threads cleanly to the active input desktop (`WinSta0\default` via `OpenInputDesktop` + `SetThreadDesktop`), protects physical input via RAII `InputBlockGuard`, and manages window Z-Order (`manage_window`).
  - **LLM-Optimized MCP Daemon (`mcp_daemon` in Python `asyncio`):** Exposes **8 stdio MCP tools** using normalized coordinates `[0.0, 1.0]` mapped vectorially via NumPy and a `1024px` 8-bit grayscale `LANCZOS` JPEG compression pipeline.
- **Measured Benchmarks (`1920x1080` Per-Monitor DPI v2):**

| Metric | Baseline (`dev` RGB) | Optimized (`--release` + 1024px Grayscale) | Gain |
| :--- | :---: | :---: | :---: |
| **Native Rust Capture + Encode** | `940.73 ms` | **`140.36 ms`** | **-85.1% ($6.7\times$ faster)** |
| **End-to-End Capture + LLM Pipeline** | `940.73 ms` | **`253.46 ms`** | **-73.1% ($3.7\times$ faster)** |
| **Base64 Visual Payload** | `197.88 KB` | **`49.93 KB`** | **-74.8% tokens/traffic** |
| **MCP Tools JSON Schema** | `5,419 bytes` | **`3,400 bytes`** | **-37.3% fixed overhead** |

- **Deep-Dive Documentation:** [Repository ↗](https://github.com/kakaroto59/computer-use-mcp-orchestrator) · [Architecture & Win32 RCA](https://github.com/kakaroto59/computer-use-mcp-orchestrator/blob/master/docs/architecture_and_rca.md) · [Performance Benchmarks](https://github.com/kakaroto59/computer-use-mcp-orchestrator/blob/master/docs/performance_benchmarks.md) · [DPI Resilience & Z-Order](https://github.com/kakaroto59/computer-use-mcp-orchestrator/blob/master/docs/dpi_resilience_and_z_order.md)

---

## Part III — Upcoming Workplace & R&D Additions

This portfolio hub is actively maintained as a living showcase. Upcoming sanitized modules and standalone repositories will be indexed here under separate tracks without altering Part I's 6-chapter case study:

| Track | Focus Area | Status |
| :--- | :--- | :--- |
| **Regulatory Data Governance & Quality Engineering** | Denormalized Single-Table data modeling, Dual-Stream log parsers, static AST schema linters, and automated Shift-Left quality gates | *In Sanitization / Upcoming* |
| **Personal R&D Labs** | FastAPI + Pydantic v2 pipelines, SQL/Window-Function benchmarks, RAG / IDP prototypes, and containerized `dbt` + Airflow data stacks | *In Progress* |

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
