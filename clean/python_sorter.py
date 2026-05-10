#!/usr/bin/env python3
"""Classify repo Python files into clean/ category buckets and emit a CSV."""

from __future__ import annotations

import argparse
import csv
import re
import shutil
from collections import Counter
from datetime import datetime
from pathlib import Path

from clean.exclude_patterns import FULL_EXCLUDED_PATTERNS


CATEGORY_KEYWORDS = {
    "audio": {
        "audio",
        "mp3",
        "wav",
        "flac",
        "aac",
        "m4a",
        "mutagen",
        "transcribe",
        "transcript",
        "speech",
        "tts",
        "whisper",
        "podcast",
        "lyrics",
    },
    "vids": {
        "video",
        "mp4",
        "mkv",
        "mov",
        "avi",
        "ffmpeg",
        "subtitle",
        "youtube",
        "clip",
        "frame",
        "shorts",
        "reel",
        "movie",
    },
    "img": {
        "image",
        "img",
        "png",
        "jpg",
        "jpeg",
        "gif",
        "thumbnail",
        "gallery",
        "upscale",
        "resize",
        "crop",
        "pil",
        "pillow",
        "dalle",
        "background",
        "sprite",
    },
    "docs": {
        "csv",
        "report",
        "inventory",
        "manifest",
        "docs",
        "markdown",
        "html",
        "pdf",
        "txt",
        "catalog",
        "index",
        "summary",
        "audit",
        "compare",
        "scan",
    },
}

CATEGORY_PRIORITY = ("audio", "vids", "img", "docs")
SKIP_PARTS = {
    ".git",
    ".pytest_cache",
    "__pycache__",
    ".claude",
    ".qwen",
    "audio",
    "docs",
    "img",
    "other",
    "outputs",
}


def should_skip(path: Path) -> bool:
    path_str = path.as_posix()
    if any(part in SKIP_PARTS for part in path.parts):
        return True
    return any(re.match(pattern, path_str) for pattern in FULL_EXCLUDED_PATTERNS)


def _tokenize(path: Path, content: str) -> list[str]:
    text = f"{path.as_posix()} {content}".lower()
    return re.findall(r"[a-z0-9_]+", text)


def classify_python_file(path: Path, content: str) -> str:
    tokens = _tokenize(path, content)
    counts = Counter(tokens)

    best_category = "other"
    best_score = 0

    for category in CATEGORY_PRIORITY:
        score = sum(counts.get(keyword, 0) for keyword in CATEGORY_KEYWORDS[category])
        if score > best_score:
            best_category = category
            best_score = score

    return best_category


def build_target_path(source: Path, category: str, clean_root: Path) -> Path:
    return clean_root / category / source.name


def resolve_target_collision(target: Path, source: Path) -> Path:
    if not target.exists():
        return target

    suffix = target.suffix
    stem = target.stem
    parent_hint = source.parent.name or "root"
    candidate = target.with_name(f"{parent_hint}__{stem}{suffix}")
    if not candidate.exists():
        return candidate

    counter = 2
    while True:
        candidate = target.with_name(f"{parent_hint}__{stem}_{counter}{suffix}")
        if not candidate.exists():
            return candidate
        counter += 1


def _read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def iter_repo_python_files(repo_root: Path) -> list[Path]:
    results: list[Path] = []
    for path in repo_root.rglob("*.py"):
        rel = path.relative_to(repo_root)
        if should_skip(rel):
            continue
        results.append(rel)
    return sorted(results)


def build_inventory(repo_root: Path, clean_root: Path) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for rel_path in iter_repo_python_files(repo_root):
        abs_path = repo_root / rel_path
        content = _read_text(abs_path)
        category = classify_python_file(rel_path, content)
        target = build_target_path(rel_path, category, clean_root)
        rows.append(
            {
                "source_path": rel_path.as_posix(),
                "category": category,
                "target_path": target.as_posix(),
            }
        )
    return rows


def filter_inventory_rows(rows: list[dict[str, str]], allowed_top_levels: set[str]) -> list[dict[str, str]]:
    if not allowed_top_levels:
        return list(rows)
    filtered = []
    for row in rows:
        top_level = Path(row["source_path"]).parts[0]
        if top_level in allowed_top_levels:
            filtered.append(row)
    return filtered


def write_inventory_csv(rows: list[dict[str, str]], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["source_path", "category", "target_path"])
        writer.writeheader()
        writer.writerows(rows)


def copy_inventory(rows: list[dict[str, str]], repo_root: Path) -> None:
    for row in rows:
        source = repo_root / row["source_path"]
        target = Path(row["target_path"])
        target.parent.mkdir(parents=True, exist_ok=True)
        target = resolve_target_collision(target, Path(row["source_path"]))
        shutil.copy2(source, target)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repo root to scan for .py files",
    )
    parser.add_argument(
        "--clean-root",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="clean workspace root containing audio/docs/img/other/outputs",
    )
    parser.add_argument(
        "--csv-output",
        type=Path,
        default=None,
        help="Optional CSV output path (defaults to clean/outputs/python-sort-<timestamp>.csv)",
    )
    parser.add_argument(
        "--copy",
        action="store_true",
        help="Copy files into clean/<category>/ after generating the inventory",
    )
    args = parser.parse_args()

    csv_output = args.csv_output
    if csv_output is None:
        timestamp = datetime.now().strftime("%m-%d-%H-%M")
        csv_output = args.clean_root / "outputs" / f"python-sort-{timestamp}.csv"

    rows = build_inventory(args.repo_root, args.clean_root)
    write_inventory_csv(rows, csv_output)
    if args.copy:
        copy_inventory(rows, args.repo_root)

    print(f"Wrote {len(rows)} rows to {csv_output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
