# AvatarArts static site

Source + generated HTML for the AvatarArts product/marketing pages.

## Layout

| Path | Role |
|------|------|
| `content/pages/` | Site pages (Markdown) |
| `content/products/` | Product pages (Markdown) |
| `content/bundles/` | Bundle copy (Markdown) |
| `templates/base.html` | HTML shell |
| `dist/` | **Generated** HTML (run build) |
| `build_site.py` | Markdown → HTML |

## Build

```bash
cd /Users/steven/PYTHON_MARKETPLACE_MASTER/avatararts_site
python3 build_site.py
```

Output is written under `dist/`. Open `dist/index.html` locally or deploy `dist/` to any static host.

## Location

This tree was moved from `~/avatararts_site` into `PYTHON_MARKETPLACE_MASTER/avatararts_site` so it versions with the marketplace repo. Future redesigns can add `avatararts_site_v2/` alongside without deleting this tree.
