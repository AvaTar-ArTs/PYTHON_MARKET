# 📁 FILENAME DUPLICATE DETAILED ANALYSIS

**Date:** 2026-04-11 02:27:08

---

## 1. EXECUTIVE SUMMARY

### Overview

This report analyzes filename duplicates across 5 directories to identify
redundant files and provide actionable cleanup recommendations.

### Key Numbers

| Metric | Value |
|--------|-------|
| **Total Unique Filenames** | 0 |
| **Identical Duplicates** | 3,073 filenames |
| **Similar Files (same size)** | 2 filenames |
| **Different Files (different sizes)** | 184 filenames |
| **Total Wasted Space** | 804.2 MB |
| **Files Safe to Delete** | 11,687 |

### Directories Scanned

| Directory | Total Files | Role |
|-----------|------------|------|
| **p-market** | 6,566 | ✅ PRIMARY - Final organized marketplace |
| **PYTHON_MARKETPLACE_MASTER** | 21,243 | 📦 ARCHIVE - Original source |
| **python-marketplace-inventory** | 73 | ✅ KEEP - Analysis tools |
| **agent-transcripts** | 54 | ✅ KEEP - Unique content |
| **agent_forge** | 72 | ✅ KEEP - Unique content |

---

## 2. TOP 50 LARGEST IDENTICAL DUPLICATES

These files have **identical content** across all copies. Safe to keep only one.

**Total wasted space: 804.2 MB**

| # | Filename | Copies | Dirs | Size | Wasted | Keep In | Delete From |
|---|----------|--------|------|------|--------|---------|-------------|
| 1 | `functions.csv` | 4 | 2 | 47218.4 KB | 141655.2 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 2 | `extra_paths_python.csv` | 4 | 2 | 15356.4 KB | 46069.2 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 3 | `COMPREHENSIVE_CONTENT_SCAN.csv` | 3 | 3 | 20794.3 KB | 41588.6 KB | p-market | PYTHON_MARKETPLACE_MASTER, python-marketplace-inventory |
| 4 | `DISCOVERED_CONTENT.csv` | 3 | 3 | 20794.3 KB | 41588.6 KB | p-market | PYTHON_MARKETPLACE_MASTER, python-marketplace-inventory |
| 5 | `missed_python_paths.csv` | 4 | 2 | 13426.1 KB | 40278.3 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 6 | `PY_02_media_processing_image_tools_...` | 10 | 2 | 2552.6 KB | 22973.4 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 7 | `PY_02_media_processing_image_tools_...` | 10 | 2 | 2552.6 KB | 22973.4 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 8 | `get-pip_1.py` | 10 | 2 | 2416.6 KB | 21749.4 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 9 | `pyfiles_merged.csv` | 4 | 2 | 4801.5 KB | 14404.5 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 10 | `marketplace_inventory_OLD_20260410_...` | 4 | 2 | 4612.7 KB | 13838.1 KB | PYTHON_MARKETPLACE_MASTER | python-marketplace-inventory |
| 11 | `COMPREHENSIVE_SCAN_RESULTS.csv` | 5 | 3 | 3279.9 KB | 13119.6 KB | p-market | PYTHON_MARKETPLACE_MASTER, python-marketplace-inventory |
| 12 | `marketplace_inventory_CLEANED_OLD_2...` | 4 | 2 | 4370.7 KB | 13112.1 KB | PYTHON_MARKETPLACE_MASTER | python-marketplace-inventory |
| 13 | `pyfiles.csv` | 4 | 2 | 4301.4 KB | 12904.2 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 14 | `python-source-files.csv` | 2 | 2 | 11172.0 KB | 11172.0 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 15 | `miscellaneous_pip-installer-bootstr...` | 5 | 2 | 2583.3 KB | 10333.2 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 16 | `miscellaneous_pip-installer-bootstr...` | 5 | 2 | 2583.3 KB | 10333.2 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 17 | `get-pip_set_183_copy_920.py` | 5 | 2 | 2574.1 KB | 10296.4 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 18 | `PY_02_media_processing_image_tools_...` | 5 | 2 | 2574.1 KB | 10296.4 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 19 | `PY_02_media_processing_image_tools_...` | 5 | 2 | 2574.1 KB | 10296.4 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 20 | `PY_02_media_processing_image_tools_...` | 5 | 2 | 2574.1 KB | 10296.4 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 21 | `pip-installer-bootstrap_2.py` | 5 | 2 | 2561.8 KB | 10247.2 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 22 | `PY_02_media_processing_image_tools_...` | 5 | 2 | 2552.6 KB | 10210.4 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 23 | `PY_02_media_processing_image_tools_...` | 5 | 2 | 2552.6 KB | 10210.4 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 24 | `PY_02_media_processing_image_tools_...` | 5 | 2 | 2552.6 KB | 10210.4 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 25 | `PY_02_media_processing_image_tools_...` | 5 | 2 | 2552.6 KB | 10210.4 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 26 | `MASTER_INVENTORY.csv` | 4 | 2 | 3051.1 KB | 9153.3 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 27 | `all-directories-inventory.csv` | 2 | 2 | 9007.2 KB | 9007.2 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 28 | `SCRIPT_ANALYSIS_REPORT_OLD_20260410...` | 4 | 2 | 2944.8 KB | 8834.4 KB | PYTHON_MARKETPLACE_MASTER | python-marketplace-inventory |
| 29 | `MISSED_SCRIPTS.csv` | 5 | 3 | 2157.6 KB | 8630.4 KB | p-market | PYTHON_MARKETPLACE_MASTER, python-marketplace-inventory |
| 30 | `YOUR_PYTHON_SCRIPTS_OLD_20260410_19...` | 4 | 2 | 2733.1 KB | 8199.3 KB | PYTHON_MARKETPLACE_MASTER | python-marketplace-inventory |
| 31 | `added_scripts.csv` | 4 | 2 | 2677.8 KB | 8033.4 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 32 | `miscellaneous_simplify.py` | 16 | 2 | 502.4 KB | 7536.0 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 33 | `topics.py` | 8 | 2 | 728.1 KB | 5096.7 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 34 | `miscellaneous_simplify_1.py` | 8 | 2 | 502.4 KB | 3516.8 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 35 | `miscellaneous_simplify_2.py` | 8 | 2 | 502.4 KB | 3516.8 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 36 | `simplify_1_1.py` | 8 | 2 | 502.4 KB | 3516.8 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 37 | `user_agents.py` | 20 | 2 | 111.7 KB | 2122.3 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 38 | `instagram-social-platforms-instagra...` | 18 | 2 | 117.3 KB | 1994.1 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 39 | `instagram-social-platforms-instagra...` | 16 | 2 | 117.3 KB | 1759.5 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 40 | `python-intelligent-rename.py` | 18 | 2 | 96.0 KB | 1632.0 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 41 | `user_agents_1.py` | 15 | 2 | 111.7 KB | 1563.8 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 42 | `BeautifulSoup.py` | 18 | 2 | 87.6 KB | 1489.2 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 43 | `social_automation_instagram-social-...` | 13 | 2 | 117.1 KB | 1405.2 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 44 | `instagram-social-platforms-instagra...` | 13 | 2 | 117.1 KB | 1405.2 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 45 | `social_automation_instagram-social-...` | 13 | 2 | 117.1 KB | 1405.2 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 46 | `user_agents_4.py` | 13 | 2 | 111.7 KB | 1340.4 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 47 | `long_context.py` | 8 | 2 | 185.9 KB | 1301.3 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 48 | `marketplace_inventory_REMOVED_OLD_2...` | 4 | 2 | 410.5 KB | 1231.5 KB | PYTHON_MARKETPLACE_MASTER | python-marketplace-inventory |
| 49 | `missed_python_paths_filtered.csv` | 4 | 2 | 404.9 KB | 1214.7 KB | p-market | PYTHON_MARKETPLACE_MASTER |
| 50 | `instagram_1.py` | 13 | 2 | 94.7 KB | 1136.4 KB | p-market | PYTHON_MARKETPLACE_MASTER |

---

## 3. DIRECTORY-BY-DIRECTORY BREAKDOWN

### Duplicate Files per Directory

| Directory | Duplicate Files | Wasted Space | Recommendation |
|-----------|----------------|-------------|----------------|
| PYTHON_MARKETPLACE_MASTER | 9,713 | 648.5 MB | 📦 ARCHIVE after verification |
| p-market | 5,011 | 94.3 MB | ✅ KEEP - Primary source |
| python-marketplace-inventory | 36 | 61.3 MB | ✅ KEEP - Analysis tools |

### Source of Truth Recommendation

| Priority | Directory | Reason |
|----------|-----------|--------|
| **1st** | p-market | Final organized marketplace with products |
| **2nd** | python-marketplace-inventory | Analysis tools and reports |
| **3rd** | agent-transcripts | Unique agent conversation data |
| **4th** | agent_forge | Unique agent framework project |
| **Archive** | PYTHON_MARKETPLACE_MASTER | Original source, can be compressed |

---

## 4. FILE TYPE ANALYSIS

### Duplicates by File Type

| File Type | Duplicate Groups | Wasted Space | % of Total |
|-----------|-----------------|-------------|------------|
| .csv | 42 | 436.4 MB | 54.3% |
| .py | 1,250 | 354.9 MB | 44.1% |
| .json | 1,329 | 9.8 MB | 1.2% |
| .md | 412 | 1.5 MB | 0.2% |
| .db | 1 | 0.9 MB | 0.1% |
| .zip | 8 | 0.4 MB | 0.0% |
| .html | 27 | 0.3 MB | 0.0% |
| .txt | 3 | 0.0 MB | 0.0% |
| .sh | 1 | 0.0 MB | 0.0% |

### Key Insights

- **Most duplicated type:** .csv (42 groups, 436.4 MB)
- **CSV files waste:** 436.4 MB
- **Python files waste:** 354.9 MB

---

## 5. ACTIONABLE CLEANUP PLAN

### Phase 1: Immediate Safe Deletes (Low Risk)

**Target:** 3,073 identical duplicate groups
**Space Savings:** 804.2 MB
**Time Estimate:** 30-60 minutes

**Steps:**

1. Review the top 50 duplicates list above
2. For each group, keep the copy in `p-market`
3. Delete copies from `PYTHON_MARKETPLACE_MASTER`
4. Verify p-market still has all files
5. Re-run duplicate scan to confirm

### Phase 2: Review Needed (Medium Risk)

**Target:** 2 similar file groups
**Space Savings:** TBD
**Time Estimate:** 15-30 minutes

**Steps:**

1. Review files with same name and size but different content
2. Compare content using diff tool
3. Keep the most recent or complete version
4. Delete outdated versions

### Phase 3: Keep All Versions (No Action)

**Target:** 184 different file groups
**Space Savings:** 0 MB (keep all)

**Reason:** These files have different sizes, indicating different content.
Each version may serve a different purpose. Keep all versions.

---

## 6. RECOMMENDED SOURCE OF TRUTH

### Directory Roles

#### 🏆 p-market (PRIMARY)

- **Role:** Final organized marketplace with proprietary products
- **Keep:** All files
- **Status:** Source of truth for all marketplace content

#### 📦 PYTHON_MARKETPLACE_MASTER (ARCHIVE)

- **Role:** Original source content
- **Keep:** Only files NOT in p-market
- **Status:** Can be archived as .zip after verification
- **Action:** Delete duplicates, archive remainder

#### 🔧 python-marketplace-inventory (KEEP)

- **Role:** Analysis tools and reports
- **Keep:** All unique analysis scripts
- **Status:** Keep as-is, contains unique tools

#### 📝 agent-transcripts (KEEP)

- **Role:** Unique agent conversation data
- **Keep:** All files
- **Status:** Unique content, no overlap with other dirs

#### 🤖 agent_forge (KEEP)

- **Role:** Unique agent framework project
- **Keep:** All files
- **Status:** Unique content, no overlap with other dirs

---

## 7. ESTIMATED TIME AND EFFORT

| Phase | Action | Files | Space | Time |
|-------|--------|-------|-------|------|
| **Phase 1** | Delete identical duplicates | {sum(d['count'] - 1 for d in identical):,} | {total_wasted_mb:.1f} MB | 30-60 min |
| **Phase 2** | Review similar files | {len(similar):,} | TBD | 15-30 min |
| **Phase 3** | Keep different files | {len(different):,} | 0 MB | 0 min |
| **Archive** | Compress MASTER | 1 dir | ~700 MB | 10-20 min |
| **TOTAL** | | | **~{total_wasted_mb + 700:.0f} MB** | **~1-2 hours** |

---

## 8. DETAILED DUPLICATE LISTINGS

### All Identical Duplicates (Top 100)

| Filename | Copies | Dirs | Size | Wasted | Locations |
|----------|--------|------|------|--------|-----------|
| `functions.csv` | 4 | 2 | 47218.4 KB | 141655.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `extra_paths_python.csv` | 4 | 2 | 15356.4 KB | 46069.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `COMPREHENSIVE_CONTENT_SCAN.csv` | 3 | 3 | 20794.3 KB | 41588.6 KB | PYTHON_MARKETPLACE_MASTER, p-market, python-marketplace-inventory |
| `DISCOVERED_CONTENT.csv` | 3 | 3 | 20794.3 KB | 41588.6 KB | PYTHON_MARKETPLACE_MASTER, p-market, python-marketplace-inventory |
| `missed_python_paths.csv` | 4 | 2 | 13426.1 KB | 40278.3 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `PY_02_media_processing_image_tools_get-p...` | 10 | 2 | 2552.6 KB | 22973.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `PY_02_media_processing_image_tools_get-p...` | 10 | 2 | 2552.6 KB | 22973.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `get-pip_1.py` | 10 | 2 | 2416.6 KB | 21749.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `pyfiles_merged.csv` | 4 | 2 | 4801.5 KB | 14404.5 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `marketplace_inventory_OLD_20260410_19080...` | 4 | 2 | 4612.7 KB | 13838.1 KB | PYTHON_MARKETPLACE_MASTER, python-marketplace-inventory |
| `COMPREHENSIVE_SCAN_RESULTS.csv` | 5 | 3 | 3279.9 KB | 13119.6 KB | PYTHON_MARKETPLACE_MASTER, p-market, python-marketplace-inventory |
| `marketplace_inventory_CLEANED_OLD_202604...` | 4 | 2 | 4370.7 KB | 13112.1 KB | PYTHON_MARKETPLACE_MASTER, python-marketplace-inventory |
| `pyfiles.csv` | 4 | 2 | 4301.4 KB | 12904.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `python-source-files.csv` | 2 | 2 | 11172.0 KB | 11172.0 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `miscellaneous_pip-installer-bootstrap_2.py` | 5 | 2 | 2583.3 KB | 10333.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `miscellaneous_pip-installer-bootstrap_1.py` | 5 | 2 | 2583.3 KB | 10333.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `get-pip_set_183_copy_920.py` | 5 | 2 | 2574.1 KB | 10296.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `PY_02_media_processing_image_tools_get-p...` | 5 | 2 | 2574.1 KB | 10296.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `PY_02_media_processing_image_tools_get-p...` | 5 | 2 | 2574.1 KB | 10296.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `PY_02_media_processing_image_tools_get-p...` | 5 | 2 | 2574.1 KB | 10296.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `pip-installer-bootstrap_2.py` | 5 | 2 | 2561.8 KB | 10247.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `PY_02_media_processing_image_tools_get-p...` | 5 | 2 | 2552.6 KB | 10210.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `PY_02_media_processing_image_tools_get-p...` | 5 | 2 | 2552.6 KB | 10210.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `PY_02_media_processing_image_tools_get-p...` | 5 | 2 | 2552.6 KB | 10210.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `PY_02_media_processing_image_tools_get-p...` | 5 | 2 | 2552.6 KB | 10210.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `MASTER_INVENTORY.csv` | 4 | 2 | 3051.1 KB | 9153.3 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `all-directories-inventory.csv` | 2 | 2 | 9007.2 KB | 9007.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `SCRIPT_ANALYSIS_REPORT_OLD_20260410_1908...` | 4 | 2 | 2944.8 KB | 8834.4 KB | PYTHON_MARKETPLACE_MASTER, python-marketplace-inventory |
| `MISSED_SCRIPTS.csv` | 5 | 3 | 2157.6 KB | 8630.4 KB | PYTHON_MARKETPLACE_MASTER, p-market, python-marketplace-inventory |
| `YOUR_PYTHON_SCRIPTS_OLD_20260410_190806....` | 4 | 2 | 2733.1 KB | 8199.3 KB | PYTHON_MARKETPLACE_MASTER, python-marketplace-inventory |
| `added_scripts.csv` | 4 | 2 | 2677.8 KB | 8033.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `miscellaneous_simplify.py` | 16 | 2 | 502.4 KB | 7536.0 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `topics.py` | 8 | 2 | 728.1 KB | 5096.7 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `miscellaneous_simplify_1.py` | 8 | 2 | 502.4 KB | 3516.8 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `miscellaneous_simplify_2.py` | 8 | 2 | 502.4 KB | 3516.8 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `simplify_1_1.py` | 8 | 2 | 502.4 KB | 3516.8 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `user_agents.py` | 20 | 2 | 111.7 KB | 2122.3 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `instagram-social-platforms-instagram-scr...` | 18 | 2 | 117.3 KB | 1994.1 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `instagram-social-platforms-instagram-scr...` | 16 | 2 | 117.3 KB | 1759.5 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `python-intelligent-rename.py` | 18 | 2 | 96.0 KB | 1632.0 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `user_agents_1.py` | 15 | 2 | 111.7 KB | 1563.8 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `BeautifulSoup.py` | 18 | 2 | 87.6 KB | 1489.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `social_automation_instagram-social-platf...` | 13 | 2 | 117.1 KB | 1405.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `instagram-social-platforms-instagram-scr...` | 13 | 2 | 117.1 KB | 1405.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `social_automation_instagram-social-platf...` | 13 | 2 | 117.1 KB | 1405.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `user_agents_4.py` | 13 | 2 | 111.7 KB | 1340.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `long_context.py` | 8 | 2 | 185.9 KB | 1301.3 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `marketplace_inventory_REMOVED_OLD_202604...` | 4 | 2 | 410.5 KB | 1231.5 KB | PYTHON_MARKETPLACE_MASTER, python-marketplace-inventory |
| `missed_python_paths_filtered.csv` | 4 | 2 | 404.9 KB | 1214.7 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `instagram_1.py` | 13 | 2 | 94.7 KB | 1136.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `user_agents_3.py` | 10 | 2 | 111.7 KB | 1005.3 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `user_agents_2.py` | 10 | 2 | 111.7 KB | 1005.3 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `intelligent_medium_automation_1.py` | 13 | 2 | 78.6 KB | 943.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `re_custom.py` | 13 | 2 | 75.9 KB | 910.8 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `_pydecimal.py` | 5 | 2 | 223.3 KB | 893.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `agent.py` | 13 | 2 | 74.3 KB | 891.6 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `listings_database.db` | 2 | 2 | 880.0 KB | 880.0 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `file_management_python-intelligent-renam...` | 10 | 2 | 95.6 KB | 860.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `ultra.py` | 10 | 2 | 94.2 KB | 847.8 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `miscellaneous_ultra.py` | 10 | 2 | 82.8 KB | 745.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `TOP_MARKETABLE_SCRIPTS.csv` | 5 | 3 | 176.3 KB | 705.2 KB | PYTHON_MARKETPLACE_MASTER, p-market, python-marketplace-inventory |
| `automation_platform_1.py` | 15 | 2 | 50.1 KB | 701.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `miscellaneous_hot_trending_content_engin...` | 13 | 2 | 57.5 KB | 690.0 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `seo_domination_engine.py` | 13 | 2 | 57.3 KB | 687.6 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `trainer_builder_1.py` | 15 | 2 | 47.5 KB | 665.0 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `synthesize.py` | 13 | 2 | 55.0 KB | 660.0 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `ECOSYSTEM_MANAGEMENT_AGENT.py` | 15 | 2 | 46.7 KB | 653.8 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `organize-files-intelligent.py` | 18 | 2 | 37.7 KB | 640.9 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `ADVANCED_CONTENT_AWARE_ANALYZER.py` | 15 | 2 | 45.1 KB | 631.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `TOP_MARKETABLE_SCRIPTS_OLD_20260410_1908...` | 4 | 2 | 192.5 KB | 577.5 KB | PYTHON_MARKETPLACE_MASTER, python-marketplace-inventory |
| `turtle.py` | 5 | 2 | 140.4 KB | 561.6 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `audio_intelligence_seo.py` | 18 | 2 | 32.9 KB | 559.3 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `COPIED_FILES_INDEX.csv` | 4 | 2 | 185.5 KB | 556.5 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `intelligent_medium_automation_1_1.py` | 8 | 2 | 78.6 KB | 550.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `intelligent_medium_automation_2.py` | 8 | 2 | 78.6 KB | 550.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `convert_vid_from_file-organizer_1.py` | 10 | 2 | 61.0 KB | 549.0 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `enhanced_content_analyzer_set_149_copy_7...` | 15 | 2 | 37.6 KB | 526.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `model_config.py` | 8 | 2 | 73.9 KB | 517.3 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `hot_trending_content_engine_1.py` | 10 | 2 | 57.2 KB | 514.8 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `miscellaneous_dualdomainstrategy-v1.py` | 15 | 2 | 36.7 KB | 513.8 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `enhance_heavenly_hands.py` | 15 | 2 | 36.3 KB | 508.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `enhance_heavenly_hands_working.py` | 15 | 2 | 35.9 KB | 502.6 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `downloader_3.py` | 10 | 2 | 55.2 KB | 496.8 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `inspect.py` | 5 | 2 | 121.5 KB | 486.0 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `content_aware_analyzer_1.py` | 10 | 2 | 53.1 KB | 477.9 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `instagram-social-platforms-instagram-scr...` | 5 | 2 | 117.3 KB | 469.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `instagram-social-platforms-instagram-scr...` | 5 | 2 | 117.3 KB | 469.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `instagram-social-platforms-instagram-scr...` | 5 | 2 | 117.3 KB | 469.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `instagram-social-platforms-instagram-scr...` | 5 | 2 | 117.3 KB | 469.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `instagram-social-platforms-instagram-scr...` | 5 | 2 | 117.3 KB | 469.2 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `social_automation_instagram-social-platf...` | 5 | 2 | 117.1 KB | 468.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `instagram-social-platforms-instagram-scr...` | 5 | 2 | 117.1 KB | 468.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `instagram-social-platforms-instagram-scr...` | 5 | 2 | 117.1 KB | 468.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `instagram-social-platforms-instagram-scr...` | 5 | 2 | 117.1 KB | 468.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `instagram-social-platforms-instagram-scr...` | 5 | 2 | 117.1 KB | 468.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `instagram-social-platforms-instagram-scr...` | 5 | 2 | 117.1 KB | 468.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `social_automation_instagram-social-platf...` | 5 | 2 | 117.1 KB | 468.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `social_automation_instagram-social-platf...` | 5 | 2 | 117.1 KB | 468.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `enhanced_image_pipeline_set_0_copy_1_1.py` | 10 | 2 | 51.6 KB | 464.4 KB | PYTHON_MARKETPLACE_MASTER, p-market |
| `parse_vid_from_file-organizer_1.py` | 10 | 2 | 51.5 KB | 463.5 KB | PYTHON_MARKETPLACE_MASTER, p-market |

---

**Report generated:** 2026-04-11 02:27:08
**Report saved:** /Users/steven/python-marketplace-inventory/FILENAME_DUPLICATE_DETAILED.md
