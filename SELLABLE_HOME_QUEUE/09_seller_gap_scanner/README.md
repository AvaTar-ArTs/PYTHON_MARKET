# Meta-SKU: Seller gap scanner (inventory tooling)

**Source:** `/Users/steven/python-marketplace-inventory`

Contains e.g. `compare_master_vs_home.py` (also wired for `--tier-a` / `--tier-b`).

## Product shape

- **Seller-facing** script pack: compare home trees to `PYTHON_MARKETPLACE_MASTER`, emit Markdown reports.
- Ship **docs** + pinned Python version expectations.

## Packaging bar

- [ ] `README.md` — install, examples for `--tier-a`, `--tier-b`, full scan
- [ ] `LICENSE.txt`
- [ ] `requirements.txt` if not stdlib-only

## Notes

Pairs with **this** repo’s story; avoid bundling buyer **secrets** or huge CSVs by default.
