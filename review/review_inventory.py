#!/usr/bin/env python3
from __future__ import annotations
import csv
import ast
from pathlib import Path
from collections import defaultdict, Counter

BASE = Path("/Users/steven/python-inventory")
PROJECTS_CSV = BASE / "projects.csv"
PYFILES_CSV = BASE / "pyfiles.csv"
OUT_DIR = BASE / "review"
OUT_DIR.mkdir(parents=True, exist_ok=True)

SUMMARIES_CSV = OUT_DIR / "summaries.csv"
FUNCTIONS_CSV = OUT_DIR / "functions.csv"
AUDIT_CSV = OUT_DIR / "audit.csv"

README_NAMES = ["README", "README.md", "README.txt", "README.rst"]
LICENSE_NAMES = ["LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING"]

# Load projects
projects = []
with PROJECTS_CSV.open() as f:
    r = csv.DictReader(f)
    for row in r:
        projects.append(
            {
                "project_path": row["project_path"],
                "repo_root": row["repo_root"],
                "markers": row["markers"],
                "has_readme": row["has_readme"] == "True",
                "has_license": row["has_license"] == "True",
                "py_files_in_dir": int(row["py_files_in_dir"]),
            }
        )

# Sort project paths by length desc to match most specific
project_paths = sorted([p["project_path"] for p in projects], key=len, reverse=True)

# Map project -> files from pyfiles.csv
proj_files = defaultdict(list)
with PYFILES_CSV.open() as f:
    r = csv.DictReader(f)
    for row in r:
        path = row["file_path"]
        for root in project_paths:
            if path.startswith(root.rstrip("/") + "/"):
                proj_files[root].append(row)
                break

# Helper: read first non-empty line of README


def read_readme_title(project_path: str) -> str:
    p = Path(project_path)
    for name in README_NAMES:
        rp = p / name
        if rp.exists() and rp.is_file():
            try:
                for line in rp.read_text(errors="ignore").splitlines():
                    line = line.strip()
                    if line:
                        return line[:200]
            except Exception:
                pass
    # fallback to folder name
    return Path(project_path).name


# Build summaries
with SUMMARIES_CSV.open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(
        ["project_path", "title_or_summary", "repo_root", "markers", "py_files_total"]
    )
    for p in projects:
        root = p["project_path"]
        title = read_readme_title(root)
        total_py = len(proj_files.get(root, []))
        w.writerow([root, title, p["repo_root"], p["markers"], total_py])

# Functions + usage (approx)
with FUNCTIONS_CSV.open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(
        [
            "project_path",
            "file_path",
            "function_name",
            "kind",
            "lineno",
            "approx_calls_in_project",
        ]
    )

    for p in projects:
        root = p["project_path"]
        files = proj_files.get(root, [])
        # Skip projects with no files
        if not files:
            continue

        # Aggregate call counts per project
        call_counts = Counter()
        file_defs = []

        for row in files:
            file_path = row["file_path"]
            try:
                text = Path(file_path).read_text(errors="ignore")
            except Exception:
                continue

            # Skip huge files to avoid parse issues
            if len(text) > 2_000_000:
                continue

            try:
                tree = ast.parse(text)
            except Exception:
                continue

            # gather calls
            for node in ast.walk(tree):
                if isinstance(node, ast.Call):
                    fn = node.func
                    if isinstance(fn, ast.Name):
                        call_counts[fn.id] += 1
                    elif isinstance(fn, ast.Attribute):
                        call_counts[fn.attr] += 1

            # gather defs
            for node in tree.body:
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    file_defs.append((file_path, node.name, "function", node.lineno))
                elif isinstance(node, ast.ClassDef):
                    for item in node.body:
                        if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                            file_defs.append(
                                (
                                    file_path,
                                    f"{node.name}.{item.name}",
                                    "method",
                                    item.lineno,
                                )
                            )

        for file_path, name, kind, lineno in file_defs:
            approx = call_counts.get(name.split(".")[-1], 0)
            w.writerow([root, file_path, name, kind, lineno, approx])

# Audit
with AUDIT_CSV.open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(
        [
            "project_path",
            "has_readme",
            "has_license",
            "py_files_total",
            "large_files_gt_200kb",
            "largest_file_path",
            "largest_file_size",
        ]
    )

    for p in projects:
        root = p["project_path"]
        files = proj_files.get(root, [])
        total_py = len(files)
        large = 0
        largest_path = ""
        largest_size = 0
        for row in files:
            try:
                size = int(row["size_bytes"])
            except Exception:
                size = 0
            if size > 200_000:
                large += 1
            if size > largest_size:
                largest_size = size
                largest_path = row["file_path"]
        w.writerow(
            [
                root,
                p["has_readme"],
                p["has_license"],
                total_py,
                large,
                largest_path,
                largest_size,
            ]
        )
