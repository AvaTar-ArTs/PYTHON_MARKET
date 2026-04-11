# Finished products (distribution-ready)

This tree contains **curated, self-contained product folders** derived from `01_*` … `08_*` categories.

Each product folder includes:

- Main Python module(s)
- `README.md` — quick start
- `requirements.txt` — inferred third-party deps (verify before publishing)
- `LICENSE.txt` — MIT template (replace copyright / adjust as needed)

## Layout

```
FINISHED_PRODUCTS/
├── 01_AI_LLM_TOOLS/
│   └── <product_slug>/
│       ├── README.md
│       ├── requirements.txt
│       ├── LICENSE.txt
│       └── *.py
├── ...
├── manifest.json
└── PRODUCTS_INDEX.csv
```

## Regenerate

```bash
python3 build_finished_products.py
```

Selection: up to **12** scripts per category (deduped by filename, min size 2048 bytes).

Generated: 2026-04-11 00:49 UTC
