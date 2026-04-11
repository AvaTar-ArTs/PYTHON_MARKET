# Zip package checklist — E‑commerce CSV merge SKU

- [ ] Include `GAP_PRODUCTS/csv_safe_merge/` (script, README, requirements.txt, LICENSE).
- [ ] Verify `pip install -r requirements.txt` on a clean venv.
- [ ] Demo: two small CSVs with a shared key column → merged + `--dedupe-column` run.
- [ ] README: example column name (`order_id`, `sku`)—buyers map their exports.
- [ ] State: **offline** processing; no marketplace API access unless you ship that separately.
- [ ] Replace MIT copyright with your entity.
