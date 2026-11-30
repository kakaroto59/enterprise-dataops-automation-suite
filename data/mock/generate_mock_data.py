"""Synthetic, LGPD/NDA-safe mock dataset generator & 6-chapter end-to-end smoke runner."""

from __future__ import annotations

import importlib
from pathlib import Path
import sys

import openpyxl
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

c1 = importlib.import_module("src.01_rf_geospatial_kml_generator.kml_generator")
c2 = importlib.import_module("src.02_spectrum_inventory_consolidator.inventory_consolidator")
c3 = importlib.import_module("src.03_schedule_hash_join_synchronizer.synchronizer")
c4 = importlib.import_module("src.04_vectorized_frequency_validator.validator")
c5 = importlib.import_module("src.05_atomic_compliance_auditor.auditor")
c6 = importlib.import_module("src.06_rollout_sla_etl_dashboard.pipeline")

MOCK_DIR = ROOT_DIR / "data" / "mock"
OUTPUT_DIR = ROOT_DIR / "data" / "output"


def create_chapter_01_mocks() -> None:
    """Chapter 01: Multi-sheet RNP plan -> Vectorized NumPy sector KML."""
    rnp_t1 = pd.DataFrame(
        [
            {"STATE": "DF ", "BTS DESIGN CELL ID": "SITE-1001", "*CELL NAME": "2SITE-1001A1", "LATITUDE": -15.7801, "LONGITUDE": -47.9292, "AZIMUTH": 0, "*CELL TYPE": "GSM900"},
            {"STATE": "df", "BTS DESIGN CELL ID": "SITE-1001", "*CELL NAME": "2SITE-1001B2", "LATITUDE": -15.7801, "LONGITUDE": -47.9292, "AZIMUTH": 120, "*CELL TYPE": "DCS1800"},
        ]
    )
    rnp_t2 = pd.DataFrame(
        [
            {"STATE": "DF", "CO-SITE": "SITE-1001", "CELLNAME": "3SITE-1001C3", "LATITUDEDLL": -15.7801, "LONGITUDEDLL": -47.9292, "AZIMUTH": 240, "CARRIER": "2100"},
        ]
    )
    rnp_t3 = pd.DataFrame(
        [
            {"STATE": "GO", "SITE": "SITE-1002", "SINGLE RAN CELL NAME": "4SITE-1002A1", "LATITUDEDLL": -16.6869, "LONGITUDEDLL": -49.2648, "AZIMUTH": 60, "CARRIER": "700"},
        ]
    )
    rnp_t4 = pd.DataFrame(
        [
            {"STATE": "DF", "SINGLE RAN NAME": "REG_DF_SITE-1001", "CELL NAME": "5SITE-1001A4", "LATITUDEDLL": -15.7801, "LONGITUDEDLL": -47.9292, "AZIMUTH": 120, "FREQUENCYBAND": "N78"},
        ]
    )
    rnp_xlsx = MOCK_DIR / "rnp_network_plan.xlsx"
    with pd.ExcelWriter(rnp_xlsx, engine="openpyxl") as writer:
        rnp_t1.to_excel(writer, sheet_name="RNP_TIER_1", index=False)
        rnp_t2.to_excel(writer, sheet_name="RNP_TIER_2", index=False)
        rnp_t3.to_excel(writer, sheet_name="RNP_TIER_3", index=False)
        rnp_t4.to_excel(writer, sheet_name="RNP_TIER_4", index=False)

    c1.run_kml_pipeline(
        input_path=rnp_xlsx,
        output_kml_path=OUTPUT_DIR / "network_sectors.kml",
    )


def create_chapter_02_mocks() -> None:
    """Chapter 02: STA license flag matrix -> consolidated TIER_1..TIER_4 spectrum workbook."""
    sta_df = pd.DataFrame(
        [
            {
                "SITE_ID": "SITE-1001",
                "LIC_T1_850": "SIM", "LIC_T1_900": "NÃO", "LIC_T1_1800": "SIM",
                "LIC_T2_850": "NÃO", "LIC_T2_2100": "SIM", "LIC_T2_2100_ALT": "NÃO",
                "LIC_T3_700": "SIM", "LIC_T3_850": "NÃO", "LIC_T3_1800": "SIM", "LIC_T3_2100": "NÃO",
                "LIC_T3_2100_ALT": "NÃO", "LIC_T3_2300": "NÃO", "LIC_T3_2600": "SIM", "LIC_T3_2600_EXT": "NÃO",
                "LIC_T4_700": "NÃO", "LIC_T4_2100": "NÃO", "LIC_T4_2300": "NÃO", "LIC_T4_2600": "NÃO", "LIC_T4_3500": "SIM",
            },
            {
                "SITE_ID": "SITE-1002",
                "LIC_T1_850": "NÃO", "LIC_T1_900": "SIM", "LIC_T1_1800": "NÃO",
                "LIC_T2_850": "SIM", "LIC_T2_2100": "SIM", "LIC_T2_2100_ALT": "SIM",
                "LIC_T3_700": "SIM", "LIC_T3_850": "SIM", "LIC_T3_1800": "NÃO", "LIC_T3_2100": "SIM",
                "LIC_T3_2100_ALT": "NÃO", "LIC_T3_2300": "SIM", "LIC_T3_2600": "NÃO", "LIC_T3_2600_EXT": "NÃO",
                "LIC_T4_700": "NÃO", "LIC_T4_2100": "NÃO", "LIC_T4_2300": "SIM", "LIC_T4_2600": "NÃO", "LIC_T4_3500": "SIM",
            },
        ]
    )
    sta_xlsx = MOCK_DIR / "sta_license_inventory.xlsx"
    with pd.ExcelWriter(sta_xlsx, engine="openpyxl") as writer:
        sta_df.to_excel(writer, sheet_name="STA_INVENTORY", index=False)

    c2.run_inventory_consolidation(
        input_path=sta_xlsx,
        output_path=OUTPUT_DIR / "consolidated_spectrum_inventory.xlsx",
    )


def create_chapter_03_mocks() -> None:
    """Chapter 03: Regional filter + O(N) hash join + dynamic XLOOKUP/COUNTIF injection."""
    schedule_df = pd.DataFrame(
        [
            {"REGIONAL": "REG_CENTRAL", "SITE_ID": "SITE-4001", "SITE_SHORT": "S4001", "KEY_REF": "K-4001", "INTERVENTION_ID": "INT-1001", "VENDOR": "VENDOR_X"},
            {"REGIONAL": "REG_SOUTH", "SITE_ID": "SITE-4002", "SITE_SHORT": "S4002", "KEY_REF": "K-4002", "INTERVENTION_ID": "INT-1002", "VENDOR": "VENDOR_Y"},
            {"REGIONAL": "REG_NORTH", "SITE_ID": "SITE-4003", "SITE_SHORT": "S4003", "KEY_REF": "K-4003", "INTERVENTION_ID": "INT-9999", "VENDOR": "VENDOR_Z"},
        ]
    )
    solutions_df = pd.DataFrame(
        [
            {"INTERVENTION_ID": "INT-1001", "BAND_PLAN": "LOW/MID", "STATUS": "APPROVED"},
            {"INTERVENTION_ID": "INT-1002", "BAND_PLAN": "HIGH", "STATUS": "PENDING"},
            {"INTERVENTION_ID": "INT-9999", "BAND_PLAN": "ULTRA", "STATUS": "IGNORED_REGION"},
        ]
    )
    src_path = MOCK_DIR / "secondary_rollout_source.xlsx"
    with pd.ExcelWriter(src_path, engine="openpyxl") as writer:
        schedule_df.to_excel(writer, sheet_name="PN_SCHEDULE", index=False)
        solutions_df.to_excel(writer, sheet_name="SOLUTIONS", index=False)

    c3.synchronize_workbooks(
        source_workbook=src_path,
        output_workbook=OUTPUT_DIR / "synchronized_rollout_control.xlsx",
    )


def create_chapter_04_mocks() -> None:
    """Chapter 04: Vectorized Explode-Merge-Reduce frequency validation matrix."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "FREQ_MATRIX"

    ws.append(["SYNTHETIC RF DEPLOYMENT MATRIX"])
    ws.append(["SITE_ID", "TECH_TIER", "SOLUTION", "TIER_1", "TIER_2", "TIER_3", "TIER_4", "BW_DUAL_ACTIVITY", "BW_EXT_ACTIVITY"])
    rows = [
        ["SITE-3001", "TIER_1", "BASE", "BASE_LOW", "", "", "", "-", "-"],
        ["SITE-3002", "TIER_2", "DUAL/LOW", "", "DUALA_DUALB_LOW", "", "", "ALPHA+BETA", "-"],
        ["SITE-3003", "TIER_2", "DUAL", "", "DUALA_LOW", "", "", "ALPHA+BETA", "-"],
        ["SITE-3004", "TIER_3", "LOW/HIGH/MID", "", "", "LOWA_HIGHB_MIDC_MIDEXT", "", "-", "EXT_BW"],
        ["SITE-3005", "TIER_3", "LOW/MID", "", "", "LOWA_MIDC", "", "-", "EXT_BW"],
        ["SITE-3006", "TIER_4", "ULTRA", "", "", "", "ULTRA_HIGH", "-", "-"],
        ["SITE-3007", "TIER_3", "#N/A", "", "", "LOWA", "", "-", "-"],
        ["SITE-3008", "TIER_2", "0", "", "", "", "", "-", "-"],
    ]
    for r in rows:
        ws.append(r)

    wb_path = MOCK_DIR / "frequency_validation_workbook.xlsx"
    wb.save(wb_path)
    wb.close()

    c4.run_validator_file(
        input_path=wb_path,
        output_path=OUTPUT_DIR / "frequency_validation_checked.xlsx",
        target_column_letter="J",
    )


def create_chapter_05_mocks() -> None:
    """Chapter 05: Duplicate header disambiguation + atomic multi-sector compliance audit."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "COMPLIANCE_BASE"

    ws.append(["SYSTEM EXPORT METADATA - SYNTHETIC MOCK DATASET"])
    ws.append(
        [
            "SITE_ID",
            "RECORD_KEY",
            "SI_STATUS",
            "ROLLOUT_STATUS",
            "STATION_STATE",
            "OBSERVATION",
            "AUDIT_OWNER_STATUS",
            "FLOW_CATEGORY",
            "IW_STAGE",
            "SOLUTION",
            "OBSERVATION",
        ]
    )
    rows = [
        ["SITE-2001", "SITE-2001_SEC1", "OK", "OK", "Mobilized", "Ready sector 1", "PENDING", "New", "20 - Commissioning", "LOW/MID", "Trailing note 1"],
        ["SITE-2001", "SITE-2001_SEC2", "OK", "OK", "In_Formalization", "Ready sector 2", "PENDING", "Remote_Sector_Reuse", "12 - Field Validation", "MID", "Trailing note 2"],
        ["SITE-2002", "SITE-2002_SEC1", "OK", "OK", "Mobilized", "Sector 1 OK", "PENDING", "New", "19 - Integration", "LOW", "Trailing note 3"],
        ["SITE-2002", "SITE-2002_SEC2", "OK", "OK", "Mobilized", "Sector 2 Out of bounds", "PENDING", "New", "10 - Early Civil", "LOW", "Trailing note 4"],
        ["SITE-2003", "SITE-2003_SEC1", "OK", "OK", "Mobilized", "Sector 1 OK", "CERTIFIED", "Remote_Sector_SN", "14 - Approval", "HIGH", "Trailing note 5"],
        ["SITE-2003", "SITE-2003_SEC2", "OK", "OK", "Mobilized", "Sector 2 Regressed", "CERTIFIED", "Reuse", "25 - Blocked", "HIGH", "Trailing note 6"],
    ]
    for r in rows:
        ws.append(r)

    wb_path = MOCK_DIR / "compliance_audit_workbook.xlsx"
    wb.save(wb_path)
    wb.close()

    c5.run_audit_file(
        input_path=wb_path,
        output_path=OUTPUT_DIR / "compliance_audit_report.xlsx",
    )


def create_chapter_06_mocks() -> None:
    """Chapter 06: Daily semicolon rollout logs + master schedule -> SLA dashboard + BarCharts."""
    new_rows = pd.DataFrame(
        [
            {"STATION": "SITE-1001", "ACTIVITY": "ACT-101", "STAGE_NAME": "21 - Logical Acceptance", "DAYS_IN_STAGE": 3.5},
            {"STATION": "SITE-1001", "ACTIVITY": "ACT-101", "STAGE_NAME": "22 - Traffic Release", "DAYS_IN_STAGE": 2.0},
            {"STATION": "SITE-1001", "ACTIVITY": "ACT-101", "STAGE_NAME": "23 - Final Site Acceptance", "DAYS_IN_STAGE": 8.0},
            {"STATION": "SITE-1002", "ACTIVITY": "ACT-102", "STAGE_NAME": "21 - Logical Acceptance", "DAYS_IN_STAGE": 4.5},
            {"STATION": "", "ACTIVITY": "SITE-1003", "STAGE_NAME": "22 - Traffic Release", "DAYS_IN_STAGE": 1.5},
            {"STATION": "SITE-9999", "ACTIVITY": "ACT-999", "STAGE_NAME": "21 - Logical Acceptance", "DAYS_IN_STAGE": 10.0},
        ]
    )
    reuse_rows = pd.DataFrame(
        [
            {"STATION": "IGNORED-1", "ACTIVITY": "SITE-1001", "STAGE_NAME": "22 - Execute Field Test", "DAYS_IN_STAGE": 2.0},
            {"STATION": "IGNORED-2", "ACTIVITY": "SITE-1001", "STAGE_NAME": "24 - Submit Acceptance CRQ", "DAYS_IN_STAGE": 3.0},
            {"STATION": "IGNORED-3", "ACTIVITY": "SITE-1002", "STAGE_NAME": "26 - Traffic Release", "DAYS_IN_STAGE": 1.0},
            {"STATION": "IGNORED-4", "ACTIVITY": "SITE-1002", "STAGE_NAME": "27 - Final Element Acceptance", "DAYS_IN_STAGE": 12.0},
        ]
    )
    new_csv = MOCK_DIR / "23112026-new_flow.csv"
    reuse_csv = MOCK_DIR / "23112026-reuse_flow.csv"
    new_rows.to_csv(new_csv, sep=";", index=False, encoding="utf-8")
    reuse_rows.to_csv(reuse_csv, sep=";", index=False, encoding="utf-8")

    schedule_df = pd.DataFrame(
        [
            {"SITE_ID": "SITE-1001", "REGIONAL": "REG_CENTRAL", "PRIORITY_TIER": "P1", "VENDOR_TEAM": "TEAM_A"},
            {"SITE_ID": "SITE-1002", "REGIONAL": "REG_SOUTH", "PRIORITY_TIER": "P1", "VENDOR_TEAM": "TEAM_B"},
            {"SITE_ID": "SITE-1003", "REGIONAL": "REG_CENTRAL", "PRIORITY_TIER": "P2", "VENDOR_TEAM": "TEAM_A"},
            {"SITE_ID": "SITE-9999", "REGIONAL": "REG_NORTH", "PRIORITY_TIER": "P3", "VENDOR_TEAM": "TEAM_C"},
        ]
    )
    schedule_xlsx = MOCK_DIR / "master_rollout_schedule.xlsx"
    schedule_df.to_excel(schedule_xlsx, index=False)

    target_sites = pd.DataFrame({"SITE_ID": ["SITE-1001", "SITE-1002", "SITE-1003", "SITE-9999"]})
    sites_csv = MOCK_DIR / "target_sites.csv"
    target_sites.to_csv(sites_csv, index=False)

    c6.run_etl_pipeline(
        log_entries=[(new_csv, "New"), (reuse_csv, "Reuse")],
        schedule_path=schedule_xlsx,
        output_path=OUTPUT_DIR / "consolidated_sla_dashboard.xlsx",
        sites_file=sites_csv,
    )


def main() -> None:
    MOCK_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    create_chapter_01_mocks()
    create_chapter_02_mocks()
    create_chapter_03_mocks()
    create_chapter_04_mocks()
    create_chapter_05_mocks()
    create_chapter_06_mocks()
    print("Generated all synthetic mock inputs and executed all 6 chapters successfully.")


if __name__ == "__main__":
    main()
