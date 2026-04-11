# Notion-style extended master — PYTHON_MARKETPLACE_MASTER + home + workflows

**Purpose:** One **import-friendly** knowledge base: treat each top-level `##` as a **Notion page** (or one page with toggles), each major `###` as a **subpage** or **toggle**, and each wide table as a **Notion database** (duplicate table → Notion “Table” database) or linked database view.

**Canonical workspace path:** `/Users/steven/PYTHON_MARKETPLACE_MASTER`  
**Related tooling:** `/Users/steven/python-marketplace-inventory` (gap scans; not merged into the corpus by default)

**How to use in Notion**

1. Create a **top-level page** “Marketplace Empire.”  
2. Paste **sections** below as child pages, or paste whole doc and split with `/toggle`.  
3. For each **database table**, use *Duplicate* → *Turn into database* in Notion, or import CSV if you export tables separately.

---

## Table of contents

1. [System map (visual)](#1-system-map-visual)  
2. [Core ontology (definitions)](#2-core-ontology-definitions)  
3. [Database: repository layers](#3-database-repository-layers)  
4. [Database: product SKUs (in-repo)](#4-database-product-skus-in-repo)  
5. [Database: `ORIGINAL_PRODUCTS_v2` line](#5-database-original_products_v2-line)  
6. [Database: `GAP_PRODUCTS` + `UNIQUE_PRODUCTS`](#6-database-gap_products--unique_products)  
7. [Database: `niche-market` playbooks](#7-database-niche-market-playbooks)  
8. [Database: `avatararts_site`](#8-database-avatararts_site)  
9. [Database: home-directory queues](#9-database-home-directory-queues)  
10. [Database: documentation index](#10-database-documentation-index)  
11. [Database: automation & scripts](#11-database-automation--scripts)  
12. [Database: marketplace channels](#12-database-marketplace-channels)  
13. [Workflows (end-to-end)](#13-workflows-end-to-end)  
14. [Metrics & truth sources](#14-metrics--truth-sources)  
15. [Versioning & Git policy](#15-versioning--git-policy)  
16. [Risks & exclusions](#16-risks--exclusions)  
17. [Glossary](#17-glossary)  
18. [Relation map (what points to what)](#18-relation-map-what-points-to-what)

---

## 1. System map (visual)

High-level data flow: **inventory → curation → SKU → listing → storefront / delivery**.

```mermaid
flowchart TB
  subgraph inventory [Inventory corpus]
    C01["01_AI_LLM_TOOLS ... 08_UTILITIES"]
    CSVs["Root / DOCUMENTATION CSVs"]
    AUTO["AUTO_LISTINGS / SEO_OPTIMIZED_LISTINGS"]
  end

  subgraph curation [Curation]
    FP["FINISHED_PRODUCTS + build_finished_products.py"]
    GP["GAP_PRODUCTS"]
    UP["UNIQUE_PRODUCTS"]
    OP2["ORIGINAL_PRODUCTS_v2"]
  end

  subgraph gtm [Go-to-market]
    NM["niche-market/"]
    AS["avatararts_site → dist/"]
    ML["MARKETPLACE_LISTINGS / uploaders"]
  end

  subgraph home_ext [Outside repo]
    TA["Tier A paths tier_a_scan_paths.json"]
    TB["Tier B paths tier_b_scan_paths.json"]
    SHQ["SELLABLE_HOME_QUEUE/ tickets"]
  end

  C01 --> FP
  C01 --> OP2
  CSVs --> FP
  GP --> ML
  UP --> ML
  OP2 --> AS
  NM --> ML
  TA --> FP
  TB --> SHQ
  SHQ --> FP
  AS --> ML
```

---

## 2. Core ontology (definitions)

| Term | Meaning |
|------|---------|
| **Corpus** | All scripts and files under `01`–`08` plus scans; raw **inventory**, not one SKU. |
| **Usable unit** | Runnable or shippable with README + deps in **under ~15 minutes** (see `USABLE_VERSUS_CATALOG.md`). |
| **SKU** | A **named sellable** artifact: ZIP, app source sale, or doc bundle with license. |
| **Gap product** | Small CLI built to match **search demand × weak supply** (`SEARCH_SUPPLY_GAP_MATRIX.md`). |
| **Unique product** | Deeper utility (token budget, schema diff, import audit) in `UNIQUE_PRODUCTS/`. |
| **Original product line** | `ORIGINAL_PRODUCTS_v2/`: packaged folders with `src/main.py`, `outputs/`, sample artifacts. |
| **Tier A** | Ten **external** `~/` paths prioritized for packaging (`TIER_A_PACKAGE_QUEUE.md`). |
| **Tier B** | **Missed** high-value `~/` paths (`HOME_MISSED_PRODUCTS_ANALYSIS.md`, `tier_b_scan_paths.json`). |
| **Tier C** | Watchlist: needs scrubbing or not product-shaped (`SELLABLE_HOME_QUEUE/TIER_C_WATCHLIST.md`). |
| **Listing** | Storefront copy + metadata; may exist in `SEO_OPTIMIZED_LISTINGS/` or channel JSON. |
| **Package** | Binary deliverable referenced by automation (`AUTO_LISTINGS/PACKAGES` when populated). |

---

## 3. Database: repository layers

| Layer ID | Path (relative to repo root) | Role | Primary audience |
|-----------|--------------------------------|------|------------------|
| L1 | `01_AI_LLM_TOOLS/` … `08_UTILITIES_SCRIPTS/` | Category **inventory** | You / researchers |
| L2 | `DOCUMENTATION/` | Strategy, indexes, analysis | You / ops |
| L3 | `GAP_PRODUCTS/` | Runnable **gap** micro-products | Buyers |
| L4 | `UNIQUE_PRODUCTS/` | Advanced **utilities** | Buyers |
| L5 | `FINISHED_PRODUCTS/` | Curated **ZIP-ready** trees + `PRODUCTS_INDEX.csv` | Buyers |
| L6 | `ORIGINAL_PRODUCTS_v2/` | **Original line** with `src/main.py` + `outputs/` | Buyers |
| L7 | `niche-market/` | **GTM playbooks** per niche | You / marketing |
| L8 | `avatararts_site/` | **Static site** source → `dist/` | Public web |
| L9 | `SELLABLE_HOME_QUEUE/` | **Tickets** for `~/` SKUs not yet in repo | You / PM |
| L10 | `MARKETPLACE_LISTINGS/`, `SEO_OPTIMIZED_LISTINGS/`, `AUTO_LISTINGS/` | **Listing** assets & automation output | You / automation |
| L11 | `GUMROAD/`, `FIVERR/`, `UPWORK/`, `CODESTER/`, `SELLFY/` | **Per-channel** upload helpers | You |

---

## 4. Database: product SKUs (in-repo)

| SKU family | Location | Count (typical) | Buyer promise |
|------------|----------|-----------------|---------------|
| Gap CLIs | `GAP_PRODUCTS/*/` | 4 folders | One job per folder: CSV merge, LLM batch, media manifest, tree CSV |
| Unique CLIs | `UNIQUE_PRODUCTS/*/` | 3 folders | Token/cost estimate, CSV schema diff, import vs requirements |
| Finished (generated) | `FINISHED_PRODUCTS/*/` | varies | Script + README + requirements + license per slug |
| Original v2 | `ORIGINAL_PRODUCTS_v2/*/` | 10 products | Domain logic + sample `outputs/` |
| Site pages | `avatararts_site/content/` | pages + products | Marketing + product MD → HTML in `dist/` |

**Relation:** `niche-market/niches.json` and playbooks **link** to `GAP_PRODUCTS` paths where relevant.

---

## 5. Database: `ORIGINAL_PRODUCTS_v2` line

| Slug (folder) | Theme (short) |
|-----------------|-----------------|
| `audit_trail_for_ai` | Audit / hashing trail |
| `bundle_builder` | Bundle grouping |
| `client_value_digest` | Client value summarization |
| `doc_contradiction_finder` | Doc contradiction detection |
| `policy_packager` | Policy / checklist packaging |
| `reputation_risk_radar` | Reputation / risk signals |
| `signal_to_schedule` | Signals → schedule |
| `smart_folder_briefcase` | Folder / asset organization |
| `voice_asset_cleaner` | Voice / audio asset cleanup |
| `workflow_lint` | Workflow lint rules |

Each folder: `README.md`, `src/main.py`, `outputs/` (samples), dependencies as documented.

---

## 6. Database: `GAP_PRODUCTS` + `UNIQUE_PRODUCTS`

| Folder | Dependency profile | Notes |
|--------|--------------------|--------|
| `csv_safe_merge` | pandas | CSV merge / dedupe |
| `llm_prompt_batch` | optional OpenAI | Batch prompts from file |
| `media_inventory_manifest` | stdlib / light | Media CSV manifest |
| `directory_tree_csv` | stdlib | Folder tree → CSV |
| `token_budget_estimator` | tiktoken | Cost estimate batch |
| `csv_schema_diff` | pandas | Schema / drift diff |
| `import_requirements_audit` | stdlib | AST vs requirements |

---

## 7. Database: `niche-market` playbooks

| Niche folder | Linked gap product |
|--------------|---------------------|
| `ecommerce-csv-operations` | `csv_safe_merge` |
| `podcast-audio-ops` | `media_inventory_manifest` |
| `llm-batch-builders` | `llm_prompt_batch` |
| `seo-folder-audits` | `directory_tree_csv` |

Files per niche: `NICHE_PROFILE.md`, `LISTING_STARTER.md`, `SEO_KEYWORDS.txt`, `PACKAGE_CHECKLIST.md`.

---

## 8. Database: `avatararts_site`

| Area | Path | Output |
|------|------|--------|
| Source pages | `content/pages/*.md` | `dist/*.html` |
| Products | `content/products/*.md` | `dist/<slug>.html` |
| Bundles | `content/bundles/*.md` | (as included in build loop if wired) |
| Template | `templates/base.html` | Wraps MD → HTML |
| Build | `build_site.py` | Writes `dist/`; `ROOT` = script dir |
| Brand JSON | `site.json` | Colors, checkout placeholders |

**Build command:** `python3 avatararts_site/build_site.py` from repo root (see `avatararts_site/README.md`).

---

## 9. Database: home-directory queues

| Queue | File / folder | Scope |
|-------|----------------|--------|
| Tier A (10 paths) | `DOCUMENTATION/tier_a_scan_paths.json` | External `~/` packaging priority |
| Tier B (12 paths) | `DOCUMENTATION/tier_b_scan_paths.json` | Missed-home monetization |
| Sellable tickets | `SELLABLE_HOME_QUEUE/*/` | README per future SKU |
| Tier C watch | `SELLABLE_HOME_QUEUE/TIER_C_WATCHLIST.md` | Do not list until scrubbed |
| Analysis | `DOCUMENTATION/HOME_MISSED_PRODUCTS_ANALYSIS.md` | Rationale for Tier B/C |

**Gap scan commands (from repo perspective):**

```text
python3 ../python-marketplace-inventory/compare_master_vs_home.py --tier-a
python3 ../python-marketplace-inventory/compare_master_vs_home.py --tier-b
```

Reports: `HOME_COMPARISON_REPORT_TIER_A.md`, `HOME_COMPARISON_REPORT_TIER_B.md`, optional full `HOME_COMPARISON_REPORT.md`.

---

## 10. Database: documentation index

| Document | Role |
|----------|------|
| [USABLE_VERSUS_CATALOG.md](USABLE_VERSUS_CATALOG.md) | Usable vs bulk catalog rule |
| [REPO_COMPONENTS_REANALYSIS.md](REPO_COMPONENTS_REANALYSIS.md) | What each major component does |
| [SEARCH_SUPPLY_GAP_MATRIX.md](SEARCH_SUPPLY_GAP_MATRIX.md) | Search vs supply mapping |
| [HOME_MISSED_PRODUCTS_ANALYSIS.md](HOME_MISSED_PRODUCTS_ANALYSIS.md) | Home `~/` missed SKUs |
| [TIER_A_PACKAGE_QUEUE.md](TIER_A_PACKAGE_QUEUE.md) | Tier A packaging queue |
| [TOP_POSTINGS_AND_SEARCH_GAP_ANALYSIS.md](TOP_POSTINGS_AND_SEARCH_GAP_ANALYSIS.md) | Listing patterns |
| [SELLING_STRATEGY.md](SELLING_STRATEGY.md) | Commercial strategy |
| [PRICING_GUIDE.md](PRICING_GUIDE.md) | Pricing guidance |
| [STATISTICS_REPORT.md](STATISTICS_REPORT.md) | Stats snapshot |
| [COPY_REPORT.md](COPY_REPORT.md) | Copy audit |
| Root [README.md](../README.md) | Hub |
| [QUICK_START.md](../QUICK_START.md) | Onboarding |
| [MARKETPLACE_IMPROVEMENTS_ROADMAP.md](../MARKETPLACE_IMPROVEMENTS_ROADMAP.md) | Phased roadmap v2–v4 |

HTML handbooks: `COMPREHENSIVE_MARKETPLACE_GUIDE_v2.html`, `MARKETPLACE_DEVELOPER_HANDBOOK.html`.

---

## 11. Database: automation & scripts

| Script / area | Role |
|---------------|------|
| `build_finished_products.py` | Regenerate `FINISHED_PRODUCTS/` |
| `advanced_seo_listings.py` | SEO listing generation |
| `compare_master_vs_home.py` | Gap analysis vs `~/` (full / Tier A / Tier B) |
| `master_merge.py`, `rebuild_empire*.py`, `populate_empire_folders.py` | Historical / merge tooling |
| `gumroad_uploader.py`, `fiverr_uploader.py`, etc. | Channel upload (configure env) |
| `AUTOMATED_LISTING_UPLOADER.py` | Listing pipeline (SQLite / JSON) |

**Truth:** Automation is only as accurate as `MARKETPLACE_ROOT` / paths and fresh packages.

---

## 12. Database: marketplace channels

| Channel folder | Typical contents |
|----------------|------------------|
| `GUMROAD/` | Uploader, `run.sh`, README |
| `FIVERR/`, `UPWORK/`, `CODESTER/`, `SELLFY/` | Same pattern |
| `MARKETPLACE_LISTINGS/` | Templates / thin |
| `SEO_OPTIMIZED_LISTINGS/` | SEO copy assets |

**Relation:** Listings should reference **real** ZIPs or URLs; reconcile `AUTO_LISTINGS` data vs `PACKAGES` per roadmap.

---

## 13. Workflows (end-to-end)

### W1 — Ship a new gap CLI

1. Add folder under `GAP_PRODUCTS/<slug>/`.  
2. `README.md`, `requirements.txt`, `LICENSE.txt`, main `.py`.  
3. Test install in clean venv.  
4. Zip → list on storefront.  
5. Optional: add niche playbook row in `niche-market/`.

### W2 — Regenerate finished-product zips

1. Run `python3 build_finished_products.py` (from repo root).  
2. Verify `FINISHED_PRODUCTS/PRODUCTS_INDEX.csv`.  
3. Upload via channel uploader.

### W3 — Refresh site from Markdown

1. Edit `avatararts_site/content/**/*.md`.  
2. Run `python3 avatararts_site/build_site.py`.  
3. Deploy `avatararts_site/dist/`.

### W4 — Package a home-directory tree (Tier A/B)

1. Open ticket in `SELLABLE_HOME_QUEUE/` or follow `TIER_A_PACKAGE_QUEUE.md`.  
2. Do **not** copy multi-GB trees blindly; curate.  
3. Meet GAP bar: README, LICENSE, deps, demo command.  
4. Optionally copy artifact into `FINISHED_PRODUCTS/` or sell off-repo with path noted.

### W5 — Gap report only

1. `--tier-a` or `--tier-b` comparison.  
2. Read generated `HOME_COMPARISON_REPORT_*.md`.  
3. Prioritize top missing roots.

---

## 14. Metrics & truth sources

| Metric | Often found in | Warning |
|--------|----------------|---------|
| Script counts | `README.md`, `CATEGORY_MANIFEST.md`, `MASTER_INDEX.md` | Numbers may **differ** (definition of “script” vs “file”). |
| Inventory CSV | `DOCUMENTATION/MASTER_INVENTORY.csv`, root CSVs | May be **stale** if not regenerated. |
| Tier scans | `compare_master_vs_home.py` | Uses **valuable extension** filter; not all `.py` if extension list differs. |
| Revenue estimates | Various MD | **Illustrative** unless tied to a priced listing. |

**Rule:** For **public** claims, prefer **verified bundles** over empire-wide estimates.

---

## 15. Versioning & Git policy

| Asset type | Policy |
|------------|--------|
| Major site or product line | New folders: `*_v2`, `ORIGINAL_PRODUCTS_v2`, etc.; **do not** silently overwrite v1. |
| `avatararts_site` | Lives in repo; site rebuild refreshes `dist/`. |
| Large scan CSVs | May be **gitignored** at root; see `.gitignore`. |
| Remote | `origin` on GitHub as configured; push after meaningful commits. |

---

## 16. Risks & exclusions

| Area | Risk | Mitigation |
|------|------|------------|
| `~/github/` clones | License / attribution | Sell only **your** authored deltas. |
| `userscripts` | Site ToS | Curate; disclose scope. |
| Chat / transcript exports | Privacy | Do not bundle as product. |
| Dotdirs (`.cursor`, `.secrets`) | Secrets | Sell **templates**, not live dumps. |
| Third-party in corpus | Noise | Filter into `FINISHED_PRODUCTS` only after vetting. |

---

## 17. Glossary

| Term | Definition |
|------|------------|
| **AEO / SEO** | Answer-engine / search optimization (context for listings). |
| **SKU** | Stock-keeping unit: one sellable product entry. |
| **Gumroad / Codester / etc.** | Distribution channels. |
| **MCP** | Model Context Protocol (hooks ecosystem; related projects on `~/`). |
| **Git AI** | Optional attribution tooling in `~/.git-ai` (not shipped in this repo). |

---

## 18. Relation map (what points to what)

```text
README.md
  ├── DOCUMENTATION/* (strategy, analysis)
  ├── GAP_PRODUCTS → niche-market → SEARCH_SUPPLY_GAP_MATRIX
  ├── UNIQUE_PRODUCTS
  ├── FINISHED_PRODUCTS → build_finished_products.py
  ├── ORIGINAL_PRODUCTS_v2 → avatararts_site (product pages)
  ├── avatararts_site → dist (deploy)
  ├── SELLABLE_HOME_QUEUE → tier_a / tier_b JSON → compare_master_vs_home.py
  └── MARKETPLACE_IMPROVEMENTS_ROADMAP.md (future phases)
```

---

## Appendix A — Notion import checklist

- [ ] Create parent page **“Python Marketplace Empire.”**  
- [ ] Child page **“Layers”** → paste [Database: repository layers](#3-database-repository-layers).  
- [ ] Child page **“SKUs”** → paste product tables from sections 4–8.  
- [ ] Child page **“Home queues”** → section 9 + link to `SELLABLE_HOME_QUEUE/README.md`.  
- [ ] Child page **“Workflows”** → section 13.  
- [ ] Pin **this file** or split into subpages at each `##`.

---

## Appendix B — Single-row “empire record” (rollup)

| Field | Value |
|-------|--------|
| **Workspace** | `/Users/steven/PYTHON_MARKETPLACE_MASTER` |
| **Primary outputs** | Scripts inventory, gap utilities, finished zips, original v2 line, static site |
| **External integration** | `~/` Tier A/B paths; `python-marketplace-inventory` |
| **North-star** | Ship **usable** units; treat corpus as **fuel**, not the listing |

---

*This document is the extended Notion-oriented map for the marketplace empire. Update section 10 when new `DOCUMENTATION/*.md` files are added; update product tables when SKUs change.*
