# Chapter 05 — Atomic Multi-Sector Compliance Auditor

> **Role in the Operational Belt:** **Stage 5 (Regulatory Formalization Gate)** — Runs standalone on compliance spreadsheets (and sits right after technical frequency checks in the end-to-end process), certifying which stations are ready for formal documentation and alerting on regressions.

---

## The Real-World Pain & Development Journey

Regulatory teams needed to identify which stations met every prerequisite for formal submission while flagging previously certified sites that had slipped back out of compliance. Doing this manually in Excel created **two severe audit bugs**:

1. **Duplicate Column Header Collisions (`OBSERVATION`):** Operational exports included two completely different columns sharing the exact same header text — official engineering notes at Column F (`index 5`) and trailing metadata notes later in the sheet — breaking standard DataFrame lookups and overwriting notes.
2. **Multi-Sector Station Integrity Violations:** Stations consist of multiple sectors. Promoting one passing sector while a sibling sector on the same `SITE_ID` remained in an invalid rollout stage caused immediate regulatory rejections.

### Engineering Resolution
- Implemented **positional header disambiguation** (`resolve_duplicate_headers`), preserving canonical Column F (`index 5`) while renaming trailing duplicates unambiguously.
- Replaced row-wise `.apply(axis=1)` logic with vectorized category normalization, `.between()` rollout stage boundaries (`New [18..22]` vs. `Reuse [7..16]`), and **atomic transactional rollups** (`groupby('SITE_ID')['ROW_COMPLIANT'].transform('all')`) outputting two actionable queues: `PROMOTE_TO_CERTIFIED` and `AUDIT_REGRESSION_ALERT`.

```mermaid
flowchart TD
    A["Raw Compliance Workbook<br/>(Row 2 Headers + Duplicate OBSERVATION)"] --> B["Positional Header Disambiguation<br/>Retain Index 5 -> OBSERVATION"]
    B --> C["Vectorized Baseline Filter<br/>SI_STATUS='OK' & ROLLOUT_STATUS='OK'"]
    C --> D["Vectorized Stage Bounds Check<br/>New: [18..22] | Reuse: [7..16]"]
    D --> E["Atomic Site Rollup<br/>groupby('SITE_ID')['ROW_COMPLIANT'].transform('all')"]
    E --> F{"Audit Classification"}
    F -->|"PENDING + 100% Site Approved"| G["PROMOTE_TO_CERTIFIED"]
    F -->|"CERTIFIED + Any Sector Failed"| H["AUDIT_REGRESSION_ALERT"]
```

---

## Standalone CLI Quickstart

```bash
python data/mock/generate_mock_data.py
python -m src.05_atomic_compliance_auditor.auditor \
  --input data/mock/compliance_audit_workbook.xlsx \
  --output data/output/compliance_audit_report.xlsx \
  --sheet COMPLIANCE_BASE \
  --header-row 1
```
