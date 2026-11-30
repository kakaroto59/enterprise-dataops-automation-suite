"""RF Planning ETL & Vectorized Trigonometric KML Sector Generator.

Refactors fragile fixed-column Excel/VBA geospatial scripts into a dynamic-header
Pandas ingestion pipeline paired with vectorized NumPy trigonometric polygon
generation (azimuth, beamwidth, radius, and cosine latitude meridian correction)
and a 5-level hierarchical KML 2.2 exporter (State > Site > Tier > Freq > Azimuth).
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Mapping
from xml.sax.saxutils import escape as xml_escape

import numpy as np
import pandas as pd

TECH_TIER_LABELS: dict[str, str] = {
    "TIER_1": "2G",
    "TIER_2": "3G",
    "TIER_3": "4G",
    "TIER_4": "5G",
}

NR_BAND_MAP: dict[str, str] = {
    "N1": "2100",
    "N40": "2300",
    "N7": "2600",
    "N78": "3500",
}

CANONICAL_COLUMNS: tuple[str, ...] = (
    "STATE",
    "SITE_ID",
    "CELL_NAME",
    "LATITUDE",
    "LONGITUDE",
    "AZIMUTH",
    "FREQUENCY",
)

HEADER_ALIASES: dict[str, tuple[str, ...]] = {
    "STATE": ("STATE", "UF", "REGION_STATE"),
    "SITE_ID": ("SITE_ID", "SITE", "BTS DESIGN CELL ID", "CO-SITE", "SINGLE RAN NAME"),
    "CELL_NAME": ("CELL_NAME", "*CELL NAME", "CELLNAME", "SINGLE RAN CELL NAME", "CELL NAME"),
    "LATITUDE": ("LATITUDE", "LATITUDEDLL", "LAT"),
    "LONGITUDE": ("LONGITUDE", "LONGITUDEDLL", "LON", "LONG"),
    "AZIMUTH": ("AZIMUTH", "AZIMUTE", "AZ"),
    "FREQUENCY": ("FREQUENCY", "*CELL TYPE", "CARRIER", "FREQUENCYBAND", "BAND"),
}

_KML_STYLES_XML = """    <Style id="s1"><LineStyle><color>ff0000ff</color><width>1.5</width></LineStyle><PolyStyle><color>7d0000ff</color></PolyStyle></Style>
    <Style id="s2"><LineStyle><color>ff00ff00</color><width>1.5</width></LineStyle><PolyStyle><color>7d00ff00</color></PolyStyle></Style>
    <Style id="s3"><LineStyle><color>ffff0000</color><width>1.5</width></LineStyle><PolyStyle><color>7d0000ff</color></PolyStyle></Style>
    <Style id="s4"><LineStyle><color>ff00ffff</color><width>1.5</width></LineStyle><PolyStyle><color>7d00ffff</color></PolyStyle></Style>
    <Style id="sd"><LineStyle><color>ff888888</color><width>1.5</width></LineStyle><PolyStyle><color>7d888888</color></PolyStyle></Style>"""


def escape_kml_text(value: object) -> str:
    """Escape XML special characters safely for KML node labels."""
    return xml_escape("" if value is None else str(value), {'"': "&quot;", "'": "&apos;"})


def _resolve_header_map(raw_columns: pd.Index) -> dict[str, str]:
    """Locate canonical fields by column header name regardless of physical position."""
    upper_lookup = {str(col).strip().upper(): col for col in raw_columns}
    resolved: dict[str, str] = {}
    for canonical, aliases in HEADER_ALIASES.items():
        for alias in aliases:
            if alias.upper() in upper_lookup:
                resolved[canonical] = upper_lookup[alias.upper()]
                break
    return resolved


def normalize_rnp_tier_sheet(
    df: pd.DataFrame,
    tech_tier: str,
) -> pd.DataFrame:
    """Normalize a technology RNP table via dynamic headers and vectorized rules."""
    if df.empty:
        return pd.DataFrame(columns=[*CANONICAL_COLUMNS, "TECH_TIER"])

    col_map = _resolve_header_map(df.columns)
    missing = [c for c in ("STATE", "CELL_NAME", "LATITUDE", "LONGITUDE", "AZIMUTH", "FREQUENCY") if c not in col_map]
    if missing:
        raise ValueError(f"RNP tier '{tech_tier}' missing required headers: {missing}")

    work = pd.DataFrame(index=df.index)
    for canonical in CANONICAL_COLUMNS:
        if canonical in col_map:
            work[canonical] = df[col_map[canonical]]
        else:
            work[canonical] = ""

    # Strict whitespace stripping prevents split state/site folders in KML
    for text_col in ("STATE", "SITE_ID", "CELL_NAME", "FREQUENCY"):
        work[text_col] = work[text_col].fillna("").astype(str).str.strip()

    tier_upper = tech_tier.strip().upper()
    work["STATE"] = work["STATE"].str.upper()

    # Fallback site code extraction when SITE_ID is missing or longer RAN identifier
    fallback_site = np.where(
        work["CELL_NAME"].str.len() >= 12,
        work["CELL_NAME"].str.slice(5, 12),
        work["CELL_NAME"],
    )
    if tier_upper in {"TIER_4", "5G"}:
        # Preserve trailing 7-char canonical site key if SINGLE RAN NAME carries a prefix
        site_trimmed = np.where(
            work["SITE_ID"].str.len() > 7,
            work["SITE_ID"].str.slice(-7),
            work["SITE_ID"],
        )
        work["SITE_ID"] = np.where(site_trimmed != "", site_trimmed, fallback_site)
    else:
        work["SITE_ID"] = np.where(work["SITE_ID"] != "", work["SITE_ID"], fallback_site)

    freq_upper = work["FREQUENCY"].str.upper()
    if tier_upper in {"TIER_1", "2G"}:
        # Remove 3-char radio family prefix (e.g. 'GSM900' -> '900', 'DCS1800' -> '1800')
        stripped_2g = freq_upper.str.extract(r"^[A-Z]{3}(\d+)", expand=False)
        work["FREQUENCY"] = stripped_2g.fillna(freq_upper)
    elif tier_upper in {"TIER_4", "5G"}:
        work["FREQUENCY"] = freq_upper.replace(NR_BAND_MAP)
    else:
        work["FREQUENCY"] = freq_upper

    for num_col in ("LATITUDE", "LONGITUDE", "AZIMUTH"):
        raw_num = work[num_col].astype(str).str.replace(",", ".", regex=False).str.strip()
        work[num_col] = pd.to_numeric(raw_num, errors="coerce")

    work["TECH_TIER"] = TECH_TIER_LABELS.get(tier_upper, tier_upper)
    work = work.dropna(subset=["LATITUDE", "LONGITUDE", "AZIMUTH"]).reset_index(drop=True)
    return work[[*CANONICAL_COLUMNS, "TECH_TIER"]]


def compute_sector_polygons_vectorized(
    df: pd.DataFrame,
    num_arc_points: int = 20,
) -> list[str]:
    """Compute KML polygon coordinate strings for all sectors using 2D NumPy broadcasting."""
    if df.empty:
        return []

    freq_mhz = (
        pd.to_numeric(df["FREQUENCY"].astype(str).str.extract(r"(\d+)", expand=False), errors="coerce")
        .fillna(1800.0)
        .to_numpy(dtype=float)
    )
    radius = np.select(
        [freq_mhz < 1000.0, freq_mhz >= 2600.0],
        [0.008, 0.003],
        default=0.005,
    )[:, None]
    beamwidth = np.select(
        [freq_mhz < 1000.0, freq_mhz >= 2600.0],
        [40.0, 70.0],
        default=60.0,
    )[:, None]

    lat = df["LATITUDE"].to_numpy(dtype=float)[:, None]
    lon = df["LONGITUDE"].to_numpy(dtype=float)[:, None]
    az = df["AZIMUTH"].to_numpy(dtype=float)[:, None]

    fractions = np.linspace(0.0, 1.0, num_arc_points + 1)[None, :]
    angles_rad = np.radians(az - (beamwidth / 2.0) + beamwidth * fractions)

    cos_lat = np.maximum(np.cos(np.radians(lat)), 1e-6)
    arc_lats = lat + radius * np.cos(angles_rad)
    arc_lons = lon + (radius * np.sin(angles_rad)) / cos_lat

    rings: list[str] = []
    lat_0 = lat[:, 0]
    lon_0 = lon[:, 0]
    for row_idx in range(len(df)):
        center_pt = f"{lon_0[row_idx]:.6f},{lat_0[row_idx]:.6f},0"
        arc_pts = [f"{arc_lons[row_idx, k]:.6f},{arc_lats[row_idx, k]:.6f},0" for k in range(num_arc_points + 1)]
        rings.append(" ".join([center_pt, *arc_pts, center_pt]))
    return rings


def resolve_sector_style_ids(cell_names: pd.Series) -> pd.Series:
    """Assign KML styleUrl IDs vectorially from trailing cell sector digits."""
    last_char = cell_names.fillna("").astype(str).str.strip().str[-1:]
    styles = np.select(
        [
            last_char.isin(["1", "5", "9"]),
            last_char.isin(["2", "6", "0"]),
            last_char.isin(["3", "7"]),
            last_char.isin(["4", "8"]),
        ],
        ["#s1", "#s2", "#s3", "#s4"],
        default="#sd",
    )
    return pd.Series(styles, index=cell_names.index, name="STYLE_ID")


def export_hierarchical_kml(
    df: pd.DataFrame,
    output_kml_path: str | Path,
    num_arc_points: int = 20,
) -> Path:
    """Export normalized sectors into a 5-level nested KML file sorted for control breaks."""
    out = Path(output_kml_path)
    out.parent.mkdir(parents=True, exist_ok=True)

    if df.empty:
        out.write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n<kml xmlns="http://www.opengis.net/kml/2.2">\n  <Document>\n'
            f"{_KML_STYLES_XML}\n  </Document>\n</kml>\n",
            encoding="utf-8",
        )
        return out

    sorted_df = df.sort_values(
        by=["STATE", "SITE_ID", "TECH_TIER", "FREQUENCY", "AZIMUTH", "CELL_NAME"]
    ).reset_index(drop=True)
    sorted_df["POLYGON_COORDS"] = compute_sector_polygons_vectorized(sorted_df, num_arc_points=num_arc_points)
    sorted_df["STYLE_ID"] = resolve_sector_style_ids(sorted_df["CELL_NAME"])

    lines: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<kml xmlns="http://www.opengis.net/kml/2.2">',
        "  <Document>",
        _KML_STYLES_XML,
    ]

    cur = ["", "", "", "", None]  # state, site, tech, freq, azimuth
    open_depth = 0

    def close_levels(target_depth: int) -> None:
        nonlocal open_depth
        while open_depth > target_depth:
            indent = "  " * (open_depth + 1)
            lines.append(f"{indent}</Folder>")
            open_depth -= 1

    for row in sorted_df.itertuples(index=False):
        az_val = int(round(float(row.AZIMUTH)))
        keys = [row.STATE, row.SITE_ID, row.TECH_TIER, row.FREQUENCY, az_val]

        diff_idx = next((i for i in range(5) if keys[i] != cur[i]), None)
        if diff_idx is not None:
            close_levels(diff_idx)
            for lvl in range(diff_idx, 5):
                indent = "  " * (lvl + 2)
                if lvl == 0:
                    label = escape_kml_text(row.STATE)
                elif lvl == 1:
                    label = escape_kml_text(row.SITE_ID)
                elif lvl == 2:
                    label = escape_kml_text(row.TECH_TIER)
                elif lvl == 3:
                    label = f"{escape_kml_text(row.FREQUENCY)} MHz"
                else:
                    label = f"Azimuth {az_val}"

                lines.append(f"{indent}<Folder>")
                lines.append(f"{indent}  <name>{label}</name>")
                if lvl == 1:
                    site_lbl = escape_kml_text(row.SITE_ID)
                    lines.append(
                        f"{indent}  <Placemark><name>{site_lbl}</name>"
                        f"<Point><coordinates>{float(row.LONGITUDE):.6f},{float(row.LATITUDE):.6f},0</coordinates></Point></Placemark>"
                    )
                cur[lvl] = keys[lvl]
                for reset_lvl in range(lvl + 1, 5):
                    cur[reset_lvl] = "" if reset_lvl < 4 else None
                open_depth = lvl + 1

        cell_lbl = escape_kml_text(row.CELL_NAME)
        lines.append(
            f"              <Placemark><name>{cell_lbl}</name><styleUrl>{row.STYLE_ID}</styleUrl>"
            f"<Polygon><outerBoundaryIs><LinearRing><coordinates>{row.POLYGON_COORDS}</coordinates></LinearRing></outerBoundaryIs></Polygon></Placemark>"
        )

    close_levels(0)
    lines.extend(["  </Document>", "</kml>", ""])
    out.write_text("\n".join(lines), encoding="utf-8")
    return out


def run_kml_pipeline(
    input_path: str | Path,
    output_kml_path: str | Path,
    sheet_tier_map: Mapping[str, str] | None = None,
    num_arc_points: int = 20,
) -> dict[str, object]:
    """Load all RNP sheets from Excel, normalize vectorially, and export KML."""
    tier_map = dict(
        sheet_tier_map
        or {
            "RNP_TIER_1": "TIER_1",
            "RNP_TIER_2": "TIER_2",
            "RNP_TIER_3": "TIER_3",
            "RNP_TIER_4": "TIER_4",
        }
    )
    xl = pd.ExcelFile(input_path)
    frames: list[pd.DataFrame] = []
    for sheet_name, tier in tier_map.items():
        if sheet_name in xl.sheet_names:
            raw_sheet = xl.parse(sheet_name)
            frames.append(normalize_rnp_tier_sheet(raw_sheet, tech_tier=tier))
    xl.close()

    combined = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame(columns=[*CANONICAL_COLUMNS, "TECH_TIER"])
    saved = export_hierarchical_kml(combined, output_kml_path=output_kml_path, num_arc_points=num_arc_points)
    return {
        "output_kml": str(saved),
        "total_sectors": int(len(combined)),
        "sites": int(combined["SITE_ID"].nunique()) if not combined.empty else 0,
        "states": int(combined["STATE"].nunique()) if not combined.empty else 0,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Vectorized RF RNP ETL & Hierarchical KML Generator")
    parser.add_argument("--input", required=True, help="Path to multi-sheet RNP Excel workbook (.xlsx)")
    parser.add_argument(
        "--output-kml",
        default="data/output/network_sectors.kml",
        help="Destination KML output file",
    )
    args = parser.parse_args()

    res = run_kml_pipeline(input_path=args.input, output_kml_path=args.output_kml)
    print(f"KML exported -> {res['output_kml']} ({res['total_sectors']} sectors across {res['sites']} sites)")


if __name__ == "__main__":
    main()
