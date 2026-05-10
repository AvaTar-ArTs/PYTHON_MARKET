#!/usr/bin/env python3
"""Multi-stage Python inventory workflow for the clean/ workspace."""

from __future__ import annotations

import argparse
import ast
import csv
import hashlib
import json
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from typing import Iterable

from clean.python_sorter import build_inventory, copy_inventory


STATE_PATH = Path(__file__).resolve().parent / "outputs" / "python-workflow-last.json"


def timestamp_slug() -> str:
    return datetime.now().strftime("%m-%d-%H-%M")


def ensure_outputs_dir(clean_root: Path) -> Path:
    outputs = clean_root / "outputs"
    outputs.mkdir(parents=True, exist_ok=True)
    return outputs


def write_csv(path: Path, rows: list[dict], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def load_state() -> dict:
    if STATE_PATH.exists():
        return json.loads(STATE_PATH.read_text(encoding="utf-8"))
    return {}


def save_state(payload: dict) -> None:
    write_json(STATE_PATH, payload)


def latest_matching_file(directory: Path, pattern: str) -> Path | None:
    matches = sorted(directory.glob(pattern), key=lambda p: p.stat().st_mtime, reverse=True)
    return matches[0] if matches else None


def build_toc_summary(rows: list[dict[str, str]]) -> dict:
    category_counts = Counter()
    top_level_counts = Counter()
    for row in rows:
        category_counts[row["category"]] += 1
        source_path = Path(row["source_path"])
        top_level = source_path.parts[0] if source_path.parts else "."
        top_level_counts[top_level] += 1
    return {
        "total_files": len(rows),
        "category_counts": dict(category_counts),
        "top_level_counts": dict(top_level_counts),
    }


def write_toc_markdown(path: Path, summary: dict, rows: list[dict[str, str]]) -> None:
    lines = [
        "# Python TOC Scan",
        "",
        f"- Total files: {summary['total_files']}",
        "",
        "## Categories",
    ]
    for category, count in sorted(summary["category_counts"].items()):
        lines.append(f"- {category}: {count}")
    lines.extend(["", "## Top-Level Folders"])
    for top, count in sorted(summary["top_level_counts"].items()):
        lines.append(f"- {top}: {count}")
    lines.extend(["", "## Sample Paths"])
    for row in rows[:25]:
        lines.append(f"- `{row['source_path']}` -> `{row['category']}`")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def md5_file(path: Path) -> str:
    h = hashlib.md5()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def analyze_python_text(content: str) -> dict[str, int]:
    import_count = 0
    function_count = 0
    class_count = 0
    try:
        tree = ast.parse(content)
    except SyntaxError:
        return {
            "import_count": 0,
            "function_count": 0,
            "class_count": 0,
            "parse_ok": 0,
        }

    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            import_count += 1
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            function_count += 1
        elif isinstance(node, ast.ClassDef):
            class_count += 1
    return {
        "import_count": import_count,
        "function_count": function_count,
        "class_count": class_count,
        "parse_ok": 1,
    }


def enrich_python_file(source_abs: Path, source_rel: Path, category: str) -> dict[str, str]:
    content = source_abs.read_text(encoding="utf-8", errors="ignore")
    stats = analyze_python_text(content)
    size_bytes = source_abs.stat().st_size
    top_level = source_rel.parts[0] if source_rel.parts else "."
    parent_dir = source_rel.parent.as_posix() if source_rel.parent.as_posix() else "."
    return {
        "source_path": source_rel.as_posix(),
        "category": category,
        "basename": source_rel.name,
        "top_level_dir": top_level,
        "parent_dir": parent_dir,
        "size_bytes": str(size_bytes),
        "line_count": str(len(content.splitlines())),
        "md5": md5_file(source_abs),
        "sha256": sha256_file(source_abs),
        "import_count": str(stats["import_count"]),
        "function_count": str(stats["function_count"]),
        "class_count": str(stats["class_count"]),
        "parse_ok": str(stats["parse_ok"]),
    }


def build_duplicate_groups(rows: list[dict[str, str]]) -> list[dict[str, str | int]]:
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        grouped[row["md5"]].append(row)

    results = []
    for md5, items in grouped.items():
        if len(items) < 2:
            continue
        results.append(
            {
                "md5": md5,
                "sha256": items[0].get("sha256", ""),
                "count": len(items),
                "paths": " | ".join(item["source_path"] for item in items),
            }
        )
    return sorted(results, key=lambda item: (-int(item["count"]), str(item["md5"])))


def build_basename_collisions(rows: list[dict[str, str]]) -> list[dict[str, str | int]]:
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        grouped[row["basename"]].append(row)
    results = []
    for basename, items in grouped.items():
        if len(items) < 2:
            continue
        results.append(
            {
                "basename": basename,
                "count": len(items),
                "paths": " | ".join(item["source_path"] for item in items),
                "categories": " | ".join(sorted({item["category"] for item in items})),
            }
        )
    return sorted(results, key=lambda item: (-int(item["count"]), str(item["basename"])))


def prompt_for_directory(default: Path) -> Path:
    raw = input(f"Source directory to scan [{default}]: ").strip()
    return Path(raw).expanduser() if raw else default


def normalize_source_path(path: Path) -> Path:
    resolved = path.expanduser()
    if resolved.is_file():
        return resolved.parent
    return resolved


def prompt_for_source(default: Path) -> Path:
    raw = input(f"Source folder or file to scan [{default}]: ").strip()
    chosen = Path(raw).expanduser() if raw else default
    chosen = normalize_source_path(chosen)
    if not chosen.exists():
        raise FileNotFoundError(f"Source path does not exist: {chosen}")
    if not chosen.is_dir():
        raise NotADirectoryError(f"Source path is not a directory: {chosen}")
    return chosen


def run_stage1(repo_root: Path, clean_root: Path, copy: bool = True) -> dict:
    outputs = ensure_outputs_dir(clean_root)
    stamp = timestamp_slug()
    inventory_csv = outputs / f"python-toc-{stamp}.csv"
    summary_json = outputs / f"python-toc-{stamp}.json"
    summary_md = outputs / f"python-toc-{stamp}.md"

    rows = build_inventory(repo_root, clean_root)
    write_csv(inventory_csv, rows, ["source_path", "category", "target_path"])
    if copy:
        copy_inventory(rows, repo_root)

    summary = build_toc_summary(rows)
    write_json(summary_json, summary)
    write_toc_markdown(summary_md, summary, rows)

    state = {
        "repo_root": str(repo_root),
        "clean_root": str(clean_root),
        "stage1_csv": str(inventory_csv),
        "stage1_summary_json": str(summary_json),
        "stage1_summary_md": str(summary_md),
        "last_run_at": datetime.now().isoformat(timespec="seconds"),
    }
    save_state(state)
    return state


def run_stage2(repo_root: Path, clean_root: Path, stage1_csv: Path | None = None) -> dict:
    outputs = ensure_outputs_dir(clean_root)
    stamp = timestamp_slug()
    enriched_csv = outputs / f"python-deep-{stamp}.csv"

    if stage1_csv is None:
        state = load_state()
        stage1_from_state = state.get("stage1_csv")
        if stage1_from_state:
            stage1_csv = Path(stage1_from_state)
        else:
            stage1_csv = latest_matching_file(outputs, "python-toc-*.csv")
        if stage1_csv is None:
            stage1_csv = outputs / "repo-python-sort.csv"

    base_rows = read_csv(stage1_csv)
    enriched_rows = []
    for row in base_rows:
        source_rel = Path(row["source_path"])
        enriched_rows.append(enrich_python_file(repo_root / source_rel, source_rel, row["category"]))

    write_csv(
        enriched_csv,
        enriched_rows,
        [
            "source_path",
            "category",
            "basename",
            "top_level_dir",
            "parent_dir",
            "size_bytes",
            "line_count",
            "md5",
            "sha256",
            "import_count",
            "function_count",
            "class_count",
            "parse_ok",
        ],
    )

    state = load_state()
    state.update(
        {
            "repo_root": str(repo_root),
            "clean_root": str(clean_root),
            "stage2_csv": str(enriched_csv),
            "last_run_at": datetime.now().isoformat(timespec="seconds"),
        }
    )
    save_state(state)
    return state


def run_stage3(clean_root: Path, stage2_csv: Path | None = None) -> dict:
    outputs = ensure_outputs_dir(clean_root)
    stamp = timestamp_slug()
    duplicates_csv = outputs / f"python-duplicates-{stamp}.csv"
    collisions_csv = outputs / f"python-collisions-{stamp}.csv"

    if stage2_csv is None:
        state = load_state()
        stage2_from_state = state.get("stage2_csv")
        if stage2_from_state:
            stage2_csv = Path(stage2_from_state)
        else:
            stage2_csv = latest_matching_file(outputs, "python-deep-*.csv")
        if stage2_csv is None:
            raise FileNotFoundError("No stage2 CSV found. Run run2 first.")

    rows = read_csv(stage2_csv)
    dup_rows = build_duplicate_groups(rows)
    collision_rows = build_basename_collisions(rows)

    write_csv(duplicates_csv, dup_rows, ["md5", "sha256", "count", "paths"])
    write_csv(collisions_csv, collision_rows, ["basename", "count", "categories", "paths"])

    state = load_state()
    state.update(
        {
            "clean_root": str(clean_root),
            "stage3_duplicates_csv": str(duplicates_csv),
            "stage3_collisions_csv": str(collisions_csv),
            "last_run_at": datetime.now().isoformat(timespec="seconds"),
        }
    )
    save_state(state)
    return state


def _default_repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def _default_clean_root() -> Path:
    return Path(__file__).resolve().parent


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("run1", "run2", "run3"))
    parser.add_argument("--repo-root", type=Path, default=None)
    parser.add_argument("--clean-root", type=Path, default=None)
    parser.add_argument("--no-copy", action="store_true", help="Do not copy files during run1")
    parser.add_argument("--input-csv", type=Path, default=None, help="Override stage input CSV")
    parser.add_argument("--prompt", action="store_true", help="Prompt for repo root before run1")
    args = parser.parse_args(list(argv) if argv is not None else None)

    repo_root = args.repo_root or _default_repo_root()
    clean_root = args.clean_root or _default_clean_root()

    if args.prompt:
        repo_root = prompt_for_source(repo_root)

    if args.stage == "run1":
        state = run_stage1(repo_root, clean_root, copy=not args.no_copy)
        print(f"run1 complete: {state['stage1_csv']}")
        return 0
    if args.stage == "run2":
        state = run_stage2(repo_root, clean_root, stage1_csv=args.input_csv)
        print(f"run2 complete: {state['stage2_csv']}")
        return 0
    state = run_stage3(clean_root, stage2_csv=args.input_csv)
    print(f"run3 complete: {state['stage3_duplicates_csv']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
