# Changelog Index

This folder contains point-in-time change records for major repo maintenance work, especially when the repo structure, product surface, or operational scripts are adjusted.

## 2026-05-09

- [FULL_REPO_REVIEW_2026-05-09.md](FULL_REPO_REVIEW_2026-05-09.md) — **whole-repo synthesis**: metrics, layer map, cross-cutting findings, README truth gap, CI/test note, audit index, roadmap.
- [CLEANUP_PREVIEW_2026-05-09.md](CLEANUP_PREVIEW_2026-05-09.md)  
  Measured preview of root sprawl, `.DS_Store`, bootstrap/`get-pip` duplicates, and phased cleanup options (**no repo changes** in that pass).
- [ROOT_FILES_REVIEW_2026-05-09.md](ROOT_FILES_REVIEW_2026-05-09.md) — review of **root-level files only** (counts, buckets, largest files, Python split); companion [ROOT_FILES_INVENTORY_2026-05-09.csv](ROOT_FILES_INVENTORY_2026-05-09.csv).
- [PATH_LIST_FORMAT_CONVENTION.md](PATH_LIST_FORMAT_CONVENTION.md) — avoid unreadable absolute-path JSON blobs; repo-relative and grouped formats; points to `tools/format_path_list.py`.
- [CATEGORY_POOLS_INVENTORY_SUMMARY_2026-05-09.md](CATEGORY_POOLS_INVENTORY_SUMMARY_2026-05-09.md) — file counts for `01_*`–`08_*` pools; companion [CATEGORY_POOLS_INVENTORY_2026-05-09.csv](CATEGORY_POOLS_INVENTORY_2026-05-09.csv). Regenerate: `python3 tools/inventory_category_pools.py --date YYYY-MM-DD`.
- **my-supremepowers** (separate repo): inventory written under `docs/` — `MY_SUPREMEPOWERS_INVENTORY_2026-05-09.csv` and `MY_SUPREMEPOWERS_INVENTORY_SUMMARY_2026-05-09.md` at `/Users/steven/my-supremepowers/docs/`. Regenerate: `python3 tools/inventory_category_pools.py --master /Users/steven/my-supremepowers --discover-pools --date YYYY-MM-DD`.

Folder-by-folder canonical review and on-disk changelog records (numbered pools, product branches, pipeline layers, control systems):

**Category pools (`01`–`08`)**

- [01_AI_LLM_TOOLS_REVIEW_AND_CHANGELOG_2026-05-09.md](01_AI_LLM_TOOLS_REVIEW_AND_CHANGELOG_2026-05-09.md)
- [02_AUTOMATION_BOTS_REVIEW_AND_CHANGELOG_2026-05-09.md](02_AUTOMATION_BOTS_REVIEW_AND_CHANGELOG_2026-05-09.md)
- [03_MEDIA_PROCESSING_REVIEW_AND_CHANGELOG_2026-05-09.md](03_MEDIA_PROCESSING_REVIEW_AND_CHANGELOG_2026-05-09.md)
- [04_BUSINESS_TOOLS_REVIEW_AND_CHANGELOG_2026-05-09.md](04_BUSINESS_TOOLS_REVIEW_AND_CHANGELOG_2026-05-09.md)
- [05_WEB_DEVELOPMENT_REVIEW_AND_CHANGELOG_2026-05-09.md](05_WEB_DEVELOPMENT_REVIEW_AND_CHANGELOG_2026-05-09.md)
- [06_DATA_ANALYSIS_REVIEW_AND_CHANGELOG_2026-05-09.md](06_DATA_ANALYSIS_REVIEW_AND_CHANGELOG_2026-05-09.md)
- [07_MARKETING_SEO_REVIEW_AND_CHANGELOG_2026-05-09.md](07_MARKETING_SEO_REVIEW_AND_CHANGELOG_2026-05-09.md)
- [08_UTILITIES_SCRIPTS_REVIEW_AND_CHANGELOG_2026-05-09.md](08_UTILITIES_SCRIPTS_REVIEW_AND_CHANGELOG_2026-05-09.md)

**Product branches**

- [GAP_PRODUCTS_REVIEW_AND_CHANGELOG_2026-05-09.md](GAP_PRODUCTS_REVIEW_AND_CHANGELOG_2026-05-09.md)
- [UNIQUE_PRODUCTS_REVIEW_AND_CHANGELOG_2026-05-09.md](UNIQUE_PRODUCTS_REVIEW_AND_CHANGELOG_2026-05-09.md)
- [ORIGINAL_PRODUCTS_v1_REVIEW_AND_CHANGELOG_2026-05-09.md](ORIGINAL_PRODUCTS_v1_REVIEW_AND_CHANGELOG_2026-05-09.md)
- [ORIGINAL_PRODUCTS_v2_REVIEW_AND_CHANGELOG_2026-05-09.md](ORIGINAL_PRODUCTS_v2_REVIEW_AND_CHANGELOG_2026-05-09.md)
- [FINISHED_PRODUCTS_REVIEW_AND_CHANGELOG_2026-05-09.md](FINISHED_PRODUCTS_REVIEW_AND_CHANGELOG_2026-05-09.md)

**Listing pipeline and releases**

- [AUTO_LISTINGS_REVIEW_AND_CHANGELOG_2026-05-09.md](AUTO_LISTINGS_REVIEW_AND_CHANGELOG_2026-05-09.md)
- [SEO_OPTIMIZED_LISTINGS_REVIEW_AND_CHANGELOG_2026-05-09.md](SEO_OPTIMIZED_LISTINGS_REVIEW_AND_CHANGELOG_2026-05-09.md)
- [SELLABLE_HOME_QUEUE_REVIEW_AND_CHANGELOG_2026-05-09.md](SELLABLE_HOME_QUEUE_REVIEW_AND_CHANGELOG_2026-05-09.md)
- [SELLABLE_PRODUCTS_REVIEW_AND_CHANGELOG_2026-05-09.md](SELLABLE_PRODUCTS_REVIEW_AND_CHANGELOG_2026-05-09.md)
- [PRODUCT_ASSETS_REVIEW_AND_CHANGELOG_2026-05-09.md](PRODUCT_ASSETS_REVIEW_AND_CHANGELOG_2026-05-09.md)
- [RELEASES_REVIEW_AND_CHANGELOG_2026-05-09.md](RELEASES_REVIEW_AND_CHANGELOG_2026-05-09.md)

**Control systems and meta**

- [DOCUMENTATION_REVIEW_AND_CHANGELOG_2026-05-09.md](DOCUMENTATION_REVIEW_AND_CHANGELOG_2026-05-09.md) (this `DOCUMENTATION/` folder)
- [python-marketplace-inventory_REVIEW_AND_CHANGELOG_2026-05-09.md](python-marketplace-inventory_REVIEW_AND_CHANGELOG_2026-05-09.md)
- [review_REVIEW_AND_CHANGELOG_2026-05-09.md](review_REVIEW_AND_CHANGELOG_2026-05-09.md)
- [tools_REVIEW_AND_CHANGELOG_2026-05-09.md](tools_REVIEW_AND_CHANGELOG_2026-05-09.md)
- [tests_REVIEW_AND_CHANGELOG_2026-05-09.md](tests_REVIEW_AND_CHANGELOG_2026-05-09.md)

## 2026-04-26

- [CHANGELOG_2026-04-26_REPO_NORMALIZATION.md](CHANGELOG_2026-04-26_REPO_NORMALIZATION.md)
  Repo normalization pass covering marketplace path fixes, duplicate-product quarantine, legacy-tool labeling, and documentation alignment.
- [CHANGELOG_2026-04-26_PRODUCT_SURFACE_AND_REVENUE.md](CHANGELOG_2026-04-26_PRODUCT_SURFACE_AND_REVENUE.md)
  Product-surface review covering strongest SKUs, quarantine decisions, product risks, and revenue expansion options.

## Supporting ledgers and restore manifests

- [path_fix_before_after_20260426_134221.csv](path_fix_before_after_20260426_134221.csv)
  Before/after path-fix ledger with backup and restore references.
- [finished_products_duplicate_content_report_20260426_134711.csv](finished_products_duplicate_content_report_20260426_134711.csv)
  Folder-level duplicate-name content comparison for `FINISHED_PRODUCTS`.
- [finished_products_identical_folders_20260426_134711.csv](finished_products_identical_folders_20260426_134711.csv)
  Byte/hash comparison results for candidate duplicate folders.
- [finished_products_semantic_diff_report_20260426_134711.csv](finished_products_semantic_diff_report_20260426_134711.csv)
  Semantic-diff classification for duplicate-name variants.
- [finished_products_quarantine_preview_20260426_134711.md](finished_products_quarantine_preview_20260426_134711.md)
  Human-readable quarantine rationale and preview.
- [finished_products_quarantine_moves_20260426_134711.csv](finished_products_quarantine_moves_20260426_134711.csv)
  Exact move ledger and restore commands for quarantined folders.
