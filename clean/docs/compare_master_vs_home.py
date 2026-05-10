#!/usr/bin/env python3
"""
ADVANCED COMPARISON AGENT - MASTER vs ENTIRE HOME
===================================================
Compares PYTHON_MARKETPLACE_MASTER against entire ~/ to find:
- Valuable content NOT yet in MASTER
- Duplicate content across directories
- Missing marketplace-ready files
- Recommendations for consolidation

Uses advanced filtering to focus on monetizable content.
"""

import argparse
import json
import os
import hashlib
from pathlib import Path
from datetime import datetime
from collections import defaultdict
from typing import Optional

# ============================================================
# Configuration
# ============================================================

HOME = Path("/Users/steven")
MASTER_DIR = HOME / "PYTHON_MARKETPLACE_MASTER"
TIER_A_PATHS_JSON = MASTER_DIR / "DOCUMENTATION" / "tier_a_scan_paths.json"
TIER_B_PATHS_JSON = MASTER_DIR / "DOCUMENTATION" / "tier_b_scan_paths.json"

# Directories to EXCLUDE (system/cache/dependency files)
EXCLUDE_DIRS = {
    # System
    "Library",
    "Applications",
    "Public",
    "Movies",
    "Music",
    "Pictures",
    "Desktop",
    ".Trash",
    # Package managers & dependencies
    "node_modules",
    ".nvm",
    ".npm",
    ".npm-global",
    ".cargo",
    ".rustup",
    ".rbenv",
    ".bun",
    ".bundle",
    ".gem",
    ".mamba",
    ".pixi",
    ".conda",
    ".oh-my-zsh",
    "google-cloud-sdk",
    # Virtual environments
    ".venv",
    ".venv_dev",
    "site-packages",
    "dist-packages",
    # Cache/Build
    ".cache",
    "build",
    "dist",
    ".eggs",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".tox",
    ".nox",
    # IDE/Editor extensions
    ".vscode/extensions",
    ".cursor/extensions",
    ".local/share/uv",
    # Docker/Containers
    ".docker",
    # SSH/Security
    ".ssh",
    ".gnupg",
    ".secrets",
    # Logs/Backups
    "backups",
    "logs",
    ".update_logs",
    # Browser data
    "chromium",
    # Already in MASTER
    "PYTHON_MARKETPLACE_MASTER",
    "python-marketplace-inventory",
}

# File extensions we care about (monetizable content)
VALUABLE_EXTENSIONS = {
    ".py": "Python Script",
    ".sh": "Shell Script",
    ".bash": "Bash Script",
    ".zsh": "Zsh Script",
    ".js": "JavaScript",
    ".ts": "TypeScript",
    ".jsx": "React JS",
    ".tsx": "React TS",
    ".html": "HTML",
    ".htm": "HTML",
    ".css": "CSS",
    ".scss": "SCSS",
    ".json": "JSON Data",
    ".yaml": "YAML",
    ".yml": "YAML",
    ".toml": "TOML",
    ".md": "Markdown",
    ".txt": "Text",
    ".csv": "CSV Data",
    ".sql": "SQL",
    ".ipynb": "Jupyter Notebook",
    ".xml": "XML",
    ".jinja": "Jinja Template",
    ".jinja2": "Jinja2 Template",
}

# ============================================================
# Analysis Functions
# ============================================================


def get_file_hash(file_path: Path) -> str:
    """Get MD5 hash for deduplication."""
    try:
        hasher = hashlib.md5()
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                hasher.update(chunk)
        return hasher.hexdigest()
    except:
        return ""


def should_exclude_dir(dir_name: str, dir_path: Path) -> bool:
    """Check if directory should be excluded."""
    if dir_name in EXCLUDE_DIRS:
        return True

    path_str = str(dir_path)
    for pattern in EXCLUDE_DIRS:
        if pattern in path_str:
            return True

    return False


def scan_directory_for_valuable_files(dir_path: Path) -> dict:
    """Scan directory for valuable/monetizable files."""
    files = {}

    if not dir_path.exists():
        return files

    for root, dirs, filenames in os.walk(dir_path, topdown=True):
        root_path = Path(root)

        # Filter excluded directories
        dirs[:] = [d for d in dirs if not should_exclude_dir(d, root_path / d)]

        for filename in filenames:
            file_path = root_path / filename
            ext = file_path.suffix.lower()

            if ext in VALUABLE_EXTENSIONS:
                try:
                    rel_path = file_path.relative_to(dir_path)
                    file_size = file_path.stat().st_size
                    file_hash = get_file_hash(file_path)

                    files[str(rel_path)] = {
                        "full_path": str(file_path),
                        "size": file_size,
                        "hash": file_hash,
                        "extension": ext,
                        "file_type": VALUABLE_EXTENSIONS[ext],
                        "modified": datetime.fromtimestamp(
                            file_path.stat().st_mtime
                        ).strftime("%Y-%m-%d"),
                    }
                except Exception:
                    pass

    return files


def load_tier_a_paths():
    """Load Tier A queue from DOCUMENTATION/tier_a_scan_paths.json."""
    if not TIER_A_PATHS_JSON.is_file():
        raise FileNotFoundError(
            f"Tier A list not found: {TIER_A_PATHS_JSON}\n"
            "Create it from DOCUMENTATION/TIER_A_PACKAGE_QUEUE.md"
        )
    data = json.loads(TIER_A_PATHS_JSON.read_text(encoding="utf-8"))
    paths = data.get("paths") or []
    return [Path(p).expanduser() for p in paths]


def scan_tier_a_subtrees(bases):
    """
    Scan only given directories; keys are paths relative to HOME when possible
    (so overlap with full-home scan semantics).
    """
    merged: dict = {}
    for base in bases:
        if not base.is_dir():
            print(f"   ⚠️  Skip (not a directory): {base}")
            continue
        sub = scan_directory_for_valuable_files(base)
        for rel, info in sub.items():
            full = Path(info["full_path"])
            try:
                key = str(full.relative_to(HOME))
            except ValueError:
                key = f"{base.name}/{rel}"
            merged[key] = info
    return merged


def compare_master_vs_tier_a():
    """Compare MASTER against Tier A paths only (see tier_a_scan_paths.json)."""
    tier_bases = load_tier_a_paths()
    print("=" * 70)
    print("🔍 TIER A COMPARISON - MASTER vs TIER A PATHS ONLY")
    print("=" * 70)
    print("\n📋 Tier A paths:")
    for p in tier_bases:
        print(f"   • {p}")

    print("\n📂 Scanning MASTER...")
    master_files = scan_directory_for_valuable_files(MASTER_DIR)
    print(f"   ✅ Found {len(master_files):,} valuable files in MASTER")

    print("\n📂 Scanning Tier A subtrees only...")
    home_files = scan_tier_a_subtrees(tier_bases)
    print(f"   ✅ Found {len(home_files):,} valuable files under Tier A paths")

    master_hashes = {
        info["hash"]: rel_path
        for rel_path, info in master_files.items()
        if info["hash"]
    }

    not_in_master = []
    for rel_path, info in home_files.items():
        if info["hash"] and info["hash"] not in master_hashes:
            not_in_master.append({"rel_path": rel_path, "info": info})

    hash_locations = defaultdict(list)
    for rel_path, info in {**master_files, **home_files}.items():
        if info["hash"]:
            hash_locations[info["hash"]].append(rel_path)
    duplicates = {h: locs for h, locs in hash_locations.items() if len(locs) > 1}

    missing_by_dir = defaultdict(list)
    for item in not_in_master:
        top = (
            item["rel_path"].split("/")[0]
            if "/" in item["rel_path"]
            else item["rel_path"]
        )
        missing_by_dir[top].append(item)
    missing_by_dir = dict(
        sorted(missing_by_dir.items(), key=lambda x: len(x[1]), reverse=True)
    )

    missing_by_type = defaultdict(int)
    for item in not_in_master:
        missing_by_type[item["info"]["file_type"]] += 1

    total_missing_size = sum(item["info"]["size"] for item in not_in_master)

    print("\n" + "=" * 70)
    print("📊 TIER A RESULTS")
    print("=" * 70)
    print(f"\n📁 MASTER contains: {len(master_files):,} valuable files")
    print(f"📁 Tier A scanned: {len(home_files):,} valuable files")
    print(
        f"🆕 NOT in MASTER (by content hash): {len(not_in_master):,} files "
        f"({total_missing_size / (1024 * 1024):.1f} MB)"
    )
    print(f"🔄 Duplicate content hashes: {len(duplicates)}")

    print("\n📂 Top Tier-A roots with content NOT in MASTER:")
    for dir_name, items in list(missing_by_dir.items())[:20]:
        dir_size = sum(item["info"]["size"] for item in items)
        print(f"   {dir_name:40s} {len(items):,} files ({dir_size / 1024:.1f} KB)")

    report_path = MASTER_DIR / "HOME_COMPARISON_REPORT_TIER_A.md"
    generate_comparison_report(
        master_files,
        home_files,
        not_in_master,
        duplicates,
        missing_by_dir,
        missing_by_type,
        report_path=report_path,
        title="MASTER vs TIER A PATHS (Tier A queue only)",
        intro_note=(
            "Scoped scan: only directories listed in "
            "`DOCUMENTATION/tier_a_scan_paths.json`. "
            "See `DOCUMENTATION/TIER_A_PACKAGE_QUEUE.md`."
        ),
    )
    return not_in_master, duplicates


def load_tier_b_paths():
    """Load Tier B (missed-home) queue from DOCUMENTATION/tier_b_scan_paths.json."""
    if not TIER_B_PATHS_JSON.is_file():
        raise FileNotFoundError(
            f"Tier B list not found: {TIER_B_PATHS_JSON}\n"
            "Create it from DOCUMENTATION/HOME_MISSED_PRODUCTS_ANALYSIS.md / SELLABLE_HOME_QUEUE/"
        )
    data = json.loads(TIER_B_PATHS_JSON.read_text(encoding="utf-8"))
    paths = data.get("paths") or []
    return [Path(p).expanduser() for p in paths]


def compare_master_vs_tier_b():
    """Compare MASTER against Tier B paths only (see tier_b_scan_paths.json)."""
    tier_bases = load_tier_b_paths()
    print("=" * 70)
    print("🔍 TIER B COMPARISON - MASTER vs MISSED-HOME PATHS ONLY")
    print("=" * 70)
    print("\n📋 Tier B paths:")
    for p in tier_bases:
        print(f"   • {p}")

    print("\n📂 Scanning MASTER...")
    master_files = scan_directory_for_valuable_files(MASTER_DIR)
    print(f"   ✅ Found {len(master_files):,} valuable files in MASTER")

    print("\n📂 Scanning Tier B subtrees only...")
    home_files = scan_tier_a_subtrees(tier_bases)
    print(f"   ✅ Found {len(home_files):,} valuable files under Tier B paths")

    master_hashes = {
        info["hash"]: rel_path
        for rel_path, info in master_files.items()
        if info["hash"]
    }

    not_in_master = []
    for rel_path, info in home_files.items():
        if info["hash"] and info["hash"] not in master_hashes:
            not_in_master.append({"rel_path": rel_path, "info": info})

    hash_locations = defaultdict(list)
    for rel_path, info in {**master_files, **home_files}.items():
        if info["hash"]:
            hash_locations[info["hash"]].append(rel_path)
    duplicates = {h: locs for h, locs in hash_locations.items() if len(locs) > 1}

    missing_by_dir = defaultdict(list)
    for item in not_in_master:
        top = (
            item["rel_path"].split("/")[0]
            if "/" in item["rel_path"]
            else item["rel_path"]
        )
        missing_by_dir[top].append(item)
    missing_by_dir = dict(
        sorted(missing_by_dir.items(), key=lambda x: len(x[1]), reverse=True)
    )

    missing_by_type = defaultdict(int)
    for item in not_in_master:
        missing_by_type[item["info"]["file_type"]] += 1

    total_missing_size = sum(item["info"]["size"] for item in not_in_master)

    print("\n" + "=" * 70)
    print("📊 TIER B RESULTS")
    print("=" * 70)
    print(f"\n📁 MASTER contains: {len(master_files):,} valuable files")
    print(f"📁 Tier B scanned: {len(home_files):,} valuable files")
    print(
        f"🆕 NOT in MASTER (by content hash): {len(not_in_master):,} files "
        f"({total_missing_size / (1024 * 1024):.1f} MB)"
    )
    print(f"🔄 Duplicate content hashes: {len(duplicates)}")

    print("\n📂 Top Tier-B roots with content NOT in MASTER:")
    for dir_name, items in list(missing_by_dir.items())[:20]:
        dir_size = sum(item["info"]["size"] for item in items)
        print(f"   {dir_name:40s} {len(items):,} files ({dir_size / 1024:.1f} KB)")

    report_path = MASTER_DIR / "HOME_COMPARISON_REPORT_TIER_B.md"
    generate_comparison_report(
        master_files,
        home_files,
        not_in_master,
        duplicates,
        missing_by_dir,
        missing_by_type,
        report_path=report_path,
        title="MASTER vs TIER B PATHS (missed-home queue)",
        intro_note=(
            "Scoped scan: directories listed in "
            "`DOCUMENTATION/tier_b_scan_paths.json`. "
            "See `SELLABLE_HOME_QUEUE/README.md` and "
            "`DOCUMENTATION/HOME_MISSED_PRODUCTS_ANALYSIS.md`."
        ),
    )
    return not_in_master, duplicates


def compare_master_vs_home():
    """Compare MASTER against entire home directory."""

    print("=" * 70)
    print("🔍 ADVANCED COMPARISON - MASTER vs ENTIRE HOME")
    print("=" * 70)

    # Scan MASTER
    print("\n📂 Scanning MASTER...")
    master_files = scan_directory_for_valuable_files(MASTER_DIR)
    print(f"   ✅ Found {len(master_files):,} valuable files in MASTER")

    # Scan entire home
    print("\n📂 Scanning entire home directory...")
    home_files = scan_directory_for_valuable_files(HOME)
    print(f"   ✅ Found {len(home_files):,} valuable files in ~/")

    # Create hash sets for comparison
    master_hashes = {
        info["hash"]: rel_path
        for rel_path, info in master_files.items()
        if info["hash"]
    }
    home_hashes = {
        info["hash"]: rel_path for rel_path, info in home_files.items() if info["hash"]
    }

    # Find files NOT in MASTER
    not_in_master = []
    for rel_path, info in home_files.items():
        if info["hash"] and info["hash"] not in master_hashes:
            not_in_master.append(
                {
                    "rel_path": rel_path,
                    "info": info,
                }
            )

    # Find duplicates (same content in multiple places)
    hash_locations = defaultdict(list)
    for rel_path, info in {**master_files, **home_files}.items():
        if info["hash"]:
            hash_locations[info["hash"]].append(rel_path)

    duplicates = {h: locs for h, locs in hash_locations.items() if len(locs) > 1}

    # Categorize missing files by directory
    missing_by_dir = defaultdict(list)
    for item in not_in_master:
        dir_name = item["rel_path"].split("/")[0] if "/" in item["rel_path"] else "root"
        missing_by_dir[dir_name].append(item)

    # Sort by file count
    missing_by_dir = dict(
        sorted(missing_by_dir.items(), key=lambda x: len(x[1]), reverse=True)
    )

    # Calculate totals
    total_missing_size = sum(item["info"]["size"] for item in not_in_master)

    # Print summary
    print("\n" + "=" * 70)
    print("📊 COMPARISON RESULTS")
    print("=" * 70)

    print(f"\n📁 MASTER contains: {len(master_files):,} valuable files")
    print(f"📁 Home contains: {len(home_files):,} valuable files")
    print(
        f"🆕 NOT in MASTER: {len(not_in_master):,} files ({total_missing_size / (1024*1024):.1f} MB)"
    )
    print(f"🔄 Duplicates found: {len(duplicates)} content hashes")

    # Top directories with missing files
    print("\n📂 Top Directories with Content NOT in MASTER:")
    for dir_name, items in list(missing_by_dir.items())[:20]:
        dir_size = sum(item["info"]["size"] for item in items)
        print(f"   {dir_name:40s} {len(items):,} files ({dir_size / 1024:.1f} KB)")

    # File type breakdown of missing
    missing_by_type = defaultdict(int)
    for item in not_in_master:
        missing_by_type[item["info"]["file_type"]] += 1

    print("\n📄 Missing Files by Type:")
    for ftype, count in sorted(
        missing_by_type.items(), key=lambda x: x[1], reverse=True
    )[:15]:
        print(f"   {ftype:30s} {count:,}")

    # Generate report
    generate_comparison_report(
        master_files,
        home_files,
        not_in_master,
        duplicates,
        missing_by_dir,
        missing_by_type,
        report_path=MASTER_DIR / "HOME_COMPARISON_REPORT.md",
        title="MASTER vs ENTIRE HOME",
        intro_note="Full home scan (excluding EXCLUDE_DIRS). Focused scans: `--tier-a` or `--tier-b`.",
    )

    return not_in_master, duplicates


def generate_comparison_report(
    master_files,
    home_files,
    not_in_master,
    duplicates,
    missing_by_dir,
    missing_by_type,
    report_path: Optional[Path] = None,
    title: str = "MASTER vs ENTIRE HOME",
    intro_note: str = "",
):
    """Generate comprehensive comparison report."""

    if report_path is None:
        report_path = MASTER_DIR / "HOME_COMPARISON_REPORT.md"

    with open(report_path, "w", encoding="utf-8") as f:
        f.write(f"# 🔍 {title} - COMPARISON REPORT\n\n")
        f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        if intro_note:
            f.write(f"**Scope:** {intro_note}\n\n")

        f.write("---\n\n")
        f.write("## 📊 EXECUTIVE SUMMARY\n\n")
        f.write("| Metric | Value |\n")
        f.write("|--------|-------|\n")
        f.write(f"| **Files in MASTER** | {len(master_files):,} |\n")
        f.write(f"| **Files in Home** | {len(home_files):,} |\n")
        f.write(f"| **NOT in MASTER** | {len(not_in_master):,} |\n")
        f.write(
            f"| **Missing Size** | {sum(i['info']['size'] for i in not_in_master) / (1024*1024):.1f} MB |\n"
        )
        f.write(f"| **Duplicate Content Hashes** | {len(duplicates)} |\n\n")

        f.write("---\n\n")
        f.write("## 📂 CONTENT NOT IN MASTER - BY DIRECTORY\n\n")

        for dir_name, items in list(missing_by_dir.items())[:30]:
            dir_size = sum(item["info"]["size"] for item in items)

            f.write(
                f"### {dir_name} ({len(items):,} files, {dir_size / 1024:.1f} KB)\n\n"
            )
            f.write("| File | Type | Size | Modified |\n")
            f.write("|------|------|------|----------|\n")

            # Sort by size (largest first)
            sorted_items = sorted(items, key=lambda x: x["info"]["size"], reverse=True)

            for item in sorted_items[:20]:  # Show top 20
                info = item["info"]
                f.write(f"| `{item['rel_path'].split('/')[-1]}` | ")
                f.write(f"{info['file_type']} | ")
                f.write(f"{info['size'] / 1024:.1f} KB | ")
                f.write(f"{info['modified']} |\n")

            if len(sorted_items) > 20:
                f.write(f"\n... and {len(sorted_items) - 20} more files\n")

            f.write("\n")

        f.write("---\n\n")
        f.write("## 📄 MISSING FILES BY TYPE\n\n")
        f.write("| File Type | Count |\n")
        f.write("|-----------|-------|\n")
        for ftype, count in sorted(
            missing_by_type.items(), key=lambda x: x[1], reverse=True
        ):
            f.write(f"| {ftype} | {count:,} |\n")

        f.write("\n---\n\n")
        f.write("## 🔄 DUPLICATE CONTENT\n\n")

        f.write(f"Found {len(duplicates)} content hashes with duplicates:\n\n")
        f.write("| Content Hash | Locations |\n")
        f.write("|--------------|-----------|\n")

        for hash_val, locations in list(duplicates.items())[:20]:
            locs_str = ", ".join([f"`{loc.split('/')[-1]}`" for loc in locations[:3]])
            if len(locations) > 3:
                locs_str += f" (+{len(locations)-3} more)"
            f.write(f"| `{hash_val[:12]}...` | {locs_str} |\n")

        f.write("\n---\n\n")
        f.write("## 🎯 RECOMMENDATIONS\n\n")

        f.write("### High-Priority Directories to Review:\n\n")

        # Identify high-value directories
        high_value_dirs = [
            "pythons",
            "MasterxEo",
            "MarketMaster",
            "github",
            "Development",
            "scripts",
            "ice-tracker",
            "upWork",
            "AutoTagger",
            "iterm2",
            "grok",
            "kimi",
            "Sora",
        ]

        for dir_name in high_value_dirs:
            if dir_name in missing_by_dir:
                items = missing_by_dir[dir_name]
                dir_size = sum(item["info"]["size"] for item in items)
                f.write(
                    f"- **{dir_name}**: {len(items):,} files ({dir_size / 1024:.1f} KB) - Review and add to MASTER\n"
                )

        f.write("\n### Actions:\n\n")
        f.write("1. Review directories above for marketplace-ready content\n")
        f.write("2. Copy valuable files to appropriate MASTER categories\n")
        f.write("3. Remove duplicates to save space\n")
        f.write("4. Re-run comparison to verify completeness\n\n")

        f.write("---\n\n")
        f.write(
            f"**Report generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        )
        f.write(f"**Report saved:** {report_path}\n")

    print(f"\n📄 Full report saved: {report_path}")


def main():
    """Run comparison."""
    parser = argparse.ArgumentParser(
        description="Compare PYTHON_MARKETPLACE_MASTER to home (full, Tier A, or Tier B)."
    )
    parser.add_argument(
        "--tier-a",
        action="store_true",
        help="Scan only paths in DOCUMENTATION/tier_a_scan_paths.json (low noise).",
    )
    parser.add_argument(
        "--tier-b",
        action="store_true",
        help="Scan only paths in DOCUMENTATION/tier_b_scan_paths.json (missed-home queue).",
    )
    args = parser.parse_args()

    if args.tier_a and args.tier_b:
        parser.error("Use only one of --tier-a or --tier-b")

    if args.tier_a:
        not_in_master, duplicates = compare_master_vs_tier_a()
        report = MASTER_DIR / "HOME_COMPARISON_REPORT_TIER_A.md"
    elif args.tier_b:
        not_in_master, duplicates = compare_master_vs_tier_b()
        report = MASTER_DIR / "HOME_COMPARISON_REPORT_TIER_B.md"
    else:
        not_in_master, duplicates = compare_master_vs_home()
        report = MASTER_DIR / "HOME_COMPARISON_REPORT.md"

    print("\n" + "=" * 70)
    print("✅ COMPARISON COMPLETE!")
    print("=" * 70)
    print(f"\n📄 Report: {report}")
    print("=" * 70)


if __name__ == "__main__":
    main()
