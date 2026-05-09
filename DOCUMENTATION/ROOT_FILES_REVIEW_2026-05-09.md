# Root files review

Date: 2026-05-09

Scope: **files only** at the repository root  
`/Users/steven/PYTHON_MARKETPLACE_MASTER/` (not subfolders except where noted).

Machine-readable inventory (every root file, sorted by size):  
[ROOT_FILES_INVENTORY_2026-05-09.csv](ROOT_FILES_INVENTORY_2026-05-09.csv)

---

## Counts and size

| Metric | Value |
|--------|------:|
| Root **files** | **155** |
| Root **directories** (separate count) | **47** |
| Total size of root files | **~197.6 MB** |

---

## Buckets (heuristic classification)

Heuristics favor **cleanup planning** over perfect taxonomy. Adjust buckets when you move files.

| Bucket | Files | ~Total MB | What it is |
|--------|------:|----------:|-------------|
| `csv_inventory_scan` | 16 | **168.8** | Large inventories, scans, “all files”, marketplace inventory exports |
| `csv_other` | 10 | **17.8** | Smaller or misc CSV (docs snapshots, projects, script reports, …) |
| `text` | 6 | **7.5** | Large `.txt` extracts (e.g. Gumroad-related dumps, `5-percent.txt`, `continue.txt`) |
| `html` | 47 | **1.8** | Standalone HTML, dashboards, `*.md.html` mirrors |
| `markdown` | 34 | **1.0** | Guides, reports, indices (many pair with `.html`) |
| `python_operator` | 31 | **0.55** | Scripts that look like **build / upload / scan / merge** automation |
| `python_other` | 5 | **0.04** | Python not caught by operator heuristics (still likely **maintainer** code) |
| `archive` | 1 | **0.02** | e.g. `python-for-ai-og.zip` |
| `config` | 2 | ~0 | `pytest.ini`, `.gitignore` |
| `shell` | 1 | ~0 | `run_build.sh` |
| `noext_other` | 1 | ~0 | See **Git worktree pointer** below |
| `git_internal` | 1 | ~0 | **Worktree git link** (must keep if you use this worktree) |

---

## Largest root files (top tier for cleanup)

These dominate disk and mental load at the root:

| ~MB | File | Bucket |
|-----:|------|--------|
| **87.3** | `all-files-inventory.csv` | csv_inventory_scan |
| **20.3** | `COMPREHENSIVE_CONTENT_SCAN.csv` | csv_inventory_scan |
| **20.3** | `DISCOVERED_CONTENT.csv` | csv_inventory_scan |
| **10.9** | `python-source-files.csv` | csv_other (large) |
| **8.8** | `all-directories-inventory.csv` | csv_inventory_scan |
| **6.9** | `marketplace_inventory_CLEANED.csv` | csv_inventory_scan |
| **6.7** | `marketplace_inventory.csv` | csv_inventory_scan |
| **5.4** | `SCRIPT_ANALYSIS_REPORT.csv` | csv_other |
| **4.7** | `pyfiles_merged.csv` | csv_inventory_scan |
| **4.2** | `pyfiles.csv` | csv_inventory_scan |
| **3.2** | `COMPREHENSIVE_SCAN_RESULTS.csv` | csv_inventory_scan |
| **3.2** | `5-percent.txt` | text |
| **3.0** | `gumroad-codster-sell.txt` | text |

Full ordering is in the CSV (`mb` descending).

---

## Python at root (**36** files)

### Operator-shaped (**31**)

Naming patterns: `build_*`, `rebuild_*`, `*_uploader.py`, `scan_*`, `generate_*`, `populate_*`, `create_*`, `merge`, `extract`, `filter`, `scaffold_*`, `verify_*`, `render_*`, `run_all_*`, etc.  
Examples: `build_finished_products.py`, `rebuild_marketplace_inventory_v2.py`, `gumroad_uploader.py`, `AUTOMATED_LISTING_UPLOADER.py`, `scaffold_product_readiness.py`.

**Review conclusion:** these behave like **repo control plane** scripts. A later cleanup might group them under something like `scripts/` or `tools/` (today `tools/` is only six focused pytest-backed utilities — **different role**).

### Not tagged “operator” by heuristic (**5**)

Still maintainer-facing, not marketplace SKUs:

- `add_missed_scripts.py`
- `analyze_empire_versions.py`
- `comprehensive_content_scan.py`
- `comprehensive_scan.py`
- `marketplace_sell_automation.py`

**Review conclusion:** treat like **operator** unless you confirm they are dead.

---

## Markdown and HTML (**81** files combined)

- Many **`.md`** files have a matching **`.md.html`** (rendered mirror), which **doubles** surface area at the root.
- Standalone **`.html`** includes dashboards and exports (e.g. `LAUNCH_DASHBOARD.html`, `HTML_EXPORT_INDEX.html`, large `qwen-code-export-*.html`).

**Review conclusion:** decide one policy: **generated HTML** lives under `DOCUMENTATION/` or `exports/`, or stays at root for “landing” pages. Until then, classify as **documentation / artifacts**, not Python inventory.

---

## Git worktree pointer (do not treat as junk)

Root file **`.git`** is **not** a full object database here; it is a **91-byte** pointer:

```
gitdir: /Users/steven/PYTHON_MARKETPLACE_MASTER/.git/worktrees/parallel-marketplace-system
```

**Review conclusion:** keep this file if this directory remains a **linked worktree**. Do not delete during “root cleanup” passes.

---

## Overlap with other trees (risk for duplicate truth)

Several root CSVs mirror themes already present under:

- `python-marketplace-inventory/` (many `marketplace_inventory*.csv`, scan outputs)
- `DOCUMENTATION/` (`MASTER_INVENTORY.csv`, ledgers)

**Review conclusion:** before moving or deleting, pick **one canonical** inventory per question (e.g. “full script list” vs “cleaned sellable list”) and document the path in `README.md` or `DOCUMENTATION/CLEANUP_PREVIEW_2026-05-09.md` follow-up.

---

## Recommended next steps (review only — not executed)

1. **Tier 1 — archive heavy CSV/txt** (~**150+** MB): create e.g. `DOCUMENTATION/exports/root_2026-05-09/` (or `archive/root-csv/`), move the multi‑MB exports, leave a **stub README** at root listing moved paths (or symlinks if you insist on old paths).
2. **Tier 2 — policy for `*.md.html`**: generate into a subfolder or stop committing mirrors if redundant.
3. **Tier 3 — operator Python**: optional `scripts/marketplace_ops/` (or extend `tools/` with README) after mapping imports and `PATH` usage.
4. **Keep at root:** `README.md`, `pytest.ini`, `.gitignore`, `.git` (worktree pointer), and any file you want as a **literal front door** for humans.

---

## Related

- [PATH_LIST_FORMAT_CONVENTION.md](PATH_LIST_FORMAT_CONVENTION.md) — how to list paths without giant absolute JSON blobs.

---

## Changelog (this review)

- **Added:** [ROOT_FILES_INVENTORY_2026-05-09.csv](ROOT_FILES_INVENTORY_2026-05-09.csv) — full root file list with `bucket`, `bytes`, `mb`.
- **Added:** this `ROOT_FILES_REVIEW_2026-05-09.md` — interpretation and cleanup tiers.
