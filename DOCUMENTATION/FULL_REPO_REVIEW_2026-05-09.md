# Full repository review

Date: 2026-05-09  
Scope: `/Users/steven/PYTHON_MARKETPLACE_MASTER` — **entire tree** (marketplace core plus adjacent ecosystems committed under the same root).

This document **synthesizes** folder-level audits, hygiene previews, inventories, and fresh repo-wide metrics. Per-folder detail remains in the linked changelogs below.

---

## Executive summary

**What this repo is**

A **canonical home** for a Python marketplace operation: eight **numbered source pools** (`01_*` … `08_*`), **refined product** lines (`GAP_PRODUCTS`, `UNIQUE_PRODUCTS`, `ORIGINAL_PRODUCTS_v1/v2`, `FINISHED_PRODUCTS`), **listing and release** artifacts, heavy **inventory tooling** (`python-marketplace-inventory/`, root CSVs), and **operator automation** (`tools/`, `tests/`). The same root also holds **large non-marketplace trees** (for example `.claude/`, `notion-test/`, `clean/`, `SupremePowers/`) that dominate raw file count and disk size.

**Overall health**

| Dimension | Assessment |
|-----------|------------|
| Commercial raw material | **Strong** in `01_*` pools and refined product folders |
| Structural honesty | **Weak**: many README / manifest rollups describe **corpus-scale** counts that do not match **on-disk capped** slices under several categories |
| Hygiene | **Mixed**: `.DS_Store` noise, **~253 MB** in large `get-pip` / bootstrap-style `.py` duplicates across the tree, **~198 MB** of loose root files |
| Operator tooling | **Strong** inventory scripts; **tests** partially red (see CI) |
| Documentation trail | **Strong** for 2026-05-09 folder passes and path conventions |

**Top three priorities**

1. **Truth layer**: align root `README.md` and per-category rollups with **measured** reality (or label them explicitly as “full corpus rollup” vs “this directory”).  
2. **Hygiene**: purge bootstrap blobs, `.DS_Store`, and tier root CSV exports into `DOCUMENTATION/exports/` (see [CLEANUP_PREVIEW_2026-05-09.md](CLEANUP_PREVIEW_2026-05-09.md)).  
3. **Boundary**: decide whether mega-trees (`.claude`, `notion-test`, `clean`, etc.) stay in-repo, move to submodule, or `.gitignore` — they distort “marketplace” narrative and backups.

---

## Repo-wide metrics (scan snapshot)

Walk excludes `.git` and prunes `__pycache__` during traversal.

| Metric | Value |
|--------|------:|
| Total files | **19,748** |
| `.py` | **6,264** |
| `.md` | **2,697** |
| `.html` | **1,491** |
| `.csv` | **180** |
| `.json` | **3,219** |
| `.DS_Store` files | **70** |
| Root-level loose files | **155** (~**198 MB**, see [ROOT_FILES_REVIEW_2026-05-09.md](ROOT_FILES_REVIEW_2026-05-09.md)) |
| Root-level `.py` scripts | **36** |
| Large bootstrap-like `.py` (>500 KB, name contains `get-pip` / `pip-installer-bootstrap`) | **102 files**, ~**253 MB** |

**Largest top-level directories by approximate total size** (not exhaustive of all dirs):

| Top-level | ~Files | ~MB | Role (high level) |
|-----------|-------:|----:|---------------------|
| `notion-test` | 5,569 | 203 | Heavy subtree |
| `clean` | 2,571 | 167 | Heavy subtree |
| `.claude` | 4,033 | 271 | IDE/agent config mirror |
| `python-marketplace-inventory` | 117 | 108 | Control + CSV outputs |
| `review` | 20 | 75 | Forensic CSV exports |
| `01_AI_LLM_TOOLS` | 986 | 56 | Source pool |
| `05_WEB_DEVELOPMENT` | 550 | 32 | Source pool |
| `08_UTILITIES_SCRIPTS` | 105 | 28 | Source pool |
| `PRODUCT_ASSETS` | 159 | 20 | Listing visuals |
| `03_MEDIA_PROCESSING` | 337 | 15 | Source pool |

The eight pools remain **high-signal** for selling work; they are **not** the majority of bytes when the whole repo is counted.

---

## Canonical structure (how to think about layers)

| Layer | Paths | Role |
|-------|--------|------|
| **Source inventory** | `01_*` … `08_*` | Bulk scripts; extract SKUs from here |
| **Refined products** | `GAP_PRODUCTS/`, `UNIQUE_PRODUCTS/`, `ORIGINAL_PRODUCTS_v1/`, `ORIGINAL_PRODUCTS_v2/` | Packaged buyer-ready folders |
| **Finished mirror** | `FINISHED_PRODUCTS/` | Curated exports per category + quarantine subtree |
| **Releases** | `RELEASES/`, `SELLABLE_PRODUCTS/*/dist/` | Zips |
| **Listings (derived)** | `AUTO_LISTINGS/`, `SEO_OPTIMIZED_LISTINGS/` | JSON (+ small zip samples) |
| **Assets** | `PRODUCT_ASSETS/` | Screenshots, thumbnails |
| **Queue / research** | `SELLABLE_HOME_QUEUE/` | Packaging tickets for `~/` sources |
| **Control** | `DOCUMENTATION/`, `python-marketplace-inventory/`, `review/`, `tools/`, `tests/` | Truth, scans, automation |
| **Adjacent ecosystems** | `.claude/`, `notion-test/`, `clean/`, `SupremePowers/`, `fabric-prompt-toolkit/`, … | Not marketplace SKUs unless you explicitly sell them |

---

## Category pools (`01`–`08`) — cross-cutting findings

Detailed pass: individual `*_REVIEW_AND_CHANGELOG_2026-05-09.md` files and [CATEGORY_POOLS_INVENTORY_SUMMARY_2026-05-09.md](CATEGORY_POOLS_INVENTORY_SUMMARY_2026-05-09.md).

**Cross-cutting themes**

- **`newly_added`** appears in almost every pool → **staging**, not a buyer-facing category.  
- **Duplicate families**: `_1`, `_2`, `__dupN`, mirrored `README_*.md` + `.html`.  
- **Bootstrap pollution**: multi‑MB `get-pip`-style files scattered across pools (especially `08`, `05`, `03`, `01`).  
- **Documentation drift**: several pools’ `README.md` / `CATEGORY_MANIFEST.md` claim **thousands** of scripts or omit entire subfolders (`newly_added`, `research`, extra dirs in `05`, etc.) while on-disk slices are **capped** or **restructured**.

**Pool-specific reminders** (see dedicated docs for evidence)

- **04 BUSINESS**: tiny “core” plus dominated by `newly_added`; rollup docs omit it.  
- **05 WEB**: `python_module` is a **mega-depot** crossing music, scrapers, ML conversion — name vs contents mismatch.  
- **06–08**: rollup tables systematically **undercount** or **overcount** vs disk unless regenerated.

---

## Product branches and pipeline

| Area | Verdict | Doc |
|------|---------|-----|
| `GAP_PRODUCTS` / `UNIQUE_PRODUCTS` | **Aligned** README ↔ tree; best listing hygiene | linked reviews |
| `ORIGINAL_PRODUCTS_v1` | Strong packaging; **many** `.DS_Store` | review doc |
| `ORIGINAL_PRODUCTS_v2` | Parallel SKUs; JSON/CSV per folder | review doc |
| `FINISHED_PRODUCTS` | Good layout; `_QUARANTINE_*` must stay non-buyer | review doc |
| `AUTO_LISTINGS` | Pure derived JSON (+ zips) | review doc |
| `SEO_OPTIMIZED_LISTINGS` | Channel-split JSON | review doc |
| `SELLABLE_HOME_QUEUE` | Useful tickets; README **`08_sora_remover`** vs missing folder — fix | review doc |
| `SELLABLE_PRODUCTS` | Channel zips; coordinate with `RELEASES/` | review doc |

**Risk**: multiple **zip homes** without a single “gold” download rule — address with a short policy doc when you execute cleanup.

---

## Control systems

| Component | Notes |
|-----------|--------|
| `tools/` | Six focused scripts; paired tests for most flows |
| `tests/` | **35 passed, 5 failed** (marketplace input contract, pytest collection mode, scan outputs contract) — treat as **known debt** until fixed |
| `python-marketplace-inventory/` | Engine room; **~108 MB** of CSV-heavy outputs |
| `review/` | **~75 MB** `functions.csv` — personal-machine forensic data; redact if sharing |

---

## Root `README.md` vs reality

Root [README.md](/Users/steven/PYTHON_MARKETPLACE_MASTER/README.md) presents:

- **9,816** scripts and a directory diagram listing **subfolders that do not exist** on disk for several categories (for example `tiktok_automation`, `twitter_automation`, `crm_systems` as shown in the README tree).

**Verdict**: the README reads like a **marketing rollup** or **legacy inventory projection**, not an accurate map of the **current** tree. Refresh it using [ROOT_FILES_INVENTORY_2026-05-09.csv](ROOT_FILES_INVENTORY_2026-05-09.csv), [CATEGORY_POOLS_INVENTORY_2026-05-09.csv](CATEGORY_POOLS_INVENTORY_2026-05-09.csv), and [PYTHON_MARKETPLACE_MASTER_REPO_OUTLINE_CLEAN.md](PYTHON_MARKETPLACE_MASTER_REPO_OUTLINE_CLEAN.md) (if kept current).

---

## Related repository: `my-supremepowers`

Inventory (discover-all-top-level mode) lives **inside that repo**:

- `/Users/steven/my-supremepowers/docs/MY_SUPREMEPOWERS_INVENTORY_2026-05-09.csv`  
- `/Users/steven/my-supremepowers/docs/MY_SUPREMEPOWERS_INVENTORY_SUMMARY_2026-05-09.md`  

Regenerate from marketplace repo:

`python3 tools/inventory_category_pools.py --master /Users/steven/my-supremepowers --discover-pools --date YYYY-MM-DD`

---

## Conventions already adopted

- **[PATH_LIST_FORMAT_CONVENTION.md](PATH_LIST_FORMAT_CONVENTION.md)** — avoid giant absolute JSON arrays; relative paths + grouped listings.  
- **`tools/format_path_list.py`** — normalize pasted path blobs.  
- **`tools/inventory_category_pools.py`** — CSV + summary for eight pools or `--discover-pools` for any `--master`.

---

## Folder-by-folder audit index (2026-05-09)

**Pools**

- [01_AI_LLM_TOOLS_REVIEW_AND_CHANGELOG_2026-05-09.md](01_AI_LLM_TOOLS_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [02_AUTOMATION_BOTS_REVIEW_AND_CHANGELOG_2026-05-09.md](02_AUTOMATION_BOTS_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [03_MEDIA_PROCESSING_REVIEW_AND_CHANGELOG_2026-05-09.md](03_MEDIA_PROCESSING_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [04_BUSINESS_TOOLS_REVIEW_AND_CHANGELOG_2026-05-09.md](04_BUSINESS_TOOLS_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [05_WEB_DEVELOPMENT_REVIEW_AND_CHANGELOG_2026-05-09.md](05_WEB_DEVELOPMENT_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [06_DATA_ANALYSIS_REVIEW_AND_CHANGELOG_2026-05-09.md](06_DATA_ANALYSIS_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [07_MARKETING_SEO_REVIEW_AND_CHANGELOG_2026-05-09.md](07_MARKETING_SEO_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [08_UTILITIES_SCRIPTS_REVIEW_AND_CHANGELOG_2026-05-09.md](08_UTILITIES_SCRIPTS_REVIEW_AND_CHANGELOG_2026-05-09.md)  

**Products & pipeline**

- [GAP_PRODUCTS_REVIEW_AND_CHANGELOG_2026-05-09.md](GAP_PRODUCTS_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [UNIQUE_PRODUCTS_REVIEW_AND_CHANGELOG_2026-05-09.md](UNIQUE_PRODUCTS_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [ORIGINAL_PRODUCTS_v1_REVIEW_AND_CHANGELOG_2026-05-09.md](ORIGINAL_PRODUCTS_v1_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [ORIGINAL_PRODUCTS_v2_REVIEW_AND_CHANGELOG_2026-05-09.md](ORIGINAL_PRODUCTS_v2_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [FINISHED_PRODUCTS_REVIEW_AND_CHANGELOG_2026-05-09.md](FINISHED_PRODUCTS_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [AUTO_LISTINGS_REVIEW_AND_CHANGELOG_2026-05-09.md](AUTO_LISTINGS_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [SEO_OPTIMIZED_LISTINGS_REVIEW_AND_CHANGELOG_2026-05-09.md](SEO_OPTIMIZED_LISTINGS_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [SELLABLE_HOME_QUEUE_REVIEW_AND_CHANGELOG_2026-05-09.md](SELLABLE_HOME_QUEUE_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [SELLABLE_PRODUCTS_REVIEW_AND_CHANGELOG_2026-05-09.md](SELLABLE_PRODUCTS_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [PRODUCT_ASSETS_REVIEW_AND_CHANGELOG_2026-05-09.md](PRODUCT_ASSETS_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [RELEASES_REVIEW_AND_CHANGELOG_2026-05-09.md](RELEASES_REVIEW_AND_CHANGELOG_2026-05-09.md)  

**Control & meta**

- [DOCUMENTATION_REVIEW_AND_CHANGELOG_2026-05-09.md](DOCUMENTATION_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [python-marketplace-inventory_REVIEW_AND_CHANGELOG_2026-05-09.md](python-marketplace-inventory_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [review_REVIEW_AND_CHANGELOG_2026-05-09.md](review_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [tools_REVIEW_AND_CHANGELOG_2026-05-09.md](tools_REVIEW_AND_CHANGELOG_2026-05-09.md)  
- [tests_REVIEW_AND_CHANGELOG_2026-05-09.md](tests_REVIEW_AND_CHANGELOG_2026-05-09.md)  

**Cross-cutting**

- [CLEANUP_PREVIEW_2026-05-09.md](CLEANUP_PREVIEW_2026-05-09.md)  
- [ROOT_FILES_REVIEW_2026-05-09.md](ROOT_FILES_REVIEW_2026-05-09.md)  
- [CHANGELOG_INDEX.md](CHANGELOG_INDEX.md)  

---

## Recommended roadmap (ordered)

1. **README + manifests**: regenerate category README / manifest tables from disk or from a single `MASTER_INVENTORY.csv` pipeline; fix root README tree.  
2. **Bootstrap + `.DS_Store`**: reclaim **~250 MB** + git noise ([CLEANUP_PREVIEW](CLEANUP_PREVIEW_2026-05-09.md)).  
3. **Root CSV tier**: move multi‑MB exports off root ([ROOT_FILES_REVIEW](ROOT_FILES_REVIEW_2026-05-09.md)).  
4. **Tests**: repair five failing contract tests or adjust fixtures so CI reflects intentional contracts.  
5. **Mega-tree policy**: submodule, ignore, or document `.claude`, `notion-test`, `clean`, etc.  
6. **Release policy**: one canonical zip surface per SKU.  
7. **Drain `newly_added`**: across pools, reclassify into semantic folders before listing.

---

## Changelog (this document)

- **Added:** `DOCUMENTATION/FULL_REPO_REVIEW_2026-05-09.md` — whole-repo synthesis, metrics, risks, roadmap, and audit index.
