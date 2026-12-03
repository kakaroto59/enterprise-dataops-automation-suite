# Chapter 05 — Atomic Multi-Sector Compliance Auditor

Standalone compliance audit for rollout trackers. Flags both pending stations ready for certification and already-certified stations that slipped out of compliance.

## Two Audit Bugs Fixed

Compliance sheets needed to separate ready sites from regressions, and doing this manually in Excel hit two bugs:

- Exports carried two unrelated columns both named `OBSERVATION`: engineering notes sat at Column `F` (`index 5`), while trailing metadata used the same name later in the sheet. Default DataFrame imports collided on those duplicate names and overwrote notes.
- Each station spans multiple sectors. Promoting one compliant sector while another sector on the same `SITE_ID` sat in an invalid rollout stage triggered regulatory rejections.

## Positional Headers & Site-Level Rollup

`resolve_duplicate_headers` keeps Column `F` (`index 5`) as canonical `OBSERVATION` and renames later duplicates by position. Row-level `.apply(axis=1)` checks were replaced by `.between()` rollout stage boundaries (`New [18..22]` vs. `Reuse [7..16]`) paired with `groupby('SITE_ID')['ROW_COMPLIANT'].transform('all')`. That enforces an all-or-nothing rule per site before writing `PROMOTE_TO_CERTIFIED` and `AUDIT_REGRESSION_ALERT`.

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

## Quickstart

```bash
python data/mock/generate_mock_data.py
python -m src.05_atomic_compliance_auditor.auditor \
  --input data/mock/compliance_audit_workbook.xlsx \
  --output data/output/compliance_audit_report.xlsx \
  --sheet COMPLIANCE_BASE \
  --header-row 1
```
