# SELLABLE_HOME_QUEUE Review And Changelog

Date: 2026-05-09

Scope: `SELLABLE_HOME_QUEUE/` in `/Users/steven/PYTHON_MARKETPLACE_MASTER`

Canonical source: `/Users/steven/PYTHON_MARKETPLACE_MASTER/SELLABLE_HOME_QUEUE`

## Executive Summary

`SELLABLE_HOME_QUEUE` **materializes packaging tickets** described in `DOCUMENTATION/HOME_MISSED_PRODUCTS_ANALYSIS.md`: each subfolder is a **checklist + source path** for work that lives under **`~/`** but is outside Tier A / `ORIGINAL_PRODUCTS_v2`. There is **no Python product code** in this tree — only **markdown + HTML** pairs per ticket (`21` files total).

**README drift:** [README.md](/Users/steven/PYTHON_MARKETPLACE_MASTER/SELLABLE_HOME_QUEUE/README.md:1) lists **`08_sora_remover`**, but **that folder is missing** on disk at audit time (directories jump from `07_lite_utilities` to `09_seller_gap_scanner`).

## Top-Level Contents

| Ticket folder | Files | Intent (from README) |
|---------------|------:|----------------------|
| `01_marketmaster_doc_bundle` | 2 | `~/MarketMaster` |
| `02_masterxeo_phased` | 2 | `~/MasterxEo` |
| `03_autotagger` | 2 | `~/AutoTagger` |
| `04_pythons_projects` | 2 | `~/pythons/projects` |
| `05_userscripts_curated` | 2 | `~/userscripts` |
| `06_gallery_variants` | 2 | gallery variants |
| `07_lite_utilities` | 2 | micro-SKUs |
| `09_seller_gap_scanner` | 2 | meta gap scanner |

Root: `README.md`, `TIER_C_WATCHLIST.md`, HTML mirrors, `.DS_Store`.

## Documentation Quality

- README is **high value** for intent, but **index table is stale** vs disk (missing `08_sora_remover` folder or extra row to remove).
- `TIER_C_WATCHLIST` supports tiering narrative.

## Per-Folder Canonical Map (Strict)

| Path | Role | Canonical or derived | Keep / move / merge / archive |
|------|------|----------------------|------------------------------|
| Each `NN_*` folder | **Research / packaging ticket** | derived from home analysis | keep until resolved |
| README | Operator guide | canonical intent, **needs row fix** | update |
| `.DS_Store` | Noise | derived | delete |

## Risks

- Large **`.DS_Store`** at queue root (**~10 KB** listed in `ls -la` context — actually 10244 bytes) suggests Finder churn; remove.
- Tickets reference **paths outside repo**; risk of **stale** paths if home layout moves.

## Recommended Next Actions

1. Fix README: add missing `08_sora_remover` folder **or** remove it from the index table.
2. Add “**last verified**” date per ticket README.
3. When a ticket ships, move artifact to `FINISHED_PRODUCTS/` or `RELEASES/` and **archive** the ticket folder.

## Current Recommendation

**Research / control** and **queue**, not product source; **do not** bulk-list from here without copying code into repo.
