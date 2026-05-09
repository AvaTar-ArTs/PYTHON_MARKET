# 06_DATA_ANALYSIS Review And Changelog

Date: 2026-05-09

Scope: `06_DATA_ANALYSIS/` in `/Users/steven/PYTHON_MARKETPLACE_MASTER`

Canonical source: `/Users/steven/PYTHON_MARKETPLACE_MASTER/06_DATA_ANALYSIS`

Compared against prior nested variant: `/Users/steven/diGiTaLdiVe/PYTHON_MARKETPLACE_MASTER/06_DATA_ANALYSIS` (not present here at audit time; no byte diff)

## Executive Summary

`06_DATA_ANALYSIS` is a **capped four-folder** data slice: CSV tooling, cleaners, a small **research** lab, and **`newly_added` staging**. Rollup markdown still describes a **two-subcategory** world (`csv_tools`, `data_cleaners`) and inventory-scale counts that **ignore** `newly_added` and `research` in the README table.

On disk:

- `164` total files (includes `.DS_Store` at category root)
- `153` Python files
- `5` Markdown, `5` HTML at category root
- about `2.95` MB total

Strongest verticals: **`csv_tools`**, **`data_cleaners`**, then curated picks from **`research`**. **`newly_added`** includes large non-product files (for example `topics.py` near **0.55 MB**) and stdlib-like names that need human triage before any listing.

## Top-Level Contents

| Subfolder | Files |
|-----------|------:|
| `csv_tools` | 50 |
| `data_cleaners` | 50 |
| `newly_added` | 50 |
| `research` | 9 |

## Documentation Quality

- [README.md](/Users/steven/PYTHON_MARKETPLACE_MASTER/06_DATA_ANALYSIS/README.md:1): claims `246` scripts / `100` included and **only two** subcategories in the table. On disk there are **four** subfolders and **153** `.py` files.
- [CATEGORY_MANIFEST.md](/Users/steven/PYTHON_MARKETPLACE_MASTER/06_DATA_ANALYSIS/CATEGORY_MANIFEST.md:1): claims `267` scripts and two subcategories only; same mismatch.

## Subfolder Review

- **`csv_tools`**: primary marketplace story for “data ops” buyers; verify each script’s scope (merge, validate, transform).
- **`data_cleaners`**: pairs naturally with CSV tools for packaged “data hygiene” SKUs.
- **`research`**: small experimental or claim-extraction style set (`api.py`, `ClaimExtractorAlchemist.py`, README sidecars); treat as **R&D** until promoted.
- **`newly_added`**: staging; contains oversized or ambiguously named modules; **not listing-ready** in bulk.

## Per-Folder Canonical Map (Strict)

| Path | Role | Canonical or derived | Keep / move / merge / archive |
|------|------|----------------------|------------------------------|
| `csv_tools/` | Source inventory | canonical | keep |
| `data_cleaners/` | Source inventory | canonical | keep |
| `research/` | R&D / prototypes | canonical | keep; gate listings |
| `newly_added/` | Intake | derived | drain |
| Rollup `README` / `CATEGORY_MANIFEST` | Claims | derived stale | rewrite |

## Risks

- Rollup docs understate scope and omit folders.
- `newly_added` may shadow real category quality signals.
- `.DS_Store` at root.

## Recommended Next Actions

1. Regenerate README and manifest from a recursive scan including **all four** children.
2. Move or reclassify **`newly_added`** after review; split obvious non-data scripts out.
3. Package **`csv_tools` + `data_cleaners`** as the first buyer-facing bundles.

## Current Recommendation

**Source inventory** with a credible data-ops core; **medium** structural cleanliness; **low** rollup-doc accuracy.
