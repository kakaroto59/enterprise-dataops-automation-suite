"""Chapter 01: RF Geospatial Planning & Vectorized KML Sector Generator."""

from .kml_generator import (
    NR_BAND_MAP,
    TECH_TIER_LABELS,
    compute_sector_polygons_vectorized,
    escape_kml_text,
    export_hierarchical_kml,
    normalize_rnp_tier_sheet,
    resolve_sector_style_ids,
    run_kml_pipeline,
)

__all__ = [
    "NR_BAND_MAP",
    "TECH_TIER_LABELS",
    "escape_kml_text",
    "normalize_rnp_tier_sheet",
    "compute_sector_polygons_vectorized",
    "resolve_sector_style_ids",
    "export_hierarchical_kml",
    "run_kml_pipeline",
]
