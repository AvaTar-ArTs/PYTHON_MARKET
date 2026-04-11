# Usable vs everything (refined)

**Usable** = you (or a buyer) can **run it today** with bounded effort: clear entrypoint, dependencies stated, purpose obvious, no archaeology.

**Everything** = the full merged **catalog**: inventories, duplicates, sidecars, experiments, and docs that **support** selling but are not themselves the product.

---

## Usable (prioritize time here)

| Location | Why it counts as usable |
|----------|-------------------------|
| **`GAP_PRODUCTS/*/`** | Small CLIs + README + `requirements.txt` / stdlib; one job per folder. |
| **`FINISHED_PRODUCTS/*/`** | Curated zips-to-be: script + README + requirements + license per slug. |
| **`niche-market/*/`** | Go-to-market: profiles, listing starters, keywords, checklists—not code, but **actionable**. |
| **Per-category `README.md` + `CATEGORY_MANIFEST.md` (01–08)** | Navigation and counts; **usable** for you, not a buyer deliverable alone. |
| **Marketplace dirs** `GUMROAD/`, `FIVERR/`, etc. | Uploaders + `run.sh`—**usable** when API keys and paths are configured. |
| **`build_finished_products.py`** | Regenerates `FINISHED_PRODUCTS/`—**usable** automation. |

**Rule of thumb:** If you can `python3 something.py --help` or follow README in **under 15 minutes**, lean **usable**.

---

## Everything (catalog / context — do not confuse with a SKU)

| Location | What it is |
|----------|------------|
| **Thousands of `.py` under `01`–`08`** | **Inventory**; most files are candidates until bundled, tested, and documented. |
| **Root-level giant CSVs** (`COMPREHENSIVE_*`, `DISCOVERED_*`, `marketplace_inventory*.csv`) | **Audit / research** data—not a product. |
| **`AUTO_LISTINGS/`** (JSON volume >> packages) | **Pipeline output**; usable only after you reconcile listing ↔ package ↔ upload. |
| **`SEO_OPTIMIZED_LISTINGS/`** | **Copy assets**; usable when paired with a real zip and storefront. |
| **`review/`**, **`backup/`** | **Internal** analysis or snapshots. |
| **`MASTER_INDEX.md` / merge reports** | **Orientation** docs; not sold as-is. |
| **Duplicate or legacy paths** (old “Empire” paths in README sidecars) | **Provenance** only. |

**Rule of thumb:** If the “product” is **sheer count** or **scan coverage**, it belongs in **everything**, not **usable**—until you carve out a **single** offer.

---

## How to move something from “everything” → “usable”

1. Pick **one** script or **one** `FINISHED_PRODUCTS` slug.  
2. Run it; fix imports; add or verify `requirements.txt`.  
3. Write 10 lines: what it does, how to run, what it does **not** do.  
4. Zip → list → that folder is now **usable** as a SKU.

---

## One-line summary

- **Usable** = shippable units (`GAP_PRODUCTS`, curated `FINISHED_PRODUCTS`, live uploaders, niche playbooks).  
- **Everything** = the empire **corpus** (inventories, bulk categories, scans)—fuel for picking winners, not the listing by itself.
