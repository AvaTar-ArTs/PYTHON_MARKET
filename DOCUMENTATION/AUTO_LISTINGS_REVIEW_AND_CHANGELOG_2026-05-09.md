# AUTO_LISTINGS Review And Changelog

Date: 2026-05-09

Scope: `AUTO_LISTINGS/` in `/Users/steven/PYTHON_MARKETPLACE_MASTER`

Canonical source: `/Users/steven/PYTHON_MARKETPLACE_MASTER/AUTO_LISTINGS`

## Executive Summary

`AUTO_LISTINGS` is **almost entirely machine-generated listing payloads**: **`LISTING_DATA`** holds **`1,124` JSON** files; **`PACKAGES`** holds **`8` ZIP** archives (sample bundle exports). There is **no Python** in this folder — it is a **pipeline output / listing asset** region, not source code inventory.

On disk:

- `1,133` total files
- about `2.91` MB total
- **1** `.DS_Store`

## Top-Level Contents

| Subfolder | Files | Role |
|-----------|------:|------|
| `LISTING_DATA` | 1,124 | Per-item or per-category listing JSON |
| `PACKAGES` | 8 | Bundled script ZIPs (dated `ai-llm-tools-mixed-*` pattern) |

## Documentation Quality

- No README at root in scan; consider adding **`README.md`** describing schema, producer script, and retention policy.

## Per-Folder Canonical Map (Strict)

| Path | Role | Canonical or derived | Keep / move / merge / archive |
|------|------|----------------------|------------------------------|
| `LISTING_DATA/*.json` | Generated listings | **derived** | keep; version or prune by policy |
| `PACKAGES/*.zip` | Export bundles | **derived** | keep; dedupe old bundles |
| `.DS_Store` | Noise | derived | delete |

## Risks

- Large JSON count without documented **schema** or **regeneration** command invites stale listings.
- ZIPs may duplicate content also in `RELEASES/` or `SELLABLE_PRODUCTS/`.

## Recommended Next Actions

1. Add root README: what generates `LISTING_DATA`, how to validate, when to delete stale JSON.
2. Link each JSON category path to **`SEO_OPTIMIZED_LISTINGS/`** if that is the downstream consumer.
3. Consider moving under a parent like `pipeline_outputs/` during root cleanup (future structural pass).

## Current Recommendation

**Listings / derived artifacts**; **not** canonical Python source; treat as **regenerable** with clear retention rules.
