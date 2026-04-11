# Tier A — package in the next 30 days

**Purpose:** A frozen list of **10 home-directory folders** to turn into marketplace-ready units (same bar as `GAP_PRODUCTS/`).

**Policy:** Do **not** merge all of `~/pythons` into this repo. **Copy or symlink** only **finished** ZIPs into `FINISHED_PRODUCTS/` or document external paths in this file.

**Per package (minimum):**

| Deliverable | Notes |
|-------------|--------|
| `README.md` | Install, one **demo command**, scope / non-goals |
| `LICENSE.txt` | Your license (e.g. MIT, personal use) |
| `requirements.txt` **or** `package.json` | As appropriate for the stack |
| **One demo command** | Copy-paste proof it runs (e.g. `python main.py --help`) |

**Comparison script (Tier A only):** see `DOCUMENTATION/tier_a_scan_paths.json` and run:

```bash
python3 /Users/steven/python-marketplace-inventory/compare_master_vs_home.py --tier-a
```

This writes `HOME_COMPARISON_REPORT_TIER_A.md` next to the full report (less noise than scanning all of `~`).

---

## Queue (10 folders)

| # | Absolute path | Product angle | Primary stack | Demo command (placeholder — fill when packaging) |
|---|----------------|---------------|----------------|--------------------------------------------------|
| 1 | `/Users/steven/scripts` | Curated **shell/media/zsh** automation bundle(s) | `.sh` | `bash /Users/steven/scripts/<pick-one>.sh --help` or dry-run |
| 2 | `/Users/steven/simplegallery` | **Static gallery generator** (standalone tree) | Python / templates | `python3 -m pytest` or CLI entry documented in project README |
| 3 | `/Users/steven/pythons/projects/remove-bg-cli` | **CLI image background removal** (or wrapper) | Python | `python3 -m pip install -e .` then project’s documented CLI |
| 4 | `/Users/steven/agent_forge` | **SEO / agent / keyword** tooling | Python + docs | `python3 <entrypoint> --help` per project README |
| 5 | `/Users/steven/mcPHooker` | **MCP hook / router** framework | Python | `pytest` or `python3 -m pytest` if tests are the contract |
| 6 | `/Users/steven/ice-tracker` | **ICE tracker** web app (source sale / template) | Next.js / TS | `pnpm install && pnpm build` or `npm run dev` |
| 7 | `/Users/steven/claudemarketplaces.com` | **Marketplace site** template | Next.js | `npm install && npm run build` |
| 8 | `/Users/steven/ai_merge_auto` | **Multi-agent merge** automation | Python | Documented orchestration command from README |
| 9 | `/Users/steven/upWork` | **Portfolio / strategy / AEO** docs bundle | Markdown | N/A (doc pack); ship as ZIP + index `README.md` |
| 10 | `/Users/steven/pythons/tools/advanced_toolkit` | **Advanced toolkit** utilities from monorepo | Python | `python3 <chosen_tool>.py --help` after venv |

---

## After packaging

1. Add a row to `FINISHED_PRODUCTS/PRODUCTS_INDEX.csv` (if copied into repo) **or** keep SKU only on Gumroad with path noted here.
2. Re-run `compare_master_vs_home.py --tier-a` to shrink “not in MASTER” for those trees.

---

## Source list for automation

Machine-readable paths: [tier_a_scan_paths.json](tier_a_scan_paths.json)
