# Chapter 02 — Dynamic Spectrum Inventory Consolidator

> **Role in the Operational Belt:** **Stage 2 (Physical Inventory Layer)** — Works standalone on station license spreadsheets (`STA_INVENTORY`) to turn dozens of boolean license columns into compact underscore-delimited spectrum strings (`TIER_1`..`TIER_4`), directly feeding Chapter 04's frequency validation matrix.

---

## The Real-World Pain & Development Journey

After physical planning, engineering spreadsheets needed four summary columns (`2G`, `3G`, `4G`, `5G`) listing every licensed frequency active on a tower. Originally, the workbook depended on **"spaghetti formulas"**: deeply nested `VLOOKUP` + `MATCH` concatenations referencing a static auxiliary matrix (`aux`) of all manually enumerated band combinations.

During iteration, **two bottlenecks surfaced**:
1. **Fragile Auxiliary Lookup Tables:** Every time a new carrier band or licensing combination appeared, the concatenated string missed the `aux` lookup table and broke downstream validation.
2. **The `#VALUE!` Matrix Dimension Trap:** An initial `XLOOKUP` / `INDEX` optimization failed with `#VALUE!` because row lookup searched `$1:$1` (full worksheet width starting at column `A`) while the matrix returned `$B:$WL` (missing column `A`), causing Excel array dimensions to misalign.

### Engineering Resolution
- Built a **100% vectorized Pandas/NumPy column accumulator** (`consolidate_active_spectrum`) that evaluates license flags (`SIM`, `YES`, `TRUE`, `1`) across all frequency columns without row-level loops or external combination tables.
- Also synthesized **dimension-aligned Excel formulas** (`build_aligned_index_match_formulas`) anchoring every `INDEX` range at `$A:$WL` paired with `TEXTJOIN("_", TRUE, ...)` so desktop spreadsheets evaluate cleanly without `#VALUE!`.

```mermaid
flowchart LR
    A["Master Inventory Sheet (STA)<br/>(Boolean License Flags per Band)"] --> B["Vectorized Flag Evaluation<br/>isin({'SIM','YES','TRUE','1'})"]
    B --> C["Column-Wise Array Join<br/>(Zero Row Loops / No aux Table)"]
    C --> D["Canonical Active Spectrum<br/>TIER_1..TIER_4 (e.g. 700_1800_2600)"]
    A -.->|"Optional Excel Bridge"| E["Dimension-Aligned Formulas<br/>TEXTJOIN + INDEX($A:$WL) / No #VALUE!"]
```

---

## Standalone CLI Quickstart

```bash
python data/mock/generate_mock_data.py
python -m src.02_spectrum_inventory_consolidator.inventory_consolidator \
  --input data/mock/sta_license_inventory.xlsx \
  --output data/output/consolidated_spectrum_inventory.xlsx
```
