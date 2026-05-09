# PRODUCT_ASSETS Review And Changelog

Date: 2026-05-09

Scope: `PRODUCT_ASSETS/` in `/Users/steven/PYTHON_MARKETPLACE_MASTER`

Canonical source: `/Users/steven/PYTHON_MARKETPLACE_MASTER/PRODUCT_ASSETS`

## Executive Summary

`PRODUCT_ASSETS` is **visual and listing support** for sellable SKUs: **PNG** screenshots, paired **markdown + HTML**, **TSV** and **log** artifacts under mirrored product roots, plus **`_thumbnails/`**. There is **no Python** here — this is **`assets / derived`** for marketplace pages.

On disk:

- `159` total files
- `52` PNG, `27` Markdown, `27` HTML, `26` TSV, `26` log
- about **`20.35` MB** (images dominate)
- **1** `.DS_Store`

## Top-Level Contents

| Subfolder | Files | Role |
|-----------|------:|------|
| `GAP_PRODUCTS` | 15 | Assets for gap SKUs |
| `UNIQUE_PRODUCTS` | 15 | Assets for unique SKUs |
| `ORIGINAL_PRODUCTS_v1` | 50 | v1 product screenshots |
| `ORIGINAL_PRODUCTS_v2` | 50 | v2 product screenshots |
| `_thumbnails` | 26 | Thumbnail cache |

Root [README.md](/Users/steven/PYTHON_MARKETPLACE_MASTER/PRODUCT_ASSETS/README.md:1) is short and accurate: screenshots, thumbnails, banners.

## Documentation Quality

- Root README **matches** purpose — **good**.

## Per-Folder Canonical Map (Strict)

| Path | Role | Canonical or derived | Keep / move / merge / archive |
|------|------|----------------------|------------------------------|
| `GAP_PRODUCTS/.../*.png` | Marketing visuals | **derived** from products | keep |
| `UNIQUE_PRODUCTS/.../*.png` | Marketing visuals | derived | keep |
| `ORIGINAL_PRODUCTS_v*/**/*.png` | Marketing visuals | derived | keep |
| `*.tsv`, `*.log` | Pipeline logs / metadata | derived | keep or prune by policy |
| `_thumbnails/` | Generated thumbs | derived | keep; regen if needed |
| `.DS_Store` | Noise | derived | delete |

## Risks

- **Regeneration drift**: UI changes in Python products without updating PNGs mislead buyers.
- TSV/log files may be **transient**; confirm whether they should live in git or in a build artifact store.

## Recommended Next Actions

1. Define naming convention: **one hero PNG per SKU** + optional gallery.
2. Automate screenshot refresh from `tools/` if feasible.
3. Move long-term logs to `reports/` during root cleanup if desired.

## Current Recommendation

**Assets / derived**; essential for **listing quality**; keep **tightly coupled** to `GAP_PRODUCTS`, `UNIQUE_PRODUCTS`, and `ORIGINAL_PRODUCTS_*`.
