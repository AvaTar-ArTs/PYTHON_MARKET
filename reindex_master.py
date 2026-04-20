#!/usr/bin/env python3
"""
Reindex PYTHON_MARKETPLACE_MASTER in place.

Regenerates MASTER_INDEX.md by walking the master directory only.
Does NOT delete the folder and does NOT copy from EMPIRE/inventory sources
(unlike master_merge.py).

Usage:
  python3 reindex_master.py
  python3 reindex_master.py --skip-git   # exclude .git from walk (faster)
"""
from __future__ import annotations

import argparse
import os
from collections import defaultdict
from datetime import datetime
from pathlib import Path

HOME = Path("/Users/steven")
MASTER_DIR = HOME / "PYTHON_MARKETPLACE_MASTER"
INDEX_PATH = MASTER_DIR / "MASTER_INDEX.md"


def should_skip_dir(name: str, skip_git: bool) -> bool:
    if skip_git and name == ".git":
        return True
    return False


def build_index(skip_git: bool) -> None:
    total_files = 0
    total_size = 0
    by_type: dict[str, int] = defaultdict(int)
    by_category: dict[str, int] = defaultdict(int)

    for root, dirs, files in os.walk(MASTER_DIR, topdown=True):
        dirs[:] = [d for d in dirs if not should_skip_dir(d, skip_git)]
        for file in files:
            file_path = Path(root) / file
            total_files += 1
            try:
                total_size += file_path.stat().st_size
            except OSError:
                pass
            ext = file_path.suffix.lower() or "no_extension"
            by_type[ext] += 1
            try:
                rel_path = file_path.relative_to(MASTER_DIR)
                if len(rel_path.parts) > 1:
                    category = rel_path.parts[0]
                    by_category[category] += 1
            except ValueError:
                pass

    with INDEX_PATH.open("w", encoding="utf-8") as f:
        f.write("# 📚 PYTHON MARKETPLACE MASTER - INDEX\n\n")
        f.write(f"**Created:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("**Source:** In-place reindex (`reindex_master.py`) — master directory was not rebuilt from merge sources.\n\n")
        if skip_git:
            f.write("**Note:** `.git` directory excluded from walk for speed.\n\n")
        f.write("---\n\n")
        f.write("## 📊 MASTER STATISTICS\n\n")
        f.write("| Metric | Value |\n")
        f.write("|--------|-------|\n")
        f.write(f"| **Total Files** | {total_files:,} |\n")
        f.write(f"| **Total Size** | {total_size / (1024 * 1024):.1f} MB |\n")
        f.write(f"| **File Types** | {len(by_type)} |\n")
        f.write(f"| **Top-Level Categories** | {len(by_category)} |\n\n")

        f.write("## 📁 DIRECTORY STRUCTURE\n\n")
        f.write("```\n")
        f.write("PYTHON_MARKETPLACE_MASTER/\n")
        for item in sorted(MASTER_DIR.iterdir(), key=lambda p: p.name.lower()):
            if item.name.startswith(".") and item.name != ".github":
                continue
            if item.is_dir():
                if skip_git and item.name == ".git":
                    continue
                dir_files = sum(1 for _ in item.rglob("*") if _.is_file())
                f.write(f"├── 📁 {item.name}/\n")
                f.write(f"│   ({dir_files:,} files)\n")
            else:
                f.write(f"├── 📄 {item.name}\n")
        f.write("```\n\n")

        f.write("## 📂 FILES BY CATEGORY (top-level folder)\n\n")
        f.write("| Category | Files |\n")
        f.write("|----------|-------|\n")
        for cat, count in sorted(by_category.items(), key=lambda x: x[1], reverse=True):
            f.write(f"| {cat} | {count:,} |\n")

        f.write("\n## 📄 FILES BY TYPE (extension)\n\n")
        f.write("| Extension | Count |\n")
        f.write("|-----------|-------|\n")
        for ext, count in sorted(by_type.items(), key=lambda x: x[1], reverse=True)[:30]:
            f.write(f"| {ext} | {count:,} |\n")

        f.write("\n## 🔄 MERGE / SOURCE STATISTICS\n\n")
        f.write(
            "Merge source totals are **not** updated by reindex. "
            "To rebuild the master directory from `PYTHON_MARKETPLACE_EMPIRE` and inventory folders, run "
            "`python3 master_merge.py` (⚠️ **destructive**: removes and recreates `PYTHON_MARKETPLACE_MASTER`).\n\n"
        )

        f.write("---\n\n")
        f.write("### Marketplace layout (reference)\n\n")
        f.write("- GUMROAD/, UPWORK/, FIVERR/, CODESTER/, SELLFY/\n")
        f.write("- 01_AI_LLM_TOOLS/ … 08_UTILITIES_SCRIPTS/\n")
        f.write("- AUTO_LISTINGS/, SEO_OPTIMIZED_LISTINGS/, MARKETPLACE_LISTINGS/\n\n")

        f.write(f"**Index refreshed:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"**Location:** `{MASTER_DIR}`\n")

    print(f"✅ Wrote {INDEX_PATH}")


def main() -> int:
    ap = argparse.ArgumentParser(description="Regenerate MASTER_INDEX.md without merging sources.")
    ap.add_argument(
        "--skip-git",
        action="store_true",
        help="Exclude .git from file counts (faster on large repos).",
    )
    args = ap.parse_args()

    if not MASTER_DIR.is_dir():
        print(f"Missing master dir: {MASTER_DIR}", flush=True)
        return 1

    build_index(skip_git=args.skip_git)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
