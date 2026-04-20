# Git repository (this workspace)

Git is initialized at the **parent directory**: `PYTHON_MARKETPLACE_MASTER/`. Default branch: **`main`**. An initial commit includes the tracked workspace (large root-level scan CSVs are listed in `../.gitignore` and stay untracked until you remove those lines).

## Quick commands

```bash
cd /path/to/PYTHON_MARKETPLACE_MASTER
git status
git add -A
git commit -m "Describe your change"
```

## What is ignored

See **root `../.gitignore`**: Python artifacts, virtualenvs, `.env`, and **very large CSV scans** at repo root (regeneratable from inventory/scan scripts). Smaller CSVs and everything under `DOCUMENTATION/`, `GAP_PRODUCTS/`, etc. are not ignored by those rules.

To **track** a previously ignored scan file, remove its line from `.gitignore` (or use `git add -f path/to/file.csv` once).

## First-time remote (optional)

```bash
git remote add origin <your-url>
git branch -M main
git push -u origin main
```

## Note on size

The full tree is large; if `git push` is slow, keep ignoring bulky regeneratable CSVs or use [Git LFS](https://git-lfs.com/) for assets you must version.
