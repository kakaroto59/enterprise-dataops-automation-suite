"""Unit tests for Chapter 01 (RF Geospatial Planning & Vectorized KML Generator)."""

from __future__ import annotations

import importlib
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

kml = importlib.import_module("src.01_rf_geospatial_kml_generator.kml_generator")


def test_dynamic_headers_normalization_and_band_mapping() -> None:
    # Shuffle columns physically and inject trailing whitespace + mixed casing
    t1_raw = pd.DataFrame(
        [
            {"*CELL TYPE": "GSM900", "AZIMUTH": 0, "LONGITUDE": -47.92, "LATITUDE": -15.78, "STATE": " df ", "BTS DESIGN CELL ID": "", "*CELL NAME": "2XDF_SITE-01A1"},
        ]
    )
    t4_raw = pd.DataFrame(
        [
            {"FREQUENCYBAND": "n78", "AZIMUTH": 120, "LATITUDEDLL": "-15,7801", "LONGITUDEDLL": "-47,9292", "STATE": "DF", "SINGLE RAN NAME": "REG_SITE-01", "CELL NAME": "5SITE-01A4"},
        ]
    )

    t1_norm = kml.normalize_rnp_tier_sheet(t1_raw, "TIER_1")
    t4_norm = kml.normalize_rnp_tier_sheet(t4_raw, "TIER_4")

    assert t1_norm.loc[0, "STATE"] == "DF"
    assert t1_norm.loc[0, "FREQUENCY"] == "900"
    assert t1_norm.loc[0, "SITE_ID"] == "SITE-01"  # slice(5, 12) fallback
    assert t1_norm.loc[0, "TECH_TIER"] == "2G"

    assert t4_norm.loc[0, "FREQUENCY"] == "3500"
    assert t4_norm.loc[0, "SITE_ID"] == "SITE-01"  # last 7 chars of SINGLE RAN NAME
    assert t4_norm.loc[0, "TECH_TIER"] == "5G"
    assert abs(float(t4_norm.loc[0, "LATITUDE"]) - (-15.7801)) < 1e-6


def test_vectorized_sector_polygons_and_valid_hierarchical_kml(tmp_path: Path) -> None:
    sectors = pd.DataFrame(
        [
            {"STATE": "DF", "SITE_ID": "SITE-01", "CELL_NAME": "2SITE-01A1", "LATITUDE": -15.7801, "LONGITUDE": -47.9292, "AZIMUTH": 0.0, "FREQUENCY": "850", "TECH_TIER": "2G"},
            {"STATE": "DF", "SITE_ID": "SITE-01", "CELL_NAME": "5SITE-01B4", "LATITUDE": -15.7801, "LONGITUDE": -47.9292, "AZIMUTH": 120.0, "FREQUENCY": "3500", "TECH_TIER": "5G"},
            {"STATE": "GO", "SITE_ID": "SITE-02", "CELL_NAME": "4SITE-02C9 & <1>", "LATITUDE": -16.6869, "LONGITUDE": -49.2648, "AZIMUTH": 240.0, "FREQUENCY": "1800", "TECH_TIER": "4G"},
        ]
    )

    polys = kml.compute_sector_polygons_vectorized(sectors, num_arc_points=20)
    assert len(polys) == 3
    for ring in polys:
        pts = ring.split()
        # Center start + 21 arc points + Center close = 23 vertices
        assert len(pts) == 23
        assert pts[0] == pts[-1]

    styles = kml.resolve_sector_style_ids(sectors["CELL_NAME"]).tolist()
    assert styles == ["#s1", "#s4", "#sd"]

    out_kml = tmp_path / "out.kml"
    kml.export_hierarchical_kml(sectors, out_kml)
    xml_text = out_kml.read_text(encoding="utf-8")
    assert "&amp;" in xml_text and "&lt;1&gt;" in xml_text

    # Strict XML well-formedness & single DF state folder check
    tree = ET.fromstring(xml_text)
    ns = {"k": "http://www.opengis.net/kml/2.2"}
    top_folders = tree.findall("./k:Document/k:Folder", ns)
    top_names = [f.findtext("k:name", default="", namespaces=ns) for f in top_folders]
    assert top_names == ["DF", "GO"]
