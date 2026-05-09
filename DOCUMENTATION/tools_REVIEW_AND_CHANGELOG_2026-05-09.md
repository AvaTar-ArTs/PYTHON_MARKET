# tools Review And Changelog

Date: 2026-05-09

Scope: `tools/` in `/Users/steven/PYTHON_MARKETPLACE_MASTER`

Canonical source: `/Users/steven/PYTHON_MARKETPLACE_MASTER/tools`

## Executive Summary

`tools/` is a **small, first-class Python toolkit** (**6** scripts, ~**0.02** MB) supporting **documentation artifacts**, **sales page generation**, **manifest validation**, and **parallel-system verification**. It pairs directly with **`tests/`** (mirror naming: `test_*.py` for each script where applicable).

This is **`control systems`** — **canonical** repo maintenance code.

## Contents

| Script | Likely role |
|--------|-------------|
| `check_docs_artifact_refs.py` | Validate doc ↔ artifact references |
| `update_docs_artifact_metadata.py` | Refresh artifact metadata in docs |
| `validate_artifacts.py` | Schema / file checks against manifest |
| `plan_artifact_cleanup.py` | Plan cleanup passes |
| `generate_sales_page.py` | Sales page generation |
| `verify_parallel_system.py` | Parallel rollout verification |

## Documentation Quality

- No README in folder; **`tests/`** partially document contracts — add **`tools/README.md`** with invocation examples.

## Per-Folder Canonical Map (Strict)

| Path | Role | Canonical or derived | Keep / move / merge / archive |
|------|------|----------------------|------------------------------|
| `*.py` | Maintainer tooling | **canonical** | keep |

## Risks

- Small surface means **high leverage**; breaking changes ripple to CI — prefer **tests** on every edit.

## Recommended Next Actions

1. Add README + link to `DOCUMENTATION/artifact_manifest.schema.json`.
2. Ensure `pytest` in CI covers all `tools/*.py`.

## Current Recommendation

**Control systems** — **canonical**; keep **lean** and **well-tested**.
