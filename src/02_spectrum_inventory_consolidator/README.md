# Chapter 02 — Dynamic Spectrum Inventory Consolidator

Turns boolean band license flags in `STA_INVENTORY` spreadsheets into underscore-delimited spectrum strings (`TIER_1`..`TIER_4`). Runs standalone on inventory exports or supplies the format expected by Chapter 04.

## Background

Network spreadsheets needed four summary columns (`2G`, `3G`, `4G`, `5G`) showing every active licensed frequency per station. Originally the workbook used nested `VLOOKUP` + `MATCH` concatenations tied to a static auxiliary matrix (`aux`) where engineers had to list every possible band combination by hand.

Whenever a new carrier band or licensing combination showed up, it missed the `aux` table and broke downstream checks. An early attempt to replace that with Excel `XLOOKUP`/`INDEX` formulas also failed with `#VALUE!` because row lookup scanned full `$1:$1` headers starting at column `A`, whereas the value matrix pointed to `$B:$WL` and misaligned the array width.

## Vectorized Consolidation & Excel Bridge

Instead of maintaining lookup tables, `consolidate_active_spectrum` checks license flags (`SIM`, `YES`, `TRUE`, `1`) directly across columns in Pandas/NumPy and joins active bands per row. When desktop Excel compatibility is still required, `build_aligned_index_match_formulas` anchors `INDEX` ranges at `$A:$WL` and pairs them with `TEXTJOIN("_", TRUE, ...)` so Excel evaluates without `#VALUE!`.

```mermaid
flowchart LR
    A["Master Inventory Sheet (STA)<br/>(Boolean License Flags per Band)"] --> B["Vectorized Flag Evaluation<br/>isin({'SIM','YES','TRUE','1'})"]
    B --> C["Column-Wise Array Join<br/>(Zero Row Loops / No aux Table)"]
    C --> D["Canonical Active Spectrum<br/>TIER_1..TIER_4 (e.g. 700_1800_2600)"]
    A -.->|"Optional Excel Bridge"| E["Dimension-Aligned Formulas<br/>TEXTJOIN + INDEX($A:$WL) / No #VALUE!"]
```

## CLI Usage

```bash
python data/mock/generate_mock_data.py
python -m src.02_spectrum_inventory_consolidator.inventory_consolidator \
  --input data/mock/sta_license_inventory.xlsx \
  --output data/output/consolidated_spectrum_inventory.xlsx
```
