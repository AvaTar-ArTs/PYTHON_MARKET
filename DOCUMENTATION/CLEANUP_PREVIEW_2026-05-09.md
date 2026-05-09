# Cleanup Preview (no changes applied)

Date: 2026-05-09

Repo: `/Users/steven/PYTHON_MARKETPLACE_MASTER`

Purpose: **preview** what a structured cleanup would touch **before** any deletes, moves, or regenerations. Nothing in this document has been executed as part of its creation.

Related audit trail: [CHANGELOG_INDEX.md](CHANGELOG_INDEX.md) (2026-05-09 folder reviews).

---

## Executive snapshot

| Theme | What we measured | Why it matters |
|------|-------------------|----------------|
| Root sprawl | **155** loose files at repo root (~**198** MB) | Operating scripts and **large CSV dumps** live next to `README.md`; hard to navigate and easy to confuse with “product” |
| Finder metadata | **63** `.DS_Store` files (~**0.52** MB total) | Safe to delete everywhere; should stay out of git |
| Bootstrap noise | **34** Python files over **500 KB** matching `get-pip` / `pip-installer-bootstrap` patterns (~**84.5** MB total across repo) | Not buyer value; duplicates across `01_*`, `03_*`, `05_*`, `08_*` |
| Doc truth | Category README / manifest drift for **`06`–`08`** (and others) already recorded | Cleanup should include **regenerate or relabel** rollups, not only moves |
| Release multiplicity | `RELEASES/`, `SELLABLE_PRODUCTS/*/dist/`, `AUTO_LISTINGS/PACKAGES/` | Same SKU could exist in more than one zip home without a policy |
| Queue doc gap | `SELLABLE_HOME_QUEUE/README.md` references **`08_sora_remover`** but folder **absent** on disk | Fix table or add missing ticket folder |

---

## 1. Root-level sprawl (highest leverage)

**Counts:** **47** top-level directories, **155** top-level files.

**Approximate total size of those root files:** ~**198** MB.

**Extension mix (root files only):** dominant **`.html`** (**47**), **`.py`** (**36**), **`.md`** (**34**), **`.csv`** (**26**), plus txt, zip, ini, sh.

**Largest root files (examples, not exhaustive):**

| Approx. size | File | Suggested cleanup class |
|-------------:|------|-------------------------|
| ~**87** MB | `all-files-inventory.csv` | Move to `DOCUMENTATION/exports/` or `archive/`; regenerate on demand |
| ~**20** MB each | `COMPREHENSIVE_CONTENT_SCAN.csv`, `DISCOVERED_CONTENT.csv` | Same |
| ~**11** MB | `python-source-files.csv` | Same |
| ~**8.8** MB | `all-directories-inventory.csv` | Same |
| ~**6.9** / **6.7** MB | `marketplace_inventory_CLEANED.csv`, `marketplace_inventory.csv` | Dedupe vs `python-marketplace-inventory/` copies; keep one canonical |
| ~**5.7** MB | `SCRIPT_ANALYSIS_REPORT.csv` | Archive or regenerate |
| Multi‑MB | `pyfiles.csv`, `pyfiles_merged.csv`, `YOUR_PYTHON_SCRIPTS.csv`, `MISSED_SCRIPTS.csv`, `COMPREHENSIVE_SCAN_RESULTS.csv` | Same pattern |

**Python and shell at root (examples):** `build_*`, `rebuild_*`, `*_uploader.py`, `scaffold_product_readiness.py`, `scan_python_inventory.py`, `run_build.sh` — these read as **operator tooling**; cleanup could **group** under `tools/` or `scripts/` with a short root index, but that is a **behavior change** for muscle memory, so treat as **Phase B** after a path map.

**HTML / markdown pairs at root:** many `*.md` + `*.md.html` mirrors — align with repo policy (generated vs committed) before bulk moves.

---

## 2. `.DS_Store` inventory (safe phase)

**Total:** **63** files, **~531 KB** combined.

**Concentration by top-level tree (count of `.DS_Store` files):**

| Top-level area | Count |
|----------------|------:|
| `ORIGINAL_PRODUCTS_v1` | 11 |
| `FINISHED_PRODUCTS` | 10 |
| `UNIQUE_PRODUCTS` | 4 |
| `GAP_PRODUCTS` | 4 |
| `SEO_OPTIMIZED_LISTINGS` | 4 |
| Other scattered (single digits across many trees) | remainder |

**Preview action:** delete all **63** (or `find … -delete` once), ensure `.gitignore` contains `.DS_Store` at repo root (verify it covers subfolders — standard pattern is one line `.DS_Store`).

**Risk:** none for product logic; only Finder metadata.

---

## 3. Bootstrap / vendored `get-pip` bodies (high reclaim)

**Rule used for scan:** file name matches `get-pip` or `pip-installer-bootstrap` (case-insensitive) **and** size over **500 KB**.

**Results:** **34** files totaling ~**84.5** MB.

**Representative paths (pattern, not full uniqueness proof):**

- `08_UTILITIES_SCRIPTS/newly_added/` — multiple `miscellaneous_pip-installer-bootstrap*.py`, `pip-installer-bootstrap*.py`, `get-pip*.py`
- `01_AI_LLM_TOOLS/newly_added/` and other `01_*` branches — `pip-installer-bootstrap*.py`, `get-pip*.py`, `PY_02_media_processing_image_tools_get-pip*.py`
- `03_MEDIA_PROCESSING/image_processing/` — `PY_02_media_processing_image_tools_get-pip*.py`
- `05_WEB_DEVELOPMENT/python_module/` and `newly_added/` — same `get-pip` naming family

**Preview action options (pick one policy):**

1. **Delete** all from product trees (rely on official `ensurepip` / internet `get-pip` when needed), or  
2. **Single** `vendor/get-pip.py` (one copy) + remove duplicates, or  
3. **Quarantine** directory excluded from marketplace ZIPs.

**Risk:** low if nothing imports these as modules; **medium** if any script `exec(open("get-pip"))` — needs quick `rg` before delete (recommended as a pre-flight step, not done in this preview doc).

---

## 4. Documentation and rollup alignment (medium effort, high clarity)

Already documented per folder; cleanup **preview** bundles the work:

| Folder | Issue |
|--------|--------|
| `06_DATA_ANALYSIS` | README / manifest omit `newly_added` and `research` |
| `07_MARKETING_SEO` | Rollup ignores `newly_added` (majority of `.py`) |
| `08_UTILITIES_SCRIPTS` | Rollup claims thousands vs ~**105** files on disk |

**Preview action:** regenerate tables from `find` / inventory tool **or** add explicit “staging not counted” sections with **true** counts.

---

## 5. Multiple “release homes” (policy, not just disk)

**Locations:**

- `RELEASES/**.zip` — per product line  
- `SELLABLE_PRODUCTS/*/dist/*.zip` — themed channel bundles  
- `AUTO_LISTINGS/PACKAGES/*.zip` — auto bundle samples  

**Preview action:** write a **one-page policy** in `DOCUMENTATION/` (e.g. `RELEASE_SURFACE_POLICY.md`): which directory is **canonical for downloads**, how zips get promoted, and when duplicates are deleted.

---

## 6. `SELLABLE_HOME_QUEUE` README mismatch

**Observation:** README index lists **`08_sora_remover`**; on disk at audit time only **`01`–`07`** and **`09`** ticket folders exist.

**Preview action:** either create the missing ticket folder stub **or** remove the row from the README index.

---

## 7. Suggested cleanup phases (preview only)

| Phase | Scope | Risk | Approx. reclaim / benefit |
|-------|--------|------|---------------------------|
| **A** | `.DS_Store` purge + `.gitignore` verify | Low | ~**0.5** MB + cleaner `git status` |
| **B** | Bootstrap / `get-pip` duplicate removal or single `vendor/` copy | Low–medium | ~**85** MB + clearer category trees |
| **C** | Move root multi‑MB **CSV** / duplicate inventories into `DOCUMENTATION/exports/` or `archive/` + add README pointer | Medium (paths in docs/scripts) | ~**150+** MB at root alone |
| **D** | Regenerate category README / `CATEGORY_MANIFEST` for `06`–`08` (and any other drift) | Low | Structural clarity |
| **E** | Optional: consolidate root `*.py` operators into `tools/` or `scripts/` | Medium | Root readability |
| **F** | Release surface policy + optional dedupe | Medium | Single source of truth for buyers |

---

## 8. Explicit non-goals for first cleanup pass

- Do **not** delete `python-marketplace-inventory/*.csv` without a retention map (some are **canonical** working sets for your pipeline).  
- Do **not** bulk-delete `AUTO_LISTINGS/LISTING_DATA/*.json` without a regeneration command recorded.  
- Do **not** move `SupremePowers/` or other large subtrees without a separate migration plan.

---

## 9. Verification after real cleanup (when you run it)

Suggested checks (when you execute a cleanup branch):

1. `git status` — unexpected deletions  
2. `pytest tests/` — contract tests (note: **5** failures observed on 2026-05-09 before any cleanup; fix or mark expected separately)  
3. Spot-open `README.md` at repo root and one `GAP_PRODUCTS/*/README.md`  
4. Re-run your smallest packaging script (e.g. one `FINISHED_PRODUCTS` build) if Phase C moves operator scripts

---

## Changelog (this preview artifact)

- **Added:** `DOCUMENTATION/CLEANUP_PREVIEW_2026-05-09.md` — measured preview of root sprawl, `.DS_Store`, bootstrap blobs, and phased cleanup plan; **no filesystem mutations**.
