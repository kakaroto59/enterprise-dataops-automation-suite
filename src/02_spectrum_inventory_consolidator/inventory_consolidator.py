"""Dynamic Spectrum Inventory Consolidator (Replacing Spaghetti Lookups).

Replaces brittle concatenated VLOOKUP + static auxiliary combination tables
(and fixes #VALUE! XLOOKUP range misalignment) with vectorized boolean matrix
consolidation across technology license flags, plus dimension-aligned Excel
INDEX+MATCH / TEXTJOIN formula synthesis.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Mapping, Sequence

import numpy as np
import pandas as pd

DEFAULT_BAND_SCHEMA: dict[str, tuple[tuple[str, str], ...]] = {
    "TIER_1": (
        ("LIC_T1_850", "850"),
        ("LIC_T1_900", "900"),
        ("LIC_T1_1800", "1800"),
    ),
    "TIER_2": (
        ("LIC_T2_850", "850"),
        ("LIC_T2_2100", "2100"),
        ("LIC_T2_2100_ALT", "2100_ALT"),
    ),
    "TIER_3": (
        ("LIC_T3_700", "700"),
        ("LIC_T3_850", "850"),
        ("LIC_T3_1800", "1800"),
        ("LIC_T3_2100", "2100"),
        ("LIC_T3_2100_ALT", "2100_ALT"),
        ("LIC_T3_2300", "2300"),
        ("LIC_T3_2600", "2600"),
        ("LIC_T3_2600_EXT", "2600_EXT"),
    ),
    "TIER_4": (
        ("LIC_T4_700", "700"),
        ("LIC_T4_2100", "2100"),
        ("LIC_T4_2300", "2300"),
        ("LIC_T4_2600", "2600"),
        ("LIC_T4_3500", "3500"),
    ),
}

_ACTIVE_TOKENS: frozenset[str] = frozenset({"SIM", "YES", "TRUE", "1", "ACTIVE", "OK"})


def consolidate_active_spectrum(
    sta_df: pd.DataFrame,
    band_schema: Mapping[str, Sequence[tuple[str, str]]] | None = None,
    site_col: str = "SITE_ID",
) -> pd.DataFrame:
    """Consolidate per-band boolean license flags into underscore-joined tier strings vectorially."""
    schema = band_schema or DEFAULT_BAND_SCHEMA
    work = sta_df.copy()
    work.columns = [str(c).strip().upper() for c in work.columns]
    key_col = site_col.strip().upper()

    if key_col not in work.columns:
        raise ValueError(f"Inventory DataFrame missing required site column '{key_col}'")

    out = pd.DataFrame({key_col: work[key_col].fillna("").astype(str).str.strip()}, index=work.index)
    n_rows = len(work)

    for tier_name, pairs in schema.items():
        # Accumulate delimited band strings column-wise (zero row-level Python loops)
        acc = np.full(n_rows, "", dtype=object)
        for col_name, band_label in pairs:
            col_upper = col_name.strip().upper()
            if col_upper not in work.columns:
                continue
            is_active = work[col_upper].fillna("").astype(str).str.strip().str.upper().isin(_ACTIVE_TOKENS).to_numpy()
            has_prev = acc != ""
            suffix = np.where(has_prev, f"_{band_label}", band_label)
            acc = np.where(is_active, acc + suffix, acc)
        out[tier_name] = pd.Series(acc, index=work.index, dtype=str)

    return out


def build_aligned_index_match_formulas(
    n_rows: int,
    sta_sheet: str = "STA_INVENTORY",
    last_col: str = "WL",
    site_ref_col: str = "B",
    start_row: int = 3,
    band_schema: Mapping[str, Sequence[tuple[str, str]]] | None = None,
) -> pd.DataFrame:
    """Synthesize dimension-aligned INDEX+MATCH / TEXTJOIN formulas avoiding #VALUE! mismatch."""
    schema = band_schema or DEFAULT_BAND_SCHEMA
    if n_rows <= 0:
        return pd.DataFrame(columns=list(schema.keys()))

    rows = pd.Series(range(start_row, start_row + n_rows), dtype=str)
    result: dict[str, pd.Series] = {}

    for tier_name, pairs in schema.items():
        # Every INDEX starts from column $A so row $1:$1 header match width equals matrix width
        terms: list[pd.Series] = []
        for col_name, band_label in pairs:
            lookup_expr = (
                f'IF(INDEX(\'{sta_sheet}\'!$A:${last_col},'
                f'MATCH({site_ref_col}' + rows + f',\'{sta_sheet}\'!$B:$B,0),'
                f'MATCH("{col_name}",\'{sta_sheet}\'!$1:$1,0))="SIM","{band_label}","")'
            )
            terms.append(lookup_expr)
        joined_expr = terms[0]
        for term in terms[1:]:
            joined_expr = joined_expr + "," + term
        result[tier_name] = '=TEXTJOIN("_",TRUE,' + joined_expr + ")"

    return pd.DataFrame(result)


def run_inventory_consolidation(
    input_path: str | Path,
    output_path: str | Path,
    sheet_name: str = "STA_INVENTORY",
) -> dict[str, object]:
    """Read raw license matrix workbook and export consolidated active spectrum workbook."""
    path = Path(input_path)
    raw_df = pd.read_csv(path) if path.suffix.lower() == ".csv" else pd.read_excel(path, sheet_name=sheet_name)
    consolidated = consolidate_active_spectrum(raw_df)

    out_path = Path(output_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(out_path, engine="openpyxl") as writer:
        consolidated.to_excel(writer, sheet_name="CONSOLIDATED_SPECTRUM", index=False)

    return {
        "output_path": str(out_path),
        "sites_processed": int(len(consolidated)),
        "tiers": list(DEFAULT_BAND_SCHEMA.keys()),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Vectorized Spectrum License Inventory Consolidator")
    parser.add_argument("--input", required=True, help="STA inventory workbook or CSV path")
    parser.add_argument(
        "--output",
        default="data/output/consolidated_spectrum_inventory.xlsx",
        help="Destination consolidated Excel workbook path",
    )
    parser.add_argument("--sheet", default="STA_INVENTORY", help="Worksheet name when reading .xlsx")
    args = parser.parse_args()

    res = run_inventory_consolidation(input_path=args.input, output_path=args.output, sheet_name=args.sheet)
    print(f"Consolidated spectrum -> {res['output_path']} ({res['sites_processed']} sites)")


if __name__ == "__main__":
    main()
