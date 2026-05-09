#!/usr/bin/env python3
"""Normalize path lists: long absolute JSON arrays -> repo-relative lines or grouped text."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def parse_input_lines(raw: str) -> list[str]:
    """Accept newline paths, space-separated, or a single JSON array of strings."""
    text = raw.strip()
    if not text:
        return []
    if text.startswith("["):
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            pass
        else:
            if isinstance(data, list):
                return [str(x).strip() for x in data if str(x).strip()]
    # split on quotes or whitespace for pasted ["a","b"] broken across lines
    if '"' in text:
        parts = re.findall(r'"([^"]+)"', text)
        if parts:
            return [p.strip() for p in parts if p.strip()]
    return [ln.strip() for ln in text.splitlines() if ln.strip()]


def to_relative(paths: list[str], root: Path) -> list[str]:
    root = root.resolve()
    out: list[str] = []
    for s in paths:
        p = Path(s).expanduser()
        try:
            rel = p.resolve().relative_to(root)
        except ValueError:
            out.append(str(p))
        else:
            out.append(str(rel))
    return out


def format_grouped(rel_paths: list[str], max_names: int) -> str:
    from collections import defaultdict

    by_dir: dict[str, list[str]] = defaultdict(list)
    for rp in rel_paths:
        pp = Path(rp)
        by_dir[str(pp.parent) if pp.parent != Path(".") else "."].append(pp.name)
    lines: list[str] = []
    for d in sorted(by_dir.keys(), key=lambda x: (x == ".", x.lower())):
        names = sorted(by_dir[d])
        n = len(names)
        head = f"{d}/  ({n} files)" if d != "." else f".  ({n} files)"
        lines.append(head)
        show = names[:max_names]
        for name in show:
            lines.append(f"  {name}")
        if n > len(show):
            lines.append(f"  ... and {n - len(show)} more")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def format_json(root: Path, rel_paths: list[str]) -> str:
    payload = {
        "root": str(root.resolve()),
        "paths": sorted(set(rel_paths)),
    }
    return json.dumps(payload, indent=2) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--root",
        type=Path,
        default=Path.cwd(),
        help="Anchor for relative paths (default: cwd)",
    )
    ap.add_argument(
        "paths",
        nargs="*",
        help="Paths as argv; if empty, read stdin",
    )
    ap.add_argument(
        "--format",
        choices=("relative", "grouped", "json"),
        default="relative",
        help="Output shape (default: relative)",
    )
    ap.add_argument(
        "--max-names",
        type=int,
        default=25,
        help="With --format grouped: max file names printed per directory",
    )
    args = ap.parse_args()
    raw = " ".join(args.paths) if args.paths else sys.stdin.read()
    items = parse_input_lines(raw)
    if not items:
        print("(no paths parsed)", file=sys.stderr)
        return 1
    rel = to_relative(items, args.root)
    if args.format == "relative":
        sys.stdout.write("\n".join(sorted(set(rel))) + "\n")
    elif args.format == "grouped":
        sys.stdout.write(format_grouped(rel, args.max_names))
    else:
        sys.stdout.write(format_json(args.root, rel))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
