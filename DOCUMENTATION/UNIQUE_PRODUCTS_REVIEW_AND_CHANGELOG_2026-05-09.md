# UNIQUE_PRODUCTS Review And Changelog

Date: 2026-05-09

Scope: `UNIQUE_PRODUCTS/` in `/Users/steven/PYTHON_MARKETPLACE_MASTER`

Canonical source: `/Users/steven/PYTHON_MARKETPLACE_MASTER/UNIQUE_PRODUCTS`

## Executive Summary

`UNIQUE_PRODUCTS` mirrors the **`GAP_PRODUCTS`** pattern: **three** advanced, tightly positioned utilities with clear buyer angles (token budget, CSV schema drift, import vs requirements audit). Root README **matches** the on-disk layout.

On disk:

- `48` total files
- `7` Python files (plus md, html, txt, csv)
- about `0.13` MB
- **4** `.DS_Store` files in tree (cleanup candidate)

## Top-Level Contents

| Product folder | Files | Angle |
|----------------|------:|-------|
| `csv_schema_diff` | 16 | Column / schema drift between CSVs |
| `import_requirements_audit` | 15 | Package import hygiene for zip sellers |
| `token_budget_estimator` | 14 | Token / cost estimation before runs |

## Documentation Quality

- README is **coherent** and cross-links `USABLE_VERSUS_CATALOG.md`.
- Product pages and requirements live per folder (pattern consistent with GAP).

## Per-Folder Canonical Map (Strict)

| Path | Role | Canonical or derived | Keep / move / merge / archive |
|------|------|----------------------|------------------------------|
| Each product subfolder | **Refined product** | canonical | keep |
| Root README | Positioning | canonical | keep |
| `.DS_Store` | Noise | derived | delete |

## Risks

- Same minor `.DS_Store` hygiene as `GAP_PRODUCTS`.

## Recommended Next Actions

1. Align release zip naming with `RELEASES/UNIQUE_PRODUCTS/` entries.
2. Ensure `PRODUCT_ASSETS/UNIQUE_PRODUCTS/` screenshots stay in sync after UI changes.

## Current Recommendation

**Refined products**; **high** structural and doc alignment; strong **SKU differentiation** from `GAP_PRODUCTS`.
