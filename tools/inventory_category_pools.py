#!/usr/bin/env python3
"""Write CSV + Markdown summary for named subfolders under --master, or discover all top-level pools."""
from __future__ import annotations

import argparse
import csv
import os
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_POOLS = [
    "01_AI_LLM_TOOLS",
    "02_AUTOMATION_BOTS",
    "03_MEDIA_PROCESSING",
    "04_BUSINESS_TOOLS",
    "05_WEB_DEVELOPMENT",
    "06_DATA_ANALYSIS",
    "07_MARKETING_SEO",
    "08_UTILITIES_SCRIPTS",
]
SKIP_DIR_NAMES = {".git", "__pycache__"}
SKIP_TOP_LEVEL_POOLS = {".git"}


def default_doc_dir(master: Path) -> Path:
    """Prefer DOCUMENTATION/ then docs/ under master; create docs/ if neither exists."""
    master = master.resolve()
    for name in ("DOCUMENTATION", "docs"):
        d = master / name
        if d.is_dir():
            return d
    d = master / "docs"
    d.mkdir(parents=True, exist_ok=True)
    return d


def default_output_stem(master: Path, discover: bool) -> str:
    if discover:
        return f"{master.name.upper().replace('-', '_')}_INVENTORY"
    return "CATEGORY_POOLS_INVENTORY"


def discover_pools(master: Path) -> list[str]:
    """Top-level directories under master (excluding .git object store)."""
    master = master.resolve()
    return sorted(
        p.name
        for p in master.iterdir()
        if p.is_dir() and p.name not in SKIP_TOP_LEVEL_POOLS
    )


def run_inventory(
    master: Path,
    pools: list[str],
    out_csv: Path,
    out_md: Path,
    *,
    include_root_files: bool,
    summary_title: str,
    extra_footer_lines: tuple[str, ...] = (),
) -> tuple[int, dict[str, dict]]:
    master = master.resolve()
    rows: list[dict[str, str | int]] = []
    per_pool: dict[str, dict] = {}

    def ensure_pool(name: str) -> dict:
        if name not in per_pool:
            per_pool[name] = {
                "files": 0,
                "bytes": 0,
                "py": 0,
                "md": 0,
                "html": 0,
                "subdirs": Counter(),
            }
        return per_pool[name]

    if include_root_files:
        pool_name = "<root>"
        s = ensure_pool(pool_name)
        for fp in sorted(master.iterdir()):
            if not fp.is_file():
                continue
            try:
                st = fp.stat()
            except OSError:
                continue
            rel = fp.relative_to(master)
            suf = fp.suffix.lower() or "<noext>"
            mtime = datetime.fromtimestamp(st.st_mtime, tz=timezone.utc).strftime(
                "%Y-%m-%dT%H:%M:%SZ"
            )
            rows.append(
                {
                    "pool": pool_name,
                    "rel_path": str(rel).replace("\\", "/"),
                    "subfolder": "",
                    "filename": fp.name,
                    "ext": suf,
                    "size_bytes": st.st_size,
                    "mtime_utc": mtime,
                }
            )
            s["files"] += 1
            s["bytes"] += st.st_size
            if suf == ".py":
                s["py"] += 1
            elif suf == ".md":
                s["md"] += 1
            elif suf == ".html":
                s["html"] += 1
            s["subdirs"]["<root>"] += 1

    for name in pools:
        base = master / name
        ensure_pool(name)
        s = per_pool[name]
        if not base.is_dir():
            rows.append(
                {
                    "pool": name,
                    "rel_path": "<MISSING>",
                    "subfolder": "",
                    "filename": "",
                    "ext": "",
                    "size_bytes": 0,
                    "mtime_utc": "",
                }
            )
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            dp = Path(dirpath)
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIR_NAMES]
            parts = dp.relative_to(base).parts
            subfolder = parts[0] if parts else ""
            for fn in filenames:
                fp = dp / fn
                try:
                    st = fp.stat()
                except OSError:
                    continue
                rel = fp.relative_to(master)
                suf = fp.suffix.lower() or "<noext>"
                mtime = datetime.fromtimestamp(st.st_mtime, tz=timezone.utc).strftime(
                    "%Y-%m-%dT%H:%M:%SZ"
                )
                rows.append(
                    {
                        "pool": name,
                        "rel_path": str(rel).replace("\\", "/"),
                        "subfolder": subfolder,
                        "filename": fn,
                        "ext": suf,
                        "size_bytes": st.st_size,
                        "mtime_utc": mtime,
                    }
                )
                s["files"] += 1
                s["bytes"] += st.st_size
                if suf == ".py":
                    s["py"] += 1
                elif suf == ".md":
                    s["md"] += 1
                elif suf == ".html":
                    s["html"] += 1
                s["subdirs"][subfolder or "<root>"] += 1

    if include_root_files and "<root>" in per_pool:
        if "<root>" not in pools:
            pools = ["<root>"] + list(pools)

    out_csv.parent.mkdir(parents=True, exist_ok=True)
    fields = ["pool", "rel_path", "subfolder", "filename", "ext", "size_bytes", "mtime_utc"]
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow(r)

    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    lines = [
        f"# {summary_title}",
        "",
        f"Generated (UTC): {now}",
        "",
        "All `rel_path` values in the CSV are **relative to** `--master`.",
        "",
        f"Full listing: [`{out_csv.name}`]({out_csv.name})",
        "",
        "Regenerate:",
        "",
        "```bash",
        "# category pools (PYTHON_MARKETPLACE_MASTER):",
        "python3 tools/inventory_category_pools.py --date YYYY-MM-DD",
        "# full tree by top-level folder (example: my-supremepowers):",
        "python3 tools/inventory_category_pools.py --master /Users/steven/my-supremepowers \\",
        "  --discover-pools --date YYYY-MM-DD",
        "```",
        "",
        "Path naming: `rel_path` is always relative to `--master` (no repeated absolute prefixes).",
        "",
    ]
    lines.extend(extra_footer_lines)
    if extra_footer_lines:
        lines.append("")
    lines.extend(
        [
            "| Pool | Files | Size (MB) | .py | .md | .html |",
            "|------|------:|----------:|----:|----:|------:|",
        ]
    )
    ordered = [p for p in pools if p in per_pool]
    for p in per_pool:
        if p not in ordered:
            ordered.append(p)
    for name in ordered:
        s = per_pool[name]
        mb = round(s["bytes"] / 1024 / 1024, 2) if s["files"] else 0
        lines.append(
            f"| `{name}` | {s['files']} | {mb} | {s['py']} | {s['md']} | {s['html']} |"
        )
    lines.extend(["", "## Subfolder file counts (top 12 per pool)", ""])
    for name in ordered:
        s = per_pool[name]
        lines.append(f"### `{name}`")
        lines.append("")
        if not s["files"]:
            lines.append("_missing or empty_")
            lines.append("")
            continue
        for sub, cnt in s["subdirs"].most_common(12):
            lines.append(f"- `{sub}`: {cnt} files")
        if len(s["subdirs"]) > 12:
            lines.append(f"- _… and {len(s['subdirs']) - 12} more subfolders_")
        lines.append("")
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(rows), per_pool


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--master",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Repository root (default: parent of tools/)",
    )
    ap.add_argument(
        "--discover-pools",
        action="store_true",
        help="Inventory every top-level directory under --master (plus root files in <root> pool)",
    )
    ap.add_argument(
        "--pools",
        nargs="*",
        default=None,
        help="Pool directory names under master (default: 01_ … 08_ unless --discover-pools)",
    )
    ap.add_argument(
        "--out-csv",
        type=Path,
        default=None,
        help="Output CSV path",
    )
    ap.add_argument(
        "--out-md",
        type=Path,
        default=None,
        help="Output Markdown path",
    )
    ap.add_argument(
        "--date",
        default=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        help="Date stamp for default output filenames (YYYY-MM-DD)",
    )
    args = ap.parse_args()
    master = args.master
    discover = args.discover_pools
    if discover:
        pools = discover_pools(master)
        include_root = True
        summary_title = "Repository inventory summary"
    else:
        pools = list(args.pools) if args.pools is not None else list(DEFAULT_POOLS)
        include_root = False
        summary_title = "Category pools inventory summary"

    stem = default_output_stem(master, discover)
    doc_dir = default_doc_dir(master)
    out_csv = args.out_csv or (doc_dir / f"{stem}_{args.date}.csv")
    out_md = args.out_md or (doc_dir / f"{stem}_SUMMARY_{args.date}.md")

    tool_root = Path(__file__).resolve().parents[1]
    if master.resolve() == tool_root.resolve():
        footer: tuple[str, ...] = (
            "See also: [PATH_LIST_FORMAT_CONVENTION.md](PATH_LIST_FORMAT_CONVENTION.md)",
        )
    else:
        footer = (
            "Sibling convention doc: `PYTHON_MARKETPLACE_MASTER/DOCUMENTATION/PATH_LIST_FORMAT_CONVENTION.md`",
        )

    n, _ = run_inventory(
        master,
        pools,
        out_csv,
        out_md,
        include_root_files=include_root,
        summary_title=summary_title,
        extra_footer_lines=footer,
    )
    print(f"Wrote {n} rows -> {out_csv}", file=__import__("sys").stderr)
    print(f"Wrote summary -> {out_md}", file=__import__("sys").stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
