# 08_UTILITIES_SCRIPTS Review And Changelog

Date: 2026-05-09

Scope: `08_UTILITIES_SCRIPTS/` in `/Users/steven/PYTHON_MARKETPLACE_MASTER`

Canonical source: `/Users/steven/PYTHON_MARKETPLACE_MASTER/08_UTILITIES_SCRIPTS`

Compared against prior nested variant: `/Users/steven/diGiTaLdiVe/PYTHON_MARKETPLACE_MASTER/08_UTILITIES_SCRIPTS` (not present here; no byte diff)

## Executive Summary

`08_UTILITIES_SCRIPTS` is a **two-folder** on-disk layout (`file_utilities`, `newly_added`) with **massive rollup inflation** in README and manifest: thousands of scripts claimed versus **`105` actual files** and **`100` Python files** under this path. Most **disk weight** (~`27.7` MB) sits in **`newly_added`** as **pip / get-pip bootstrap** duplicates, not utility logic.

This is one of the clearest examples in the repo of **inventory narrative detached from the capped export**.

## Top-Level Contents

| Subfolder | Files | Approx. size |
|-----------|------:|---------------|
| `file_utilities` | 50 | small |
| `newly_added` | 50 | dominates MB |

Root: rollup markdown, HTML mirrors, `.DS_Store`.

## Documentation Quality

- README: `2,324` total scripts, `50` included — **does not match** `105` files on disk.
- Manifest: `2,976` scripts — same issue.
- Treat as **legacy rollup** until regenerated.

## Subfolder Review

- **`file_utilities`**: true utilities slice; best **buyer-aligned** branch name.
- **`newly_added`**: contains `pip-installer-bootstrap*.py`, `get-pip*.py`, and `miscellaneous_pip-installer-bootstrap*` at **~2.5 MB each** — **remove or quarantine** from product trees; not meaningful “utilities” for buyers.

## Per-Folder Canonical Map (Strict)

| Path | Role | Canonical or derived | Keep / move / merge / archive |
|------|------|----------------------|------------------------------|
| `file_utilities/` | Utilities | canonical | keep |
| `newly_added/` | Intake + bootstrap noise | derived | strip vendored blobs; drain rest |
| Rollup docs | Stale | derived | rewrite or archive |

## Risks

- Bootstrap files **bloat** size and **distort** backups and sync.
- Operators may believe thousands of utilities live here; only capped set does.

## Recommended Next Actions

1. Delete or relocate all **`get-pip` / pip-installer-bootstrap`** copies from `newly_added`.
2. Replace rollup counts with **truthful** recursive counts or link to `MASTER_INVENTORY.csv` with explicit “full corpus vs this folder” wording.
3. Extract a **clean utilities SKU** from `file_utilities` first.

## Current Recommendation

**Source inventory** with **very low** documentation honesty until fixed; **medium** utility value in `file_utilities` after dedupe.
