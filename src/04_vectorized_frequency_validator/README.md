# Chapter 04 — Vectorized Frequency Matrix Validator

> **Role in the Operational Belt:** **Stage 4 (Technical Validation Engine)** — Consumes the active spectrum inventory (Chapter 02 pattern) and planned interventions (Chapter 03 pattern), though it runs completely standalone on any engineering tracker sheet via CLI or one-click `xlwings` Excel button.

---

## The Real-World Pain & Development Journey

Cross-checking planned technical solutions (`SOLUTION`, slash-delimited) against installed station bands (`TIER_1`..`TIER_4`, underscore-delimited), dual-carrier bandwidth rules (`ALPHA`/`BETA`), and mandatory extension flags (`EXT_BW`) previously ran inside sluggish nested row loops.

During migration from VBA to `xlwings` + Python, **two practical failures drove the final hardening**:
1. **Invisible Whitespace in Spreadsheet Headers:** Column headers exported from operational tools occasionally arrived with leading/trailing spaces (e.g., `" Tech Activity "` instead of `"Tech Activity"`), breaking strict dictionary lookups silently until diagnostic error reporting and automated header trimming were added.
2. **Combinatorial Explosion in Dual-Carrier & Sub-Band Rules:** Manually writing nested `if/elif` chains for Tier-3 frequency aliases (`LOWA -> LOW`, `HIGHA/HIGHB -> HIGH`, `MIDC -> MID`) and multi-carrier rules made maintenance error-prone.

### Engineering Resolution
- Refactored the entire rule set into a **100% vectorized Explode-Merge-Reduce pipeline** in Pandas/NumPy:
  - Priority 1 & 2 masks via `np.select` (`Check Schedule`, `OK SWAP`).
  - Vectorized token explosion (`.str.split().explode()`), Tier-3 alias mapping, `pd.merge(..., validate="many_to_one")` against installed spectrum, and row reduction via `.groupby(level=0).all()` in $O(N)$ C-level array passes.

```mermaid
flowchart LR
    A["Engineering Tracker<br/>(TECH_TIER, SOLUTION, TIER_1..4, BW Flags)"] --> B["Header Trim + Vectorized Cleanup<br/>Strip + Upper + Remove '.0'"]
    B --> C{"Priority Masks<br/>np.select"}
    C -->|"#N/A or #N/D"| D["Check Schedule"]
    C -->|"Null / 0 / NONE"| E["OK SWAP"]
    C -->|"Active Tech Tier"| F["Explode Requested & Installed Tokens<br/>+ Tier-3 Alias Normalization"]
    F --> G["Many-to-One Hash Merge<br/>+ Dual-Carrier & EXT_BW Masks"]
    G --> H["Reduce per Row<br/>groupby(level=0).all()"]
    H --> I["OK / NOK"]
```

---

## Standalone CLI Quickstart

```bash
python data/mock/generate_mock_data.py
python -m src.04_vectorized_frequency_validator.validator \
  --input data/mock/frequency_validation_workbook.xlsx \
  --output data/output/frequency_validation_checked.xlsx \
  --header-row 1
```
