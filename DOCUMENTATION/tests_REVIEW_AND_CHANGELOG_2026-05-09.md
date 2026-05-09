# tests Review And Changelog

Date: 2026-05-09

Scope: `tests/` in `/Users/steven/PYTHON_MARKETPLACE_MASTER`

Canonical source: `/Users/steven/PYTHON_MARKETPLACE_MASTER/tests`

## Executive Summary

`tests/` contains **`9`** pytest modules (~**0.02** MB) validating **`tools/`** behaviors, **artifact manifest** contracts, **marketplace input** schemas, and **scan output** shapes. No subfolders — flat layout.

This is **`control systems`** — **canonical** quality gate for repo automation.

## Contents (files)

- `test_verify_parallel_system.py`
- `test_validate_artifacts.py`
- `test_update_docs_artifact_metadata.py`
- `test_check_docs_artifact_refs.py`
- `test_plan_artifact_cleanup.py`
- `test_scan_outputs_contract.py`
- `test_marketplace_input_contract.py`
- `test_artifact_manifest.py`
- `test_pytest_collection_config.py`

## Documentation Quality

- Tests-as-docs pattern; optional README linking each test to the **`tools/`** module it guards.

## Per-Folder Canonical Map (Strict)

| Path | Role | Canonical or derived | Keep / move / merge / archive |
|------|------|----------------------|------------------------------|
| `test_*.py` | CI / local verification | **canonical** | keep |

## Risks

- If **`tools/`** grows without tests, regressions slip into **`DOCUMENTATION/`** and CSV pipelines silently.

## Recommended Next Actions

1. Run `pytest tests/` on a schedule (CI) if not already wired.
2. Add coverage for any new `tools/*.py` immediately.

## Current Recommendation

**Control systems** — **canonical**; treat as **required** companion to `tools/`.
