# Chapter 04 — Vectorized Frequency Matrix Validator

Checks planned technical solutions (`SOLUTION`) against installed station bands (`TIER_1`..`TIER_4`), dual-carrier flags (`ALPHA`/`BETA`), and `EXT_BW` rules. Runs standalone via CLI or through an `xlwings` Excel hook.

## Rule & Header Quirks

Comparing slash-delimited solutions against underscore-delimited tower bands used to run inside slow nested row loops. During the move from VBA to `xlwings` + Python, two data issues forced most of the defensive logic:

- Operational exports occasionally contained leading or trailing spaces in headers (such as `" Tech Activity "` instead of `"Tech Activity"`), which caused strict column lookups to fail until header trimming and explicit missing-column errors went in.
- Maintaining nested `if/elif` branches for Tier-3 frequency aliases (`LOWA -> LOW`, `HIGHA/HIGHB -> HIGH`, `MIDC -> MID`) alongside dual-carrier and extension rules grew hard to change without breaking existing cases.

## Explode-Merge-Reduce Flow

The validator handles special-case overrides (`Check Schedule`, `OK SWAP`) first using `np.select` masks. Active rows then split via `.str.split().explode()`, normalize Tier-3 aliases, merge against installed bands with `pd.merge(..., validate="many_to_one")`, and collapse back per original row using `.groupby(level=0).all()` in $O(N)$ C-level array passes.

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

## CLI Usage

```bash
python data/mock/generate_mock_data.py
python -m src.04_vectorized_frequency_validator.validator \
  --input data/mock/frequency_validation_workbook.xlsx \
  --output data/output/frequency_validation_checked.xlsx \
  --header-row 1
```
