# Using finished products on marketplaces

Each product under `FINISHED_PRODUCTS/01_*` … `08_*` is **channel-agnostic**: same ZIP can be listed on **Gumroad**, **Codester**, **Fiverr** (delivery), **Upwork** (milestone deliverable), **Sellfy**, etc.

| Channel | Automation / docs in repo |
|---------|---------------------------|
| Gumroad | `GUMROAD/README.md`, `gumroad_uploader.py` |
| Fiverr | `FIVERR/README.md`, `fiverr_uploader.py` |
| Upwork | `UPWORK/README.md`, `upwork_uploader.py` |
| Codester | `CODESTER/README.md`, `codester_uploader.py` |
| Sellfy | `SELLFY/README.md`, `sellfy_uploader.py` |

**Suggested listing flow**

1. Pick a folder from `FINISHED_PRODUCTS/<category>/<slug>/`.
2. Zip the folder (include `README.md`, `requirements.txt`, `LICENSE.txt`, `.py`).
3. Upload via the marketplace UI or the matching uploader script.
4. Replace MIT copyright line in `LICENSE.txt` with your legal name or entity before public sale.

SEO copy and titles can be adapted from `SEO_OPTIMIZED_LISTINGS/` when present.
