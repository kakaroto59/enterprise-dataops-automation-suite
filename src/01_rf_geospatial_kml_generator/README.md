# Chapter 01 — RF Geospatial Planning & Vectorized KML Generator

> **Role in the Operational Belt:** **Stage 1 (Planning & Physical Visualization)** — Runs completely standalone whenever new Radio Network Plan (RNP) exports arrive, verifying tower coordinates, azimuths, and frequency bands visually in Google Earth Pro before downstream spectrum inventory and rollout validation begin.

---

## The Real-World Pain & Development Journey

This was the starting point of the automation belt. Originally, generating antenna sector coverage polygons from multi-sheet RNP spreadsheets (`2G`, `3G`, `4G`, `5G`) relied on a legacy Excel VBA script that suffered from **three recurring production failures**:

1. **Silent Layout Fragility (Hardcoded Columns):** Copying fixed cell coordinates (like `AP2:AP`) broke silently whenever planning teams inserted or reordered a column.
2. **Duplicate Geographic Folders:** Trailing whitespace in state codes (e.g., `"DF "` vs. `"DF"`) caused hierarchical `<Folder>` control breaks to split a single region across multiple duplicate folders, while missing site keys required cell-name substring fallbacks.
3. **Slow VBA Loop Over Coordinates & 5G Bands:** Translating 3GPP 5G NR codes (`N1`, `N7`, `N40`, `N78`), stripping 2G cell prefixes (`GSM900`, `DCS1800`), and calculating trigonometric sector arcs row-by-row froze Excel on large regional exports.

### Engineering Resolution
- Replaced positional VBA copies with **dynamic header resolution** in Pandas (`HEADER_ALIASES`), normalizing column names case-insensitively and applying strict `.str.strip()` across all keys.
- Migrated 21-point trigonometric sector polygon math (azimuth beamwidth + frequency-dependent radius + $\cos(\text{lat})$ meridian convergence compensation) into **2D NumPy broadcasting**.
- Exported valid, XML-escaped **KML 2.2** with a deterministic **5-level hierarchy**: `State > Site (Center Point) > Technology > Frequency > Azimuth > Sector Polygon`.

```mermaid
flowchart TD
    A["Multi-Sheet RNP Workbook<br/>(TIER_1..TIER_4 / 2G..5G)"] --> B["Dynamic Header Resolution<br/>+ Whitespace Stripping"]
    B --> C["Vectorized Normalization<br/>2G Prefix Strip + 5G NR Map"]
    C --> D["2D NumPy Broadcasting<br/>(N x 21 Arc Vertices + cos(lat))"]
    D --> E["5-Level Control-Break Sort<br/>State > Site > Tier > Freq > Azimuth"]
    E --> F["Google Earth KML 2.2<br/>(.kml + Color-Coded Sector Styles)"]
```

---

## Standalone CLI Quickstart

```bash
python data/mock/generate_mock_data.py
python -m src.01_rf_geospatial_kml_generator.kml_generator \
  --input data/mock/rnp_network_plan.xlsx \
  --output-kml data/output/network_sectors.kml
```
