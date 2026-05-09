# python-marketplace-inventory Review And Changelog

Date: 2026-05-09

Scope: `python-marketplace-inventory/` in `/Users/steven/PYTHON_MARKETPLACE_MASTER`

Canonical source: `/Users/steven/PYTHON_MARKETPLACE_MASTER/python-marketplace-inventory`

## Executive Summary

`python-marketplace-inventory/` is the **operational engine room** for building and maintaining the marketplace corpus: **45** Python scripts at root (plus **`ITERM2_EXTRACTED/`** with **3** files), surrounded by **dozens of CSV and markdown/html report pairs** from historical scans. Total size about **`107.65` MB**, overwhelmingly **CSV exports** (for example **`COMPREHENSIVE_CONTENT_SCAN.csv`** and **`DISCOVERED_CONTENT.csv`** each ~**20.3** MB).

This is **`control / research`**, not buyer-facing product code.

## Top-Level Contents

- **Scripts**: inventory rebuilds, duplicate analysis, merge planning, `marketplace_sell_automation.py`, verification helpers, and many `create_*` / `rebuild_*` utilities.
- **Data**: `marketplace_inventory*.csv`, `DUPLICATES_*.csv`, `SCRIPT_ANALYSIS_REPORT.csv`, `MERGE_PLAN.json`, and dated `*_OLD_20260410_*` legacy copies.
- **Docs**: paired `.md` / `.md.html` for nearly every major analysis output.
- **Shell**: `search_iterm2_valuable.sh`, `split_iterm2_log.sh`

## Documentation Quality

- Self-documenting via long-form markdown reports; **high** for operators, **noise** for end buyers.

## Per-Folder Canonical Map (Strict)

| Path | Role | Canonical or derived | Keep / move / merge / archive |
|------|------|----------------------|------------------------------|
| `*.py` | Control scripts | **canonical** repo tooling | keep |
| Large `*.csv` | Scan outputs | **derived** | keep but consider LFS / archive |
| `*.md` + `.html` | Reports | derived | keep or prune old pairs |
| `ITERM2_EXTRACTED/` | Extracted subset | derived | keep until merged |
| `.DS_Store` | Noise | derived | delete |

## Risks

- **Disk footprint** from duplicate CSV generations (`OLD_*` copies).
- Scripts may encode **absolute paths** from Steven’s machine — scrub before sharing repo publicly.

## Recommended Next Actions

1. One **`README.md`** at folder root listing: primary entry scripts, safe order to run, destructive vs read-only tools.
2. Compress or move **multi‑tens‑of‑MB** CSVs to `archive/` with manifest.
3. Wire key flows to **`tools/`** if you want a thinner “productized” operator surface.

## Current Recommendation

**Control systems** — **canonical** for automation logic, **derived-heavy** for data artifacts; essential for **maintaining** the marketplace master, not for **selling** as-is SKUs.
