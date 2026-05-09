# Deep-dive: tagged artifacts — roles, clusters, and trust model

<!-- ARTIFACT_METADATA:START -->
**Last verified:** 2026-04-26
**Source artifacts:**
- `COMPREHENSIVE_CONTENT_SCAN.csv`
- `COMPREHENSIVE_SCAN_RESULTS.csv`
- `CONTENT_SCAN_SUMMARY.md`
- `DISCOVERED_CONTENT.csv`
<!-- ARTIFACT_METADATA:END -->

**Scope:** The `@` list you provided (root scripts, CSVs, HTML/MD guides, comparison reports, dot-directories, and top-level project folders) inside **`PYTHON_MARKETPLACE_MASTER`**.

**Goal:** One place to see **what each cluster does**, **what overlaps**, **what Git tracks**, and **what to trust** for selling vs research.

---

## 1. `.gitignore` vs large root CSVs

These paths are **intentionally untracked** when present (regeneratable scans; keeps clone/push small):

| Pattern in `.gitignore` |
|-------------------------|
| `/all-files-inventory.csv` |
| `/all-directories-inventory.csv` |
| `/COMPREHENSIVE_CONTENT_SCAN.csv` |
| `/COMPREHENSIVE_SCAN_RESULTS.csv` |
| `/DISCOVERED_CONTENT.csv` |
| `/CONTENT_SCAN_SUMMARY.md` |
| `/python-source-files.csv` |
| `/SCRIPT_ANALYSIS_REPORT.csv` |
| `/marketplace_inventory.csv` (+ `_CLEANED` / `_REMOVED`) |

**Implication:** If you **need** them in Git, remove the matching line or use `git add -f`. CI/teammates may **not** see the same numbers as your laptop without regenerating scans.

---

## 2. Seven functional clusters (your list mapped)

### A. Merge & empire construction

| Artifact | Role |
|----------|------|
| `master_merge.py` | Merge empire sources; feeds **`MERGE_REPORT.md`** |
| `rebuild_empire.py`, `rebuild_empire_v3.py` | Layout rebuild (multiple generations — **pick one** canonical flow) |
| `populate_empire_folders.py` | Populate category trees from inventory |
| `create_comprehensive_package.py`, `create_separate_systems.py` | Split / package consolidated trees |
| `verify_before_delete.py` | Safety before deletes |
| `analyze_empire_versions.py` | Compare EMPIRE/V2/V3 — ties to **`EMPIRE_VERSIONS_ANALYSIS.md`** |
| `EMPIRE_OVERVIEW.md`, `EMPIRE_VERSIONS_ANALYSIS.md` | Human narrative of multi-version empire |

**Risk:** Multiple rebuild entrypoints → **drift**. `MERGE_REPORT.md` is **historical** unless merge is re-run.

---

### B. Scans & inventories (data layer — not a SKU)

| Artifact | Role |
|----------|------|
| `comprehensive_scan.py`, `comprehensive_content_scan.py`, `scan_python_inventory.py` | Walk repos/disks → CSVs / summaries |
| `COMPREHENSIVE_CONTENT_SCAN.csv`, `COMPREHENSIVE_SCAN_RESULTS.csv`, `DISCOVERED_CONTENT.csv`, `CONTENT_SCAN_SUMMARY.md` | Large **content** scans |
| `COMPREHENSIVE_SCAN_SUMMARY.md`, `COMPREHENSIVE_CONTENT_SCAN_RESULTS.md`, `CONTENT_SCAN_SUMMARY.md` | Human summaries of scans |
| `marketplace_inventory*.csv`, `YOUR_PYTHON_SCRIPTS.csv`, `pyfiles*.csv`, `python-source-files.csv`, `python-portfolio-inventory.csv` | Python / marketplace extracts |
| `jupyter-notebooks-inventory.csv`, `projects.csv` | Secondary lists |
| `COPIED_FILES_INDEX.csv`, `SCRIPT_ANALYSIS_REPORT.csv`, `MISSED_SCRIPTS.csv`, `TOP_MARKETABLE_SCRIPTS.csv` | Queues and ranked lists |
| `REORGANIZATION_*.csv`, `REORGANIZATION_PREVIEW.md`, `ROOT_LEVEL_FILES.csv` | Reorg planning |
| `HOME_COMPARISON_REPORT.md`, `HOME_COMPARISON_REPORT_TIER_A.md`, `HOME_COMPARISON_REPORT_TIER_B.md` | **Gap** vs `PYTHON_MARKETPLACE_MASTER` (from `python-marketplace-inventory/compare_master_vs_home.py`) |

**Trust:** For **buyer-facing** claims, prefer **`FINISHED_PRODUCTS/PRODUCTS_INDEX.csv`** + verified bundles. Inventory CSVs answer **“what exists?”** and go **stale** when not regenerated together.

---

### C. Filters & “missed” ingestion

| Artifact | Role |
|----------|------|
| `filter_system_files.py` | Strip junk paths from lists |
| `advanced_content_filter.py` | Content-level filtering for scans/listings |
| `extract_top_scripts.py` | Scores → **`TOP_MARKETABLE_SCRIPTS.csv`** |
| `add_missed_scripts.py` | Ingest paths from missed list into empire structure |

**Critical:** `add_missed_scripts.py` currently sets **`EMPIRE_BASE = .../PYTHON_MARKETPLACE_EMPIRE`** and reads **`MISSED_SCRIPTS.csv`** from **`python-marketplace-inventory`**. That path is **stale** relative to **`PYTHON_MARKETPLACE_MASTER`**. **Update** `EMPIRE_BASE` (or use `MARKETPLACE_ROOT` env) before relying on this script.

---

### D. Commercial & strategy narrative (planning)

| Artifact | Role |
|----------|------|
| `deep_commercial_analysis.py` | Heuristic demand/value by type/category |
| `COMMERCIAL_ANALYSIS.md`, `MONETIZATION_PLAN.md`, `MARKETPLACE_SUMMARY.md` | Strategy |
| `COMPLETE_ANALYSIS_SUMMARY.md`, `MARKETPLACE_SCRIPTS_README.md` | Rollups |
| `DEEP_DIVE_ANALYSIS.md`, `VERIFICATION_REPORT.md` | Deep-dive / verification |
| `SEO_OPTIMIZATION_COMPLETE_GUIDE.md` | SEO guidance |

**Trust:** Dollar ranges are **planning aids**, not audited revenue.

---

### E. Indexes & handbooks (navigation)

| Artifact | Role |
|----------|------|
| `MASTER_INDEX.md`, `COMPLETE_INDEX.md`, `COMPLETE_MARKETPLACE_INDEX.md` | Tree / snapshot indexes (**can disagree**) |
| `README.md`, `QUICK_START.md` | Entry |
| `COMPREHENSIVE_MARKETPLACE_GUIDE_v2.html`, `COMPREHENSIVE_MARKETPLACE_GUIDE.html` | Mega-handbook (**prefer v2**) |
| `MARKETPLACE_DEVELOPER_HANDBOOK.html` | Code / bash / JSON patterns |
| `LAUNCH_DASHBOARD.html` | Launch-oriented UI artifact |
| `MARKETPLACE_IMPROVEMENTS_ROADMAP.md`, `_v2`, `_v3`, `_v4` | Phased improvement plans |

---

### F. Listing & marketplace automation (revenue plumbing)

| Artifact | Role |
|----------|------|
| `AUTOMATED_LISTING_UPLOADER.py` | SQLite + JSON listing pipeline |
| `advanced_seo_listings.py` | SEO/XEO/AEO listing generator (multi-platform flags) |
| `marketplace_sell_automation.py`, `run_all_marketplaces.py` | Orchestration |
| `gumroad_uploader.py`, `fiverr_uploader.py`, `upwork_uploader.py`, `codester_uploader.py` | Per-channel helpers |
| `run_build.sh` | Build helper |
| `AUTOMATION_GUIDE.md` | How-to (normalize any **EMPIRE** paths to **`PYTHON_MARKETPLACE_MASTER`**) |

**Gap to fix in ops:** `AUTO_LISTINGS` JSON volume vs **`PACKAGES`** — reconcile before trusting “listing complete.”

---

### G. Portfolio rebuild (inventory generators)

| Artifact | Role |
|----------|------|
| `generate_inventory.py`, `build_portfolio_inventory.py` | Emit inventories |
| `rebuild_marketplace_inventory.py`, `rebuild_marketplace_inventory_v2.py` | Marketplace-oriented regen |
| `build_finished_products.py` | **`FINISHED_PRODUCTS/`** curator |

---

## 3. Product & content folders (sellable or GTM)

| Folder | Role |
|--------|------|
| `01_AI_LLM_TOOLS` … `08_UTILITIES_SCRIPTS` | **Corpus** — inventory until bundled |
| `GAP_PRODUCTS/` | Runnable **gap** micro-products |
| `UNIQUE_PRODUCTS/` | Deeper utilities |
| `FINISHED_PRODUCTS/` | Curated ZIP-ready slugs + index |
| `ORIGINAL_PRODUCTS_v1/`, `ORIGINAL_PRODUCTS_v2/` | Original product lines (**v2** current for active SKUs) |
| `niche-market/` | Personas, listings, SEO, checklists |
| `avatararts_site/` | Static site → `dist/` |
| `SELLABLE_HOME_QUEUE/` | Tickets for **`~/`** packaging |
| `MARKETPLACE_LISTINGS/`, `SEO_OPTIMIZED_LISTINGS/`, `AUTO_LISTINGS/` | Listing assets / pipeline output |
| `GUMROAD/`, `FIVERR/`, `UPWORK/`, `CODESTER/`, `SELLFY/` | Channel uploaders |
| `review/`, `backup/` | Audit / backup — not buyer-facing |
| `NEWLY_ADDED_SCRIPTS/` | Ingest funnel |
| `GIT_REPO/` | Git setup notes |

**Starter / kit style (also product-shaped):**

| Folder | Notes |
|--------|--------|
| `mcp-server-starter-kit/` | MCP server scaffold + docs |
| `multi-agent-skill-pack/` | Skills catalog / packs |
| `fabric-prompt-toolkit/` | Prompt / fabric tooling |
| `envmanager-pro/` | Env / config manager product folder |
| `ai-usage-analytics/` | `hook.py` / `hook_v2.py` + sales copy — **Git AI–style** analytics hooks |

**Experimental / test harnesses:**

| Folder | Notes |
|--------|--------|
| `notion-test/` | Node `node_modules`, AGENTS docs — **Notion/integration test**; not core marketplace corpus |
| `NEW_CONTENT_GENERATED/` | Placeholder buckets (3D, NFT, etc.) — align with **`items.txt` / `ITEMS_TXT_DEEP_ANALYSIS.md`**; many categories are **low fit** unless intentionally built |
| `products/` | If present as single-file helpers (e.g. `generate_sales_page.py`) — treat as **tooling**, merge story with `envmanager-pro` / marketing stack |

---

## 4. Dot-directories in repo (`.claude`, `.qodo`, `.qwen`)

These are **local agent/config** trees checked into **this** repo (unusual vs keeping them only in `~/.claude`). They are **not** marketplace SKUs; they affect **how you build**, not what buyers download. Prefer **documenting** “canonical skills live in X” in `NOTION_EMPIRE_EXTENDED_MASTER.md` or a short `AGENTS.md` at root if you want contributors aligned.

---

## 5. Items / missed-products analysis files

| File | Role |
|------|------|
| `items.txt` | Long brainstorm list of categories |
| `ITEMS_TXT_DEEP_ANALYSIS.md` | Prioritization — many lines are **duplicative** marketing variants |
| `MISSED_PRODUCTS_ANALYSIS.md` | (If present) sibling analysis — align naming with **`DOCUMENTATION/HOME_MISSED_PRODUCTS_ANALYSIS.md`** to avoid confusion |

---

## 6. Consolidated trust model

| Question | Trust first |
|----------|-------------|
| What ships today? | `FINISHED_PRODUCTS/`, `GAP_PRODUCTS/`, `UNIQUE_PRODUCTS/`, `ORIGINAL_PRODUCTS_v2/` |
| What’s the marketing site? | `avatararts_site/dist/` after `build_site.py` |
| What’s queued from home? | `DOCUMENTATION/TIER_A_PACKAGE_QUEUE.md`, `tier_*_scan_paths.json`, `SELLABLE_HOME_QUEUE/` |
| How big is the empire? | Treat **root README / manifests** as **narrative** unless regenerated with one script |
| What’s safe to publish? | Not raw `AUTO_LISTINGS` JSON at volume without matching ZIPs |
| What’s git-sized? | See **section 1** — large CSVs may be missing from remote |

---

## 7. Recommended fixes (priority)

1. **Normalize paths** in `add_missed_scripts.py`, `AUTOMATION_GUIDE.md`, uploaders → **`PYTHON_MARKETPLACE_MASTER`** or `MARKETPLACE_ROOT`.  
2. **Single regen command** (roadmap v3): one script updates category counts + `MASTER_INDEX.md` together.  
3. **Reconcile** `AUTO_LISTINGS` ↔ packages.  
4. **Archive or label** `notion-test/`, `NEW_CONTENT_GENERATED/` so they are not confused with **`FINISHED_PRODUCTS`**.  
5. **Deduplicate** index files (`COMPLETE_*` vs `MASTER_INDEX`) or mark one **canonical**.

---

## 8. Cross-links

- [REPO_COMPONENTS_REANALYSIS.md](REPO_COMPONENTS_REANALYSIS.md) — Overlap with this doc (shorter).  
- [NOTION_EMPIRE_EXTENDED_MASTER.md](NOTION_EMPIRE_EXTENDED_MASTER.md) — Notion-style rollup.  
- [USABLE_VERSUS_CATALOG.md](USABLE_VERSUS_CATALOG.md) — Usable vs inventory.  
- [HOME_MISSED_PRODUCTS_ANALYSIS.md](HOME_MISSED_PRODUCTS_ANALYSIS.md) — Home monetization gaps.

---

*Generated as a deep-dive map of the tagged artifact set; adjust filenames if your tree diverges.*
