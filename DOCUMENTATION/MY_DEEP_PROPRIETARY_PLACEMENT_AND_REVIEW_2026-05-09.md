# My-Deep-Proprietary — marketplace placement and review (start)

Date: 2026-05-09

Scope: `My-Deep-Proprietary/` at `/Users/steven/PYTHON_MARKETPLACE_MASTER/My-Deep-Proprietary`

Related hub map: symlink `~/AvaTar-ArTs/projects/my-deep-proprietary` → this directory.

Upstream reference checkout (not moved): `~/AvaTar-ArTs/projects/my-deep` → `~/Downloads/Compressed/DeepTutor-main` (or your future canonical path).

## Executive summary

The proprietary DeepTutor replica **left** `~/AvaTar-ArTs/` as a physical tree and **now lives** next to marketplace scripts and category reviews under **`PYTHON_MARKETPLACE_MASTER`**. The AvaTar hub keeps a **stable short name** (`my-deep-proprietary`) via symlink so docs and muscle memory stay consistent.

This document **starts** the marketplace-side review. Deep architecture notes were **moved** next to this folder — see `DOCUMENTATION/DEEPTUTOR-TECHNICAL-ANALYSIS-EXPANDED.md` and `DOCUMENTATION/DEEPTUTOR-REPOSITORY-INDEX.md` (reachable from the hub via `projects/PYTHON_MARKETPLACE_MASTER`).

## Placement rationale

- **Packaging proximity:** Commercial docs, CSV inventories, and category changelogs already live in `DOCUMENTATION/`; the flagship fork belongs in the same economic “surface” as SKUs and launch notes.
- **Hub stays thin:** `~/AvaTar-ArTs` remains an index + narrative, not a multi-gigabyte product tree.
- **Licensing unchanged:** Root `LICENSE` is still Apache-2.0 for DeepTutor-derived files; `docs/private/` and `packages/proprietary/` remain the annex — see `My-Deep-Proprietary/AVA-TAR-OVERLAY.md`.

## Quick verification

| Check | Expected |
|-------|----------|
| Physical path | `~/PYTHON_MARKETPLACE_MASTER/My-Deep-Proprietary` exists |
| Hub symlink | `~/AvaTar-ArTs/projects/my-deep-proprietary` resolves to the path above |
| Overlay marker | `AVA-TAR-OVERLAY.md` mentions marketplace placement |

## Review backlog (next passes)

1. **Git:** Decide private remote, `.gitignore` for secrets and heavy build dirs, and whether to vendor upstream updates via `rsync` or subtree (procedure already sketched in `AVA-TAR-OVERLAY.md`).
2. **Marketplace taxonomy:** Decide whether this tree should be **referenced** from `01_AI_LLM_TOOLS` docs only, or receive a **dedicated SKU row** in `COMPLETE_MARKETPLACE_INDEX.md` / `COMPLETE_INDEX.md` (avoid duplicate narrative — link out to AvaTar hub docs).
3. **Operational:** Align `.env` and Docker workflows with machine paths (nothing under `~/AvaTar-ArTs/My-Deep-Proprietary` anymore).
4. **README:** `My-Deep-Proprietary/README.md` is large; spot-check opening sections for absolute paths that still imply an AvaTar-local folder (none required if generic).

## Companion DeepTutor documentation (same `DOCUMENTATION/` directory)

| File | Role |
|------|------|
| `DEEPTUTOR-TECHNICAL-ANALYSIS-EXPANDED.md` | Orchestrator, API, WebSocket, packaging, risks. |
| `DEEPTUTOR-REPOSITORY-INDEX.md` | Directory-by-directory repo map and call graph. |
| `DEEPTUTOR_TREE_FOCUS_UPSTREAM_VS_PROPRIETARY_2026-05-09.md` | Focused parity + roles for `assets`, `deeptutor`, `deeptutor_cli`, `requirements`, `scripts`, `tests`, `web`, and listed root files vs proprietary. |
| `../Guides/DeepTutor-ARCHITECTURE_MAP_MERMAID_AND_EXPLORATION.md` | Mermaid diagrams + CLI/API/framework exploration (top-level **Guides**, not nested `docs/`). |

## Relation to `01_AI_LLM_TOOLS`

`01_AI_LLM_TOOLS` is a **broad script inventory**, not a single deployable app. **My-Deep-Proprietary** is a **full application fork**. Treat them as **complementary**: marketplace discovery + packaging docs here; runnable product + proprietary annex in `My-Deep-Proprietary/`.

---

*Continue this review in future dated appendices or by extending category-specific changelogs once SKU positioning is chosen.*
