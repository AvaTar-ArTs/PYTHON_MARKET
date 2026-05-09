# RELEASES Review And Changelog

Date: 2026-05-09

Scope: `RELEASES/` in `/Users/steven/PYTHON_MARKETPLACE_MASTER`

Canonical source: `/Users/steven/PYTHON_MARKETPLACE_MASTER/RELEASES`

## Executive Summary

`RELEASES` holds **export-ready per-product ZIPs** plus **HTML index** and **markdown/html** pairs, organized under **`GAP_PRODUCTS`**, **`UNIQUE_PRODUCTS`**, **`ORIGINAL_PRODUCTS_v1`**, and **`ORIGINAL_PRODUCTS_v2`**. It is the **`releases`** layer for the **refined product** lines — parallel to zips under `SELLABLE_PRODUCTS/` but **explicitly product-line grouped**.

On disk:

- `108` total files
- `26` ZIP, `27` Markdown, `54` HTML
- about `0.41` MB (zips are small individual exports here)
- **1** `.DS_Store`

## Top-Level Contents

| Subfolder | Files |
|-----------|------:|
| `GAP_PRODUCTS` | 12 |
| `UNIQUE_PRODUCTS` | 12 |
| `ORIGINAL_PRODUCTS_v1` | 40 |
| `ORIGINAL_PRODUCTS_v2` | 40 |

Root: [README.md](/Users/steven/PYTHON_MARKETPLACE_MASTER/RELEASES/README.md:1), `RELEASE_INDEX.html`, HTML mirror.

## Documentation Quality

- README is minimal and **accurate** (export-ready bundles).

## Per-Folder Canonical Map (Strict)

| Path | Role | Canonical or derived | Keep / move / merge / archive |
|------|------|----------------------|------------------------------|
| `**/*.zip` | Shippable export | **derived** from product folders | keep; version |
| `RELEASE_INDEX.html` | Human index | derived | keep updated |
| Sidecar md/html | Listing copy | derived | keep |
| `.DS_Store` | Noise | derived | delete |

## Risks

- **Multiple zip homes** (`RELEASES/`, `SELLABLE_PRODUCTS/dist/`, `AUTO_LISTINGS/PACKAGES/`) — risk of **version skew**.

## Recommended Next Actions

1. Add checksum or manifest row per zip in `RELEASE_INDEX.html` or JSON.
2. Single **“gold”** rule: e.g. **consumer downloads** always from `RELEASES/` only.

## Current Recommendation

**Releases / derived**; **high** clarity; needs **governance** with other zip locations.
