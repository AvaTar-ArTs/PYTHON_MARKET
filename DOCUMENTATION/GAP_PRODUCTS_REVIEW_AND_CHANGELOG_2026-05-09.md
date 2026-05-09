# GAP_PRODUCTS Review And Changelog

Date: 2026-05-09

Scope: `GAP_PRODUCTS/` in `/Users/steven/PYTHON_MARKETPLACE_MASTER`

Canonical source: `/Users/steven/PYTHON_MARKETPLACE_MASTER/GAP_PRODUCTS`

Compared against prior nested variant: not compared (path not requested earlier; optional future diff)

## Executive Summary

`GAP_PRODUCTS` is **intentionally positioned** as **small, shippable utilities** (high search intent, few clean marketplace options). The **root README matches that story** and enumerates **four** product folders. This is one of the **best-aligned** areas of the repo: documentation and tree **agree**.

On disk:

- `54` total files across **four** product folders
- `7` Python files (plus HTML, txt, md, csv, jsonl)
- about `0.13` MB; **4** `.DS_Store` files under this tree (cleanup candidate)

## Top-Level Contents

| Product folder | Files | Role |
|----------------|------:|------|
| `csv_safe_merge` | 15 | CLI CSV merge / dedupe |
| `directory_tree_csv` | 15 | Tree to CSV export |
| `llm_prompt_batch` | 16 | Batch prompts + optional API |
| `media_inventory_manifest` | 4 | Media manifest CSV |

## Documentation Quality

- [README.md](/Users/steven/PYTHON_MARKETPLACE_MASTER/GAP_PRODUCTS/README.md:1): **accurate** intent; links to `DOCUMENTATION/USABLE_VERSUS_CATALOG.md` and niche playbooks.
- No `CATEGORY_MANIFEST.md` here (by design).

## Per-Folder Canonical Map (Strict)

| Path | Role | Canonical or derived | Keep / move / merge / archive |
|------|------|----------------------|------------------------------|
| Each product subfolder | **Refined product** | canonical sellable | keep |
| `README.md` | Positioning | canonical | keep |
| `.DS_Store` | Noise | derived | delete; ignore |

## Risks

- `.DS_Store` sprawl in product trees (minor hygiene issue).

## Recommended Next Actions

1. Remove `.DS_Store` from product folders.
2. Keep **parity** with `PRODUCT_ASSETS/` and `RELEASES/` for each SKU (screenshots + zip).

## Current Recommendation

**Refined products** branch (per repo taxonomy), **high** documentation honesty, **high** listing readiness relative to bulk `01_*` pools.
