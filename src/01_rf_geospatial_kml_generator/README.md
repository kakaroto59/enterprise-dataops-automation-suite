# Chapter 01 — RF Geospatial Planning & Vectorized KML Generator

Standalone Stage 1 script: reads multi-sheet RNP workbooks (`2G`–`5G`) and outputs Google Earth KML 2.2 files so planning teams can inspect site coordinates, azimuths, and frequency bands visually.

## Why the Legacy VBA Script Broke

Originally, building sector coverage polygons from RNP spreadsheets relied on an Excel macro that broke regularly in three ways:
- Fixed-column copies like `AP2:AP` read wrong fields whenever upstream teams inserted or reordered a column.
- Trailing spaces in state codes (such as `"DF "` vs. `"DF"`) caused hierarchical `<Folder>` breaks to split one state across duplicate folders, while missing site IDs needed cell-name substring fallbacks.
- Translating 3GPP 5G NR codes (`N1`, `N7`, `N40`, `N78`), stripping 2G prefixes (`GSM900`, `DCS1800`), and calculating trigonometric polygon vertices row by row froze Excel on regional exports.

## How the Python Pipeline Solves This

I moved the macro logic into Pandas and NumPy:
- Dynamic column lookup via `HEADER_ALIASES` matches column names case-insensitively and runs `.str.strip()` on keys so trailing whitespace no longer splits folders.
- All 21 sector arc points per cell (beamwidth + frequency-based radius + $\cos(\text{lat})$ meridian convergence scaling) compute in one 2D NumPy broadcast pass.
- Valid XML-escaped KML 2.2 writes out under a 5-level control-break hierarchy (`State > Site > Technology > Frequency > Azimuth > Sector Polygon`).

```mermaid
flowchart TD
    A["Multi-Sheet RNP Workbook<br/>(TIER_1..TIER_4 / 2G..5G)"] --> B["Dynamic Header Resolution<br/>+ Whitespace Stripping"]
    B --> C["Vectorized Normalization<br/>2G Prefix Strip + 5G NR Map"]
    C --> D["2D NumPy Broadcasting<br/>(N x 21 Arc Vertices + cos(lat))"]
    D --> E["5-Level Control-Break Sort<br/>State > Site > Tier > Freq > Azimuth"]
    E --> F["Google Earth KML 2.2<br/>(.kml + Color-Coded Sector Styles)"]
```

## Quickstart

```bash
python data/mock/generate_mock_data.py
python -m src.01_rf_geospatial_kml_generator.kml_generator \
  --input data/mock/rnp_network_plan.xlsx \
  --output-kml data/output/network_sectors.kml
```
