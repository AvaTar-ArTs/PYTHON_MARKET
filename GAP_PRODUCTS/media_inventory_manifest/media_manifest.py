#!/usr/bin/env python3
"""
Scan a directory for media files and write a CSV manifest (path, size, ext).
Gap: creators search for inventory before batch transcoding/transcription; tools are scattered.
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

DEFAULT_EXTENSIONS = {
    ".mp3",
    ".wav",
    ".m4a",
    ".flac",
    ".aac",
    ".ogg",
    ".mp4",
    ".mov",
    ".mkv",
    ".webm",
    ".avi",
}


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Build a CSV manifest of media files under a root directory."
    )
    p.add_argument("root", type=Path, help="Directory to scan")
    p.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("media_manifest.csv"),
        help="Output CSV path",
    )
    p.add_argument(
        "--ext",
        action="append",
        metavar=".EXT",
        help=f"Extra extension (repeatable). Built-in: {sorted(DEFAULT_EXTENSIONS)}",
    )
    return p.parse_args()


def main() -> int:
    args = parse_args()
    exts = set(DEFAULT_EXTENSIONS)
    if args.ext:
        for e in args.ext:
            exts.add(e.lower() if e.startswith(".") else f".{e.lower()}")

    if not args.root.is_dir():
        print(f"Not a directory: {args.root}", file=sys.stderr)
        return 1

    rows: list[dict[str, str | int]] = []
    for path in args.root.rglob("*"):
        if not path.is_file():
            continue
        suf = path.suffix.lower()
        if suf not in exts:
            continue
        try:
            sz = path.stat().st_size
        except OSError:
            continue
        rows.append(
            {
                "path": str(path.resolve()),
                "size_bytes": sz,
                "extension": suf,
            }
        )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["path", "size_bytes", "extension"])
        w.writeheader()
        w.writerows(rows)

    print(f"Wrote {len(rows)} files -> {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
