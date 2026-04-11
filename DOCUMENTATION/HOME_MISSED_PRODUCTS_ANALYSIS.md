# Home directory (`~/`) — missed sellable products (reanalysis)

**Date:** 2026-04-10  
**Method:** Inventory of top-level `~/` directories + shallow project markers (`pyproject.toml`, `package.json`, `setup.py`), cross-checked against **`PYTHON_MARKETPLACE_MASTER`** (including `ORIGINAL_PRODUCTS_v2/`, `GAP_PRODUCTS/`, `UNIQUE_PRODUCTS/`, `avatararts_site/`) and **`DOCUMENTATION/TIER_A_PACKAGE_QUEUE.md`**.

**Not counted as “missed products”:** `Library/`, `Applications/`, `google-cloud-sdk/`, most of `~/github/*` (third-party OSS clones), `node_modules/`, chat exports (`AI_Chats/`, `agent-transcripts/`), raw `.cache`/tooling unless repackaged as a **template** or **course**.

---

## What is already “claimed” by the repo

| Layer | Role |
|--------|------|
| **`ORIGINAL_PRODUCTS_v2/`** | 10 packaged SKUs with `src/main.py`, `outputs/`, README |
| **`GAP_PRODUCTS/`**, **`UNIQUE_PRODUCTS/`** | Runnable micro-products |
| **`avatararts_site/`** | Static marketing / product pages → `dist/` |
| **Tier A queue** | 10 **external** home paths slated to package (see `TIER_A_PACKAGE_QUEUE.md`) |

Anything **outside** those that is **distinct, shippable, and yours** is a **miss** relative to current listings.

---

## Tier B — high-value misses (not in Tier A, strong SKU potential)

| Location | ~Size | Why it’s a miss | Suggested SKU shape |
|----------|------:|-----------------|---------------------|
| **`~/MarketMaster/`** | ~797 MB | Marketplace-focused docs, assets, strategy; overlaps **narrative** with MASTER but **not** the same tree | **Curated doc bundle** (PDF/HTML) or “MarketMaster starter pack” with index + license |
| **`~/MasterxEo/`** | ~3 GB | Large ecosystem / business documentation corpus | **Phased releases** (e.g. “Operations bundle”, “Notion export pack”) — not one giant ZIP |
| **`~/AutoTagger/`** | ~206 MB | File tagging / intelligence — clear **tool** story | Single **product**: engine + README + sample dataset policy |
| **`~/pythons/projects/*`** (excluding Tier A `remove-bg-cli`) | part of 1.3 GB | Many standalone projects under monorepo | **One SKU per project** (e.g. `suno-to-google-sheets`, `YT-Comment-Bot-master`, client SEO folders) after license scrub |
| **`~/userscripts/`** | ~36 MB | Browser automation | **Bundle only** where **ToS-safe** and original; avoid site-specific scrapers as commodity |
| **`~/zombot-simple-gallery/`**, **`~/my-simple/`** | small | Gallery / simple app **variants** next to `~/simplegallery` (Tier A) | “Gallery template family” cross-sell or merge into one canonical gallery SKU |
| **`~/mcphooker-lite/`**, **`~/autotagger-lite/`**, **`~/file-tracker/`** | tiny | “Lite” variants of larger ideas | **Micro-SKUs** ($9–$29) or merge into parent products |
| **`~/sora-remover/`** | small | Niche video utility | Single **utility** listing if deps and scope are clear |
| **`~/python-marketplace-inventory/`** | small | Seller tooling (`compare_master_vs_home.py`, etc.) | **Meta-product** for sellers: “inventory + gap report” script pack |

---

## Tier C — valuable but needs extra work before listing

| Location | Notes |
|----------|--------|
| **`~/Development/`** | Often WIP; only list when one app has clean README + license + build. |
| **`~/github/`** (mixed) | Mostly **forks/clones** — sell only **your** repos (e.g. custom wrappers). Verify authorship before any listing. |
| **`~/iterm2/`** (~4 GB) | Ecosystem mirror + docs — **extract** skills/playbooks; do not upload whole tree. |
| **`~/Epstein/`** | Niche RAG stack — **review naming, ethics, and rights** before any public product. |
| **`~/nocTurneMeLoDieS*`, `~/Music/`** projects | Music / HTML archives — niche; consider **artist-specific** bundles, not generic Python empire. |
| **`~/Sora/`, `~/sora_outputs*`** | Prompt/config JSON — possible **prompt packs**; keep **platform ToS** in mind. |
| **`~/kimi/`, `~/grok/`** | Mostly exports — **not** code products unless distilled into templates. |
| **`~/uv-demo/`, `~/test/`, `~/tester/`** | Demos/tests — usually **not** buyer-ready without polish. |

---

## Dot-directories (`.cursor`, `.git-ai`, `.codex`, …)

These are **environment and credentials**, not products. Sellable **derivatives**: sanitized **config templates**, **skills packs** (no secrets), or a **short course** (“how I wire agents + Git AI”). Do not zip live `~/.cursor` as a SKU.

---

## Top 5 “next miss” picks (actionable)

1. **`~/MarketMaster`** — biggest **documentation / strategy** asset not yet a single named Gumroad SKU.  
2. **`~/AutoTagger`** — clearest **standalone tool** outside Tier A.  
3. **`~/pythons/projects/`** — pick **2–3** best-scoped projects (rename, README, license) as separate listings.  
4. **`~/userscripts`** — one **curated, ToS-safe** bundle with a clear audience.  
5. **`~/python-marketplace-inventory`** — meta: **“gap scanner”** for other sellers (pairs with MASTER story).

---

## Automation

- **Tier A–scoped gap scan:**  
  `python3 ~/python-marketplace-inventory/compare_master_vs_home.py --tier-a`  
  → `HOME_COMPARISON_REPORT_TIER_A.md`
- **Tier B–scoped gap scan** (missed-home queue — see `DOCUMENTATION/tier_b_scan_paths.json`, `SELLABLE_HOME_QUEUE/`):  
  `python3 ~/python-marketplace-inventory/compare_master_vs_home.py --tier-b`  
  → `HOME_COMPARISON_REPORT_TIER_B.md`
- **Full home comparison** (noisy): same script **without** `--tier-a` / `--tier-b` — use sparingly.

---

## Summary

Your **Tier A queue** and **`ORIGINAL_PRODUCTS_v2`** already cover a lot of **execution**. The largest **remaining** monetization surface is **documentation-heavy trees** (`MarketMaster`, `MasterxEo`), **AutoTagger**, **extra `~/pythons/projects`**, and **small lite utilities** — not more raw file count in `~/github` clones.

*This is a planning document; dollar figures elsewhere in the repo are illustrative unless tied to a specific priced listing.*
