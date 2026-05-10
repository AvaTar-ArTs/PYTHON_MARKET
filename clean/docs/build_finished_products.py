#!/usr/bin/env python3
"""
Build FINISHED_PRODUCTS/: one folder per sellable product with README, requirements, LICENSE.

Selection: largest .py per basename (dedupe), min size, skip junk names, top N per category.
"""

from __future__ import annotations

import ast
import csv
import json
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
OUT = BASE / "FINISHED_PRODUCTS"
CATEGORIES: list[tuple[str, str]] = [
    ("01_AI_LLM_TOOLS", "AI & LLM tools"),
    ("02_AUTOMATION_BOTS", "Automation & bots"),
    ("03_MEDIA_PROCESSING", "Media processing"),
    ("04_BUSINESS_TOOLS", "Business tools"),
    ("05_WEB_DEVELOPMENT", "Web development"),
    ("06_DATA_ANALYSIS", "Data analysis"),
    ("07_MARKETING_SEO", "Marketing & SEO"),
    ("08_UTILITIES_SCRIPTS", "Utilities"),
]

TOP_PER_CATEGORY = 12
MIN_BYTES = 2048

SKIP_NAME_RE = re.compile(
    r"^(__init__|setup|conftest|manage)\.py$",
    re.I,
)
# Vendored / bootstrap blobs, not sellable “products”
SKIP_NAME_SUBSTR = re.compile(
    r"get-pip|pip-installer-bootstrap|pip_bootstrap|__pip-runner__",
    re.I,
)
SKIP_PATH_PARTS = {"__pycache__", ".venv", "venv", "site-packages", "node_modules"}
MAX_BYTES = 800_000

PIP_ALIASES = {
    "PIL": "Pillow",
    "sklearn": "scikit-learn",
    "yaml": "PyYAML",
    "bs4": "beautifulsoup4",
    "cv2": "opencv-python",
    "dotenv": "python-dotenv",
    "googleapiclient": "google-api-python-client",
}


def is_skipped_path(p: Path) -> bool:
    return bool(set(p.parts) & SKIP_PATH_PARTS)


def gather_py_files(cat_dir: Path) -> list[Path]:
    out: list[Path] = []
    if not cat_dir.is_dir():
        return out
    for p in cat_dir.rglob("*.py"):
        if not p.is_file() or is_skipped_path(p):
            continue
        if SKIP_NAME_RE.match(p.name) or SKIP_NAME_SUBSTR.search(p.name):
            continue
        try:
            sz = p.stat().st_size
            if sz < MIN_BYTES or sz > MAX_BYTES:
                continue
        except OSError:
            continue
        out.append(p)
    return out


def dedupe_by_basename(files: list[Path]) -> list[Path]:
    best: dict[str, Path] = {}
    for p in files:
        prev = best.get(p.name)
        if prev is None:
            best[p.name] = p
            continue
        try:
            if p.stat().st_size > prev.stat().st_size:
                best[p.name] = p
        except OSError:
            pass
    return list(best.values())


def score_path(p: Path) -> int:
    try:
        size = p.stat().st_size
    except OSError:
        return 0
    s = str(p).lower()
    pen = 0
    if "__dup" in s or "_copy" in s or " copy/" in s:
        pen -= 5000
    return pen + size


def pick_top(files: list[Path], n: int, cat_path: Path) -> list[Path]:
    ranked = sorted(files, key=score_path, reverse=True)
    seen_subdirs: dict[str, int] = {}
    picked: list[Path] = []
    for p in ranked:
        try:
            rel = p.relative_to(cat_path)
            sub = rel.parts[0] if rel.parts else "_root"
        except ValueError:
            sub = "_root"
        if seen_subdirs.get(sub, 0) >= 4:
            continue
        picked.append(p)
        seen_subdirs[sub] = seen_subdirs.get(sub, 0) + 1
        if len(picked) >= n:
            break
    if len(picked) < min(n, len(ranked)):
        for p in ranked:
            if p not in picked:
                picked.append(p)
            if len(picked) >= n:
                break
    return picked[:n]


def stdlib_names() -> set[str]:
    names = set(getattr(sys, "stdlib_module_names", ()))
    if not names:
        names = {
            "os", "sys", "re", "json", "csv", "math", "pathlib", "collections",
            "itertools", "functools", "typing", "datetime", "time", "hashlib",
            "base64", "urllib", "http", "email", "io", "subprocess", "tempfile",
            "shutil", "glob", "argparse", "enum", "abc", "copy", "traceback",
        }
    return names


def top_level_from_import(node: ast.Import | ast.ImportFrom) -> list[str]:
    out: list[str] = []
    if isinstance(node, ast.Import):
        for alias in node.names:
            out.append(alias.name.split(".")[0])
    elif isinstance(node, ast.ImportFrom) and node.module:
        out.append(node.module.split(".")[0])
    return out


def extract_imports(path: Path) -> set[str]:
    try:
        src = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return set()
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return set()
    found: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            if isinstance(node, ast.ImportFrom) and node.level and node.level > 0:
                continue
            found.update(top_level_from_import(node))
    return found


def imports_to_requirements(imports: set[str]) -> str:
    std = stdlib_names()
    pkgs: list[str] = []
    for name in sorted(imports):
        if not name or name == "__future__":
            continue
        if name in std:
            continue
        pkg = PIP_ALIASES.get(name, name)
        if pkg not in pkgs:
            pkgs.append(pkg)
    if not pkgs:
        return "# (no third-party imports detected)\n"
    return "\n".join(sorted(pkgs)) + "\n"


def slug_from_stem(stem: str) -> str:
    stem = re.sub(r"[^\w\-]+", "_", stem).strip("_")[:80]
    return stem or "script"


LICENSE_TEXT = """MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""


def write_readme(
    dest: Path,
    title: str,
    source_rel: str,
    py_name: str,
    category_label: str,
) -> None:
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    readme = f"""# {title}

**Category:** {category_label}  
**Source in this repo:** `{source_rel}`  
**Main file:** `{py_name}`

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 {py_name}
```

## Notes

- Requirements were inferred from `import` statements; verify and pin versions for production.
- Test in a sandbox before running on sensitive data.
- This folder is a **distribution-ready snapshot** generated by `build_finished_products.py`.

---
Generated: {ts}
"""
    dest.joinpath("README.md").write_text(readme, encoding="utf-8")


def build() -> list[dict]:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True, exist_ok=True)
    index: list[dict] = []

    for cat_folder, cat_label in CATEGORIES:
        cat_path = BASE / cat_folder
        if not cat_path.is_dir():
            continue
        raw = gather_py_files(cat_path)
        deduped = dedupe_by_basename(raw)
        chosen = pick_top(deduped, TOP_PER_CATEGORY, cat_path)
        dest_cat = OUT / cat_folder
        dest_cat.mkdir(parents=True, exist_ok=True)

        used_slugs: set[str] = set()
        for src in chosen:
            base_slug = slug_from_stem(src.stem)
            slug = base_slug
            n = 2
            while slug in used_slugs:
                slug = f"{base_slug}_{n}"
                n += 1
            used_slugs.add(slug)

            product_dir = dest_cat / slug
            product_dir.mkdir(parents=True, exist_ok=True)
            py_dest_name = src.name
            shutil.copy2(src, product_dir / py_dest_name)

            imps = extract_imports(product_dir / py_dest_name)
            (product_dir / "requirements.txt").write_text(
                imports_to_requirements(imps), encoding="utf-8"
            )
            (product_dir / "LICENSE.txt").write_text(LICENSE_TEXT, encoding="utf-8")

            rel = src.relative_to(BASE)
            write_readme(
                product_dir,
                title=src.stem.replace("_", " ").title()[:120],
                source_rel=str(rel),
                py_name=py_dest_name,
                category_label=cat_label,
            )
            index.append(
                {
                    "category_folder": cat_folder,
                    "category_label": cat_label,
                    "product_slug": slug,
                    "main_py": py_dest_name,
                    "source_path": str(rel),
                    "size_bytes": src.stat().st_size,
                }
            )

    (OUT / "README.md").write_text(
        f"""# Finished products (distribution-ready)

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

Selection: up to **{TOP_PER_CATEGORY}** scripts per category (deduped by filename, min size {MIN_BYTES} bytes).

Generated: {datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}
""",
        encoding="utf-8",
    )
    (OUT / "manifest.json").write_text(
        json.dumps(
            {"generated": datetime.now(timezone.utc).isoformat(), "products": index},
            indent=2,
        ),
        encoding="utf-8",
    )
    with open(OUT / "PRODUCTS_INDEX.csv", "w", newline="", encoding="utf-8") as f:
        if index:
            w = csv.DictWriter(f, fieldnames=list(index[0].keys()))
            w.writeheader()
            w.writerows(index)

    mp = OUT / "_MARKETPLACES"
    mp.mkdir(parents=True, exist_ok=True)
    (mp / "README.md").write_text(
        """# Using finished products on marketplaces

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
""",
        encoding="utf-8",
    )
    return index


if __name__ == "__main__":
    products = build()
    print(f"Wrote {len(products)} products under {OUT.relative_to(BASE)}")
