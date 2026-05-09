# SELLABLE_PRODUCTS Review And Changelog

Date: 2026-05-09

Scope: `SELLABLE_PRODUCTS/` in `/Users/steven/PYTHON_MARKETPLACE_MASTER`

Canonical source: `/Users/steven/PYTHON_MARKETPLACE_MASTER/SELLABLE_PRODUCTS`

## Executive Summary

`SELLABLE_PRODUCTS` is a **small channel-oriented release tree**: **seven** category-named folders, each holding a **`dist/*.zip`** deliverable (no loose Python at category root). Total **`8`** files including `.DS_Store`; total size about **`5.3` MB** dominated by zips.

This is **`releases` / refined output** in the same family as `RELEASES/`, but organized by **numeric theme** (`02-social-media-automation` … `08-nm-music-catalog`).

## Top-Level Contents

| Folder | Files | Largest artifact (approx.) |
|--------|------:|-----------------------------|
| `02-social-media-automation` | 1 zip | small |
| `03-media-processing` | 1 zip | ~0.68 MB |
| `04-file-management` | 1 zip | **~2.98 MB** |
| `05-seo-marketing` | 1 zip | ~0.93 MB |
| `06-mcp-platform` | 1 zip | ~0.12 MB |
| `07-code-quality` | 1 zip | ~0.46 MB |
| `08-nm-music-catalog` | 1 zip | ~0.08 MB |

Note: numbering starts at **02** (no `01` folder on disk at audit time).

## Documentation Quality

- No root README in scan; folder names carry meaning — add **`README.md`** describing relationship to `FINISHED_PRODUCTS/` and `RELEASES/`.

## Per-Folder Canonical Map (Strict)

| Path | Role | Canonical or derived | Keep / move / merge / archive |
|------|------|----------------------|------------------------------|
| `*/dist/*.zip` | **Shippable bundle** | derived from curation | keep; version with dates |
| `.DS_Store` | Noise | derived | delete |

## Risks

- **Parallel release surfaces** (`SELLABLE_PRODUCTS`, `RELEASES`, `FINISHED_PRODUCTS`) can **diverge** without a single “gold” pointer per SKU.

## Recommended Next Actions

1. Add root README + table mapping **SKU → zip → source folder**.
2. Deduplicate against `RELEASES/` if the same product is zipped twice.

## Current Recommendation

**Releases / refined**; **high** shipping readiness at small scale; needs **governance** to avoid duplicate truth.
