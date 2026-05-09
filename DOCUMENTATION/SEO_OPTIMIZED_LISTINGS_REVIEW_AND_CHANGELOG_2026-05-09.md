# SEO_OPTIMIZED_LISTINGS Review And Changelog

Date: 2026-05-09

Scope: `SEO_OPTIMIZED_LISTINGS/` in `/Users/steven/PYTHON_MARKETPLACE_MASTER`

Canonical source: `/Users/steven/PYTHON_MARKETPLACE_MASTER/SEO_OPTIMIZED_LISTINGS`

## Executive Summary

`SEO_OPTIMIZED_LISTINGS` stores **channel-specific SEO listing JSON** (and a small **`REPORTS`** area with rendered report markdown/HTML). It is **derived listing** inventory, parallel to `AUTO_LISTINGS` but **marketplace-channel** oriented.

On disk:

- `206` total files
- `200` JSON files
- `1` Markdown, `1` HTML at root level paths (plus reports subtree)
- about `0.78` MB
- **4** `.DS_Store` files

## Top-Level Contents

| Subfolder | Files | Role |
|-----------|------:|------|
| `FIVERR` | 75 | Fiverr-oriented listing JSON |
| `UPWORK` | 75 | Upwork-oriented listing JSON |
| `GUMROAD` | 53 | Gumroad-oriented listing JSON |
| `REPORTS` | 2 | SEO optimization report artifacts |

## Documentation Quality

- No root README in tree scan; channel layout is **self-explanatory by folder name** but an index would help.

## Per-Folder Canonical Map (Strict)

| Path | Role | Canonical or derived | Keep / move / merge / archive |
|------|------|----------------------|------------------------------|
| `FIVERR/`, `UPWORK/`, `GUMROAD/` | SEO listing payloads | **derived** | keep; prune stale |
| `REPORTS/` | Human reports | **derived** | keep |
| `.DS_Store` | Noise | derived | delete |

## Risks

- JSON may reference **old script paths** if source pools moved; validate after repo normalization.
- Three channels **multiply** maintenance unless generation is automated.

## Recommended Next Actions

1. Document JSON schema and generator location (likely under `tools/` or `python-marketplace-inventory/`).
2. After listing pipeline changes, run a **broken reference** scan inside JSON.

## Current Recommendation

**Listings / derived**; **high** commercial relevance as **non-code** asset store; keep **separate** from `01_*` source pools in mental model.
