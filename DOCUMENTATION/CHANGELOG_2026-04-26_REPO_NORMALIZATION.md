# Repo Normalization Changelog

**Date:** 2026-04-26  
**Scope:** `PYTHON_MARKETPLACE_MASTER` repo normalization, path alignment, duplicate-surface cleanup, and documentation hardening.

## Summary

This maintenance pass focused on four high-signal problems:

1. Active marketplace automation still referenced the older `PYTHON_MARKETPLACE_EMPIRE` root.
2. `FINISHED_PRODUCTS` contained duplicate-name variants that made the sellable surface noisy and hard to trust.
3. Legacy external-workflow scripts looked current even though they operate on older out-of-repo paths.
4. Primary docs did not clearly describe the repo's mixed live state, including quarantines and generated artifacts.

The result is a cleaner operational baseline:

- Active uploader/orchestrator scripts now resolve the current repo root and support `MARKETPLACE_ROOT`.
- Safe duplicate-name variants with docs-only drift were quarantined with restore manifests.
- Legacy tools were labeled as historical/external workflows instead of implied current defaults.
- Main docs now point to the canonical repo path and surface the quarantine records.

## Change Set A: Path normalization

### Why

Several marketplace scripts still hardcoded `/Users/steven/PYTHON_MARKETPLACE_EMPIRE`, which risked reading stale inputs, writing outputs to the wrong tree, or confusing future maintenance.

### Updated Python scripts

- [run_all_marketplaces.py](../run_all_marketplaces.py)
- [AUTOMATED_LISTING_UPLOADER.py](../AUTOMATED_LISTING_UPLOADER.py)
- [upwork_uploader.py](../upwork_uploader.py)
- [gumroad_uploader.py](../gumroad_uploader.py)
- [fiverr_uploader.py](../fiverr_uploader.py)
- [codester_uploader.py](../codester_uploader.py)
- [create_comprehensive_package.py](../create_comprehensive_package.py)
- [UPWORK/upwork_uploader.py](../UPWORK/upwork_uploader.py)
- [GUMROAD/gumroad_uploader.py](../GUMROAD/gumroad_uploader.py)
- [FIVERR/fiverr_uploader.py](../FIVERR/fiverr_uploader.py)
- [CODESTER/codester_uploader.py](../CODESTER/codester_uploader.py)

### Pattern introduced

- Replace hardcoded empire-root paths with a repo-root resolver derived from `Path(__file__).resolve()`.
- Allow manual override with the `MARKETPLACE_ROOT` environment variable.

### Backup and restore

- External backup snapshot: `/Volumes/2T-Xx/PYTHON_MARKETPLACE_MASTER_backups/2026-04-26_repo_normalization/path-fix-20260426_134221`
- Detailed before/after ledger: [path_fix_before_after_20260426_134221.csv](path_fix_before_after_20260426_134221.csv)

### Validation

- `python3 -m py_compile` passed for the patched Python files in this path-fix set.

## Change Set B: Documentation alignment

### Why

The main docs described a cleaner, smaller, more static repo than the live tree. The live repo now includes operational tooling, generated reports, and product quarantine state that needed to be discoverable.

### Updated docs

- [README.md](../README.md)
- [QUICK_START.md](../QUICK_START.md)
- [EMPIRE_OVERVIEW.md](../EMPIRE_OVERVIEW.md)
- [COMPLETE_INDEX.md](../COMPLETE_INDEX.md)
- [COMPLETE_MARKETPLACE_INDEX.md](../COMPLETE_MARKETPLACE_INDEX.md)
- [MARKETPLACE_SCRIPTS_README.md](../MARKETPLACE_SCRIPTS_README.md)
- [MASTER_INDEX.md](../MASTER_INDEX.md)

### Notable doc changes

- Added or reinforced the canonical local path: `/Users/steven/PYTHON_MARKETPLACE_MASTER/`
- Documented current quarantine state and linked the quarantine records
- Clarified that `MASTER_INDEX.md` is a point-in-time snapshot rather than a live canonical count
- Marked `master_merge.py` as a legacy destructive rebuild path

## Change Set C: Duplicate-product review and quarantine

### Why

`FINISHED_PRODUCTS` contained duplicate-name or suffix-variant folders that diluted storefront confidence and made it harder to identify the real active SKU surface.

### Analysis artifacts created

- [finished_products_duplicate_content_report_20260426_134711.csv](finished_products_duplicate_content_report_20260426_134711.csv)
- [finished_products_identical_folders_20260426_134711.csv](finished_products_identical_folders_20260426_134711.csv)
- [finished_products_semantic_diff_report_20260426_134711.csv](finished_products_semantic_diff_report_20260426_134711.csv)
- [finished_products_quarantine_preview_20260426_134711.md](finished_products_quarantine_preview_20260426_134711.md)
- [finished_products_quarantine_moves_20260426_134711.csv](finished_products_quarantine_moves_20260426_134711.csv)

### Backup copy of review artifacts

- External backup copy: `/Volumes/2T-Xx/PYTHON_MARKETPLACE_MASTER_backups/2026-04-26_repo_normalization/finished-products-review-20260426_134711`

### Review outcome

- `22` canonical keep folders identified
- `41` duplicate-name variants reviewed
- `29` variants classified as safe docs-only quarantine candidates after semantic comparison
- `0` byte-identical folders auto-quarantined purely by hash match

### Quarantine move

Docs-only variants were moved to:

- [FINISHED_PRODUCTS/_QUARANTINE_DOCS_ONLY_20260426_134711](../FINISHED_PRODUCTS/_QUARANTINE_DOCS_ONLY_20260426_134711)

### Remaining review queue

#### `manual_review_light`

- `01_AI_LLM_TOOLS/instagram-social-platforms-instagram-scraper__dup2`
- `01_AI_LLM_TOOLS/simplify_1`
- `01_AI_LLM_TOOLS/simplify_2`
- `05_WEB_DEVELOPMENT/instagram-social-platforms-instagram-scraper_2`

#### `manual_review_code`

- `01_AI_LLM_TOOLS/social_automation_instagram-social-platforms-instagram-scraper_1`
- `01_AI_LLM_TOOLS/social_automation_instagram-social-platforms-instagram-scraper__dup1`
- `08_UTILITIES_SCRIPTS/simplify_1`
- `08_UTILITIES_SCRIPTS/simplify_2`

#### `keep_separate_for_now`

- `04_BUSINESS_TOOLS/heavenly_hands_leads_1`
- `04_BUSINESS_TOOLS/heavenly_hands_leads_1_1`
- `08_UTILITIES_SCRIPTS/simplify_1_1`
- `08_UTILITIES_SCRIPTS/simplify_3`

### Restore path

All quarantined folder restore commands are recorded in:

- [finished_products_quarantine_moves_20260426_134711.csv](finished_products_quarantine_moves_20260426_134711.csv)

## Change Set D: Legacy-tool labeling

### Why

Some scripts still serve a historical purpose, but they point at older external empire/inventory directories and should not be mistaken for current in-repo defaults.

### Updated legacy files

- [analyze_empire_versions.py](../analyze_empire_versions.py)
- [verify_before_delete.py](../verify_before_delete.py)
- [rebuild_marketplace_inventory_v2.py](../rebuild_marketplace_inventory_v2.py)
- [EMPIRE_VERSIONS_ANALYSIS.md](../EMPIRE_VERSIONS_ANALYSIS.md)

### What changed

- Added clear legacy or historical-workflow labeling
- Clarified that these operate on older external `PYTHON_MARKETPLACE_EMPIRE*` and inventory locations
- Clarified that they are reference workflows, not the default operational path for `PYTHON_MARKETPLACE_MASTER`

### Validation

- `python3 -m py_compile` passed for the updated legacy Python scripts

## What was intentionally not changed

- No destructive deletion was performed for the remaining `FINISHED_PRODUCTS` review queue.
- No semantic code variants were auto-merged.
- No broader dirty-worktree files outside these maintenance threads were normalized in this pass.

## Operational impact

### Immediate improvements

- Marketplace automation now targets the correct repo by default.
- Duplicate-product noise is lower without losing recoverability.
- Legacy scripts are less likely to be run by accident.
- Main docs now reflect the repo's actual operating state more honestly.

### Residual risks

- The repo still contains unrelated dirty-worktree files outside this normalization pass.
- `FINISHED_PRODUCTS` still has 12 review items that need human judgment.
- Some broad count-based docs remain historical snapshots rather than live inventory.

## Suggested next steps

1. Resolve the remaining 12 `FINISHED_PRODUCTS` review items.
2. Add changelog entries for future product-surface edits instead of relying on ad hoc notes.
3. Consider moving heavyweight generated artifacts into a more clearly scoped `artifacts/` or `research/` area over time.
4. Create a buyer-facing SKU shortlist doc that points only to the strongest current products.
