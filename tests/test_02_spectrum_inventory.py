"""Unit tests for Chapter 02 (Dynamic Spectrum Inventory Consolidator)."""

from __future__ import annotations

import importlib
from pathlib import Path
import sys

import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

inv = importlib.import_module("src.02_spectrum_inventory_consolidator.inventory_consolidator")


def test_consolidate_active_spectrum_vectorially() -> None:
    sta_df = pd.DataFrame(
        [
            {
                "SITE_ID": "SITE-10",
                "LIC_T1_850": "SIM", "LIC_T1_900": "NÃO", "LIC_T1_1800": "YES",
                "LIC_T2_850": "NÃO", "LIC_T2_2100": "1",
                "LIC_T3_700": "SIM", "LIC_T3_1800": "SIM", "LIC_T3_2600": "SIM",
                "LIC_T4_3500": "TRUE",
            },
            {
                "SITE_ID": "SITE-20",
                "LIC_T1_850": "NÃO", "LIC_T1_900": "NÃO", "LIC_T1_1800": "NÃO",
                "LIC_T4_3500": "NÃO",
            },
        ]
    )

    out = inv.consolidate_active_spectrum(sta_df)
    assert out.loc[0, "TIER_1"] == "850_1800"
    assert out.loc[0, "TIER_2"] == "2100"
    assert out.loc[0, "TIER_3"] == "700_1800_2600"
    assert out.loc[0, "TIER_4"] == "3500"
    assert out.loc[1, "TIER_1"] == ""
    assert out.loc[1, "TIER_4"] == ""


def test_aligned_index_match_formulas_start_at_column_a() -> None:
    formulas = inv.build_aligned_index_match_formulas(n_rows=2, sta_sheet="STA_INVENTORY", last_col="WL", start_row=3)
    assert len(formulas) == 2
    tier3_row1 = formulas.loc[0, "TIER_3"]
    assert tier3_row1.startswith('=TEXTJOIN("_",TRUE,')
    # Every INDEX range must anchor at $A so row $1:$1 matches width without #VALUE!
    assert "'STA_INVENTORY'!$A:$WL" in tier3_row1
    assert "'STA_INVENTORY'!$B:$WL" not in tier3_row1
    assert "MATCH(B3," in tier3_row1
    assert "MATCH(B4," in formulas.loc[1, "TIER_3"]
