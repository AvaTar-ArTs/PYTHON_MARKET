# DOCUMENTATION (folder) Review And Changelog

Date: 2026-05-09

Scope: `DOCUMENTATION/` in `/Users/steven/PYTHON_MARKETPLACE_MASTER` (this file lives inside the scope; meta-audit)

Canonical source: `/Users/steven/PYTHON_MARKETPLACE_MASTER/DOCUMENTATION`

## Executive Summary

`DOCUMENTATION/` is the repo’s **research, control, and narrative hub**: strategy markdown, **HTML mirrors**, large **CSV inventories**, **SQLite** (`listings_database.db`), JSON **artifact manifests**, April-2026 **normalization changelogs**, finished-product **quarantine ledgers**, and (from 2026-05-09) **folder-by-folder review changelogs** for canonical mapping work. Substantive **Python** tooling for the repo lives primarily in **`tools/`** and **`tests/`**, not here.

Approximate scale at audit time (counts drift as new review files land):

- on the order of **60+** files at start of 2026-05-09 batch; **grows** with each new `*_REVIEW_AND_CHANGELOG_2026-05-09.md`
- dominant types: **Markdown**, **HTML**, **CSV**, **JSON**
- notable large artifacts: **`MASTER_INVENTORY.csv`** (~**3** MB), **`my_supremepowers_index_2026-05-09.csv`** (~**1.33** MB), **`listings_database.db`** (~**0.86** MB) — sizes from scan snapshot

Child: **`samples/`** (small)

## Top-Level Role Map

| Artifact class | Role | Canonical or derived |
|----------------|------|------------------------|
| `*_REVIEW_AND_CHANGELOG_2026-05-09.md` | Folder audit trail | **canonical** (human authored) |
| `CHANGELOG_*`, `CHANGELOG_INDEX.md` | Repo history | canonical narrative |
| `MASTER_INVENTORY.csv`, `MISSING_ITEMS_MATRIX.csv`, etc. | Inventory truth (attempted) | **derived** from scans |
| `listings_database.db` | Listings DB | **derived** |
| `artifact_manifest.json` (+ schema) | Doc artifact contract | **canonical** for tooling |
| `finished_products_*20260426*` | Quarantine / diff ledgers | **derived** snapshot |
| `my_supremepowers_*` | External compare exports | **derived** |
| `*.md.html` | Rendered docs | **derived** |

## Documentation Quality

- This folder is **supposed to be noisy**; quality is measured by **cross-links** and **freshness**, not minimalism.
- Risk: **parallel truths** (CSV vs DB vs folder tree) — mitigate with dated filenames and explicit “generated on” headers in new CSVs.

## Risks

- Large CSV and DB files in git **bloat clones**; consider Git LFS or external store if growth continues.
- HTML mirrors **double** file count; decide **generated vs committed** policy repo-wide.

## Recommended Next Actions

1. Keep **`CHANGELOG_INDEX.md`** as the entrypoint; ensure every major audit series is linked (2026-05-09 folder pass now covered through `tests/`).
2. Periodically regenerate **`MASTER_INVENTORY.csv`** or mark stale date in README stub.
3. Optionally split **“operating markdown”** vs **“export CSV dumps”** into subfolders during root cleanup.

## Current Recommendation

**Research / control** — **canonical** for decisions and audits; **derived-heavy** data mixed in; treat as **operator cockpit**, not customer deliverable.
