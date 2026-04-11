# Sellable home queue (cloned findings)

This folder **materializes** the analysis in **`DOCUMENTATION/HOME_MISSED_PRODUCTS_ANALYSIS.md`**: each subfolder is a **packaging ticket** for work that lives under `~/` but is **not** covered by **Tier A** (`DOCUMENTATION/TIER_A_PACKAGE_QUEUE.md`) or the in-repo **`ORIGINAL_PRODUCTS_v2/`** line.

**Important:** These directories do **not** copy multi‑GB trees from your home folder by default. They hold **checklists + source paths**. When a SKU is ready, either:

- copy a **finished** ZIP into `FINISHED_PRODUCTS/`, or  
- ship from Gumroad and keep the **canonical path** noted in that ticket’s README.

## Index

| Folder | Source on disk | Intent |
|--------|----------------|--------|
| [01_marketmaster_doc_bundle](01_marketmaster_doc_bundle/) | `~/MarketMaster` | Curated doc / strategy bundle |
| [02_masterxeo_phased](02_masterxeo_phased/) | `~/MasterxEo` | Phased releases, not one giant ZIP |
| [03_autotagger](03_autotagger/) | `~/AutoTagger` | Single tool product |
| [04_pythons_projects](04_pythons_projects/) | `~/pythons/projects` | One SKU per subproject (pick list) |
| [05_userscripts_curated](05_userscripts_curated/) | `~/userscripts` | ToS-safe curated bundle |
| [06_gallery_variants](06_gallery_variants/) | `~/zombot-simple-gallery`, `~/my-simple` | Gallery family / merge with Tier A `simplegallery` |
| [07_lite_utilities](07_lite_utilities/) | `mcphooker-lite`, `autotagger-lite`, `file-tracker` | Micro-SKUs or fold into parents |
| [08_sora_remover](08_sora_remover/) | `~/sora-remover` | Niche utility listing |
| [09_seller_gap_scanner](09_seller_gap_scanner/) | `~/python-marketplace-inventory` | Meta: gap scanner for sellers |

## Tier C / watchlist

Paths that need **extra filtering** before any listing: `~/Development/`, much of `~/github/`, `~/iterm2/`, `~/Epstein/`, chat exports, etc. See **`TIER_C_WATCHLIST.md`**.

## Automation

```bash
# Gap report: MASTER vs these paths only (writes HOME_COMPARISON_REPORT_TIER_B.md)
python3 /Users/steven/python-marketplace-inventory/compare_master_vs_home.py --tier-b
```

## Cross-links

- [HOME_MISSED_PRODUCTS_ANALYSIS.md](../DOCUMENTATION/HOME_MISSED_PRODUCTS_ANALYSIS.md)
- [TIER_A_PACKAGE_QUEUE.md](../DOCUMENTATION/TIER_A_PACKAGE_QUEUE.md)
- [tier_b_scan_paths.json](../DOCUMENTATION/tier_b_scan_paths.json)
