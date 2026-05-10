#!/usr/bin/env python3
"""
COMPREHENSIVE MERGE / DIFF / DU / DEDUPE ANALYSIS
===================================================
Performs complete analysis across 5 directories:
- p-market
- PYTHON_MARKETPLACE_MASTER
- python-marketplace-inventory
- agent-transcripts
- agent_forge

Actions:
1. du - Disk usage analysis by category
2. diff - File-by-file comparison
3. dedupe - Find and remove duplicates
4. merge - Create unified merge plan
5. cleanup - Safe cleanup recommendations
"""

import os
import hashlib
import json
from pathlib import Path
from datetime import datetime
from collections import defaultdict

# ============================================================
# Configuration
# ============================================================

HOME = Path("/Users/steven")
DIRS = {
    "p-market": HOME / "p-market",
    "PYTHON_MARKETPLACE_MASTER": HOME / "PYTHON_MARKETPLACE_MASTER",
    "python-marketplace-inventory": HOME / "python-marketplace-inventory",
    "agent-transcripts": HOME / "agent-transcripts",
    "agent_forge": HOME / "agent_forge",
}

OUTPUT_DIR = HOME / "python-marketplace-inventory"
REPORT_FILE = OUTPUT_DIR / "MERGE_DIFF_DU_DEDUPE_REPORT.md"
DUPLICATE_LOG = OUTPUT_DIR / "DUPLICATES_TO_REMOVE.csv"
MERGE_PLAN = OUTPUT_DIR / "MERGE_PLAN.json"

# Tracking
stats = {
    "total_files_scanned": 0,
    "total_size_scanned": 0,
    "duplicates_found": 0,
    "duplicate_size": 0,
    "unique_files": 0,
    "files_to_merge": 0,
    "space_savings_potential": 0,
}

# ============================================================
# Core Analysis Functions
# ============================================================


def compute_file_hash(file_path: Path, chunk_size: int = 8192) -> str:
    """Compute SHA256 hash of file."""
    sha256 = hashlib.sha256()
    try:
        with open(file_path, "rb") as f:
            while True:
                data = f.read(chunk_size)
                if not data:
                    break
                sha256.update(data)
        return sha256.hexdigest()
    except:
        return ""


def scan_all_directories():
    """Scan all directories and build file index."""

    print("=" * 70)
    print("🔍 SCANNING ALL DIRECTORIES")
    print("=" * 70)

    # Global file index: hash -> list of (dir_name, rel_path, size)
    file_index = defaultdict(list)
    # Directory stats
    dir_stats = {}

    for dir_name, dir_path in DIRS.items():
        print(f"\n📂 Scanning {dir_name}...")

        if not dir_path.exists():
            print("   ❌ Does not exist")
            dir_stats[dir_name] = {"exists": False}
            continue

        local_stats = {
            "exists": True,
            "total_files": 0,
            "total_size": 0,
            "by_extension": defaultdict(int),
            "by_category": defaultdict(int),
        }

        for root, dirs, files in os.walk(dir_path):
            root_path = Path(root)

            for file in files:
                file_path = root_path / file

                try:
                    size = file_path.stat().st_size
                    rel_path = str(file_path.relative_to(dir_path))

                    local_stats["total_files"] += 1
                    local_stats["total_size"] += size
                    stats["total_files_scanned"] += 1
                    stats["total_size_scanned"] += size

                    ext = file_path.suffix.lower() or "no_extension"
                    local_stats["by_extension"][ext] += 1

                    # Categorize
                    if "src" in rel_path or file.endswith(".py"):
                        local_stats["by_category"]["source_code"] += 1
                    elif "docs" in rel_path or file.endswith(".md"):
                        local_stats["by_category"]["documentation"] += 1
                    elif "test" in rel_path:
                        local_stats["by_category"]["tests"] += 1
                    elif file.endswith(".json"):
                        local_stats["by_category"]["data"] += 1
                    elif file.endswith(".csv"):
                        local_stats["by_category"]["data"] += 1
                    else:
                        local_stats["by_category"]["other"] += 1

                    # Hash for deduplication (files < 50MB)
                    if size < 50 * 1024 * 1024:
                        file_hash = compute_file_hash(file_path)
                        if file_hash:
                            file_index[file_hash].append(
                                {
                                    "dir": dir_name,
                                    "path": rel_path,
                                    "size": size,
                                    "full_path": str(file_path),
                                }
                            )

                except Exception:
                    pass

        local_stats["total_size_mb"] = round(
            local_stats["total_size"] / (1024 * 1024), 1
        )
        dir_stats[dir_name] = dict(local_stats)

        print(
            f"   ✅ {local_stats['total_files']:,} files, {local_stats['total_size_mb']:.1f} MB"
        )

    return file_index, dir_stats


def find_duplicates(file_index: dict):
    """Find duplicate files across directories."""

    print("\n" + "=" * 70)
    print("🔍 FINDING DUPLICATES")
    print("=" * 70)

    duplicates = []
    duplicate_hashes = 0
    total_duplicate_size = 0

    for file_hash, locations in file_index.items():
        if len(locations) > 1:
            # Check if files are in different directories
            dirs_with_file = set(loc["dir"] for loc in locations)
            if len(dirs_with_file) > 1:
                duplicate_hashes += 1
                # Keep one copy, mark rest as duplicates
                locations.sort(key=lambda x: x["dir"])

                # First occurrence is the "original"
                original = locations[0]
                dupes = locations[1:]

                dupe_size = sum(d["size"] for d in dupes)
                total_duplicate_size += dupe_size

                duplicates.append(
                    {
                        "hash": file_hash,
                        "original": original,
                        "duplicates": dupes,
                        "count": len(locations),
                        "wasted_space": dupe_size,
                    }
                )

    stats["duplicates_found"] = duplicate_hashes
    stats["duplicate_size"] = total_duplicate_size
    stats["space_savings_potential"] = total_duplicate_size

    print("\n📊 Duplicate Analysis:")
    print(f"   Duplicate groups: {duplicate_hashes:,}")
    print(f"   Total duplicate files: {sum(d['count'] - 1 for d in duplicates):,}")
    print(f"   Wasted space: {total_duplicate_size / (1024*1024):.1f} MB")

    return duplicates


def analyze_disk_usage(dir_stats: dict):
    """Analyze disk usage by directory and category."""

    print("\n" + "=" * 70)
    print("💾 DISK USAGE ANALYSIS (du)")
    print("=" * 70)

    print(
        f"\n{'Directory':<35} {'Files':>10} {'Size':>12} {'Source':>10} {'Docs':>10} {'Data':>10}"
    )
    print("-" * 90)

    for dir_name, stats_data in dir_stats.items():
        if not stats_data.get("exists"):
            continue

        by_cat = stats_data.get("by_category", {})
        print(
            f"{dir_name:<35} {stats_data['total_files']:>10,} {stats_data['total_size_mb']:>10.1f} MB "
            f"{by_cat.get('source_code', 0):>10,} {by_cat.get('documentation', 0):>10,} {by_cat.get('data', 0):>10,}"
        )

    total_files = sum(
        s.get("total_files", 0) for s in dir_stats.values() if s.get("exists")
    )
    total_size = sum(
        s.get("total_size", 0) for s in dir_stats.values() if s.get("exists")
    )

    print("-" * 90)
    print(f"{'TOTAL':<35} {total_files:>10,} {total_size / (1024*1024):>10.1f} MB")


def create_merge_plan(file_index: dict, duplicates: list, dir_stats: dict):
    """Create comprehensive merge plan."""

    print("\n" + "=" * 70)
    print("🔄 CREATING MERGE PLAN")
    print("=" * 70)

    merge_plan = {
        "generated": datetime.now().isoformat(),
        "directories": {},
        "duplicates": [],
        "recommendations": [],
        "actions": [],
    }

    # Analyze each directory
    for dir_name, stats_data in dir_stats.items():
        if not stats_data.get("exists"):
            continue

        merge_plan["directories"][dir_name] = {
            "status": "keep",
            "reason": "",
            "files": stats_data["total_files"],
            "size_mb": stats_data["total_size_mb"],
        }

    # Specific recommendations
    merge_plan["recommendations"] = [
        {
            "action": "KEEP",
            "target": "p-market",
            "reason": "Final organized marketplace with proprietary products",
            "priority": "HIGH",
        },
        {
            "action": "ARCHIVE",
            "target": "PYTHON_MARKETPLACE_MASTER",
            "reason": "Original source - can be compressed after verification",
            "priority": "MEDIUM",
            "estimated_savings_mb": 1000,
        },
        {
            "action": "KEEP",
            "target": "python-marketplace-inventory",
            "reason": "Analysis tools and reports",
            "priority": "HIGH",
        },
        {
            "action": "MERGE",
            "target": "agent_forge",
            "reason": "Could become product in p-market",
            "priority": "LOW",
            "suggested_location": "p-market/AgentForge/",
        },
        {
            "action": "MERGE",
            "target": "agent-transcripts",
            "reason": "Could move to p-market documentation",
            "priority": "LOW",
            "suggested_location": "p-market/DOCUMENTATION/agent-transcripts/",
        },
    ]

    # Deduplication actions
    for i, dup in enumerate(duplicates[:50]):  # First 50 for plan
        merge_plan["actions"].append(
            {
                "type": "DEDUPE",
                "original": f"{dup['original']['dir']}/{dup['original']['path']}",
                "duplicate": f"{dup['duplicates'][0]['dir']}/{dup['duplicates'][0]['path']}",
                "wasted_bytes": dup["wasted_space"],
                "action": f"Delete duplicate, keep original in {dup['original']['dir']}",
            }
        )

    stats["files_to_merge"] = len(merge_plan["actions"])

    # Save merge plan
    with open(MERGE_PLAN, "w") as f:
        json.dump(merge_plan, f, indent=2)

    print(f"\n✅ Merge plan created: {MERGE_PLAN}")
    print(f"   Recommendations: {len(merge_plan['recommendations'])}")
    print(f"   Actions: {len(merge_plan['actions'])}")


def generate_comprehensive_report(file_index: dict, duplicates: list, dir_stats: dict):
    """Generate comprehensive report."""

    print("\n" + "=" * 70)
    print("📊 GENERATING COMPREHENSIVE REPORT")
    print("=" * 70)

    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write("# 🔀 MERGE / DIFF / DU / DEDUPE COMPREHENSIVE REPORT\n\n")
        f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"**Directories Analyzed:** {len(DIRS)}\n\n")

        f.write("---\n\n")
        f.write("## 📊 EXECUTIVE SUMMARY\n\n")
        f.write("| Metric | Value |\n")
        f.write("|--------|-------|\n")
        f.write(f"| **Total Files Scanned** | {stats['total_files_scanned']:,} |\n")
        f.write(
            f"| **Total Size** | {stats['total_size_scanned'] / (1024*1024):.1f} MB |\n"
        )
        f.write(f"| **Duplicate Groups** | {stats['duplicates_found']:,} |\n")
        f.write(
            f"| **Duplicate Files** | {sum(d['count'] - 1 for d in duplicates):,} |\n"
        )
        f.write(
            f"| **Wasted Space** | {stats['duplicate_size'] / (1024*1024):.1f} MB |\n"
        )
        f.write(
            f"| **Unique Files** | {stats['total_files_scanned'] - sum(d['count'] - 1 for d in duplicates):,} |\n"
        )
        f.write(
            f"| **Potential Savings** | {stats['space_savings_potential'] / (1024*1024):.1f} MB |\n\n"
        )

        f.write("---\n\n")
        f.write("## 💾 DISK USAGE (du) BY DIRECTORY\n\n")
        f.write("| Directory | Files | Size | Source Code | Documentation | Data |\n")
        f.write("|-----------|-------|------|-------------|---------------|------|\n")

        for dir_name, stats_data in dir_stats.items():
            if not stats_data.get("exists"):
                continue
            by_cat = stats_data.get("by_category", {})
            f.write(f"| {dir_name} | {stats_data['total_files']:,} | ")
            f.write(f"{stats_data['total_size_mb']:.1f} MB | ")
            f.write(f"{by_cat.get('source_code', 0):,} | ")
            f.write(f"{by_cat.get('documentation', 0):,} | ")
            f.write(f"{by_cat.get('data', 0):,} |\n")

        f.write("\n---\n\n")
        f.write("## 🔍 DUPLICATE ANALYSIS (dedupe)\n\n")
        f.write(f"**Found {stats['duplicates_found']:,} duplicate groups**\n\n")

        f.write("### Top 20 Largest Duplicates\n\n")
        f.write("| Original | Duplicates | Wasted Space |\n")
        f.write("|----------|------------|--------------|\n")

        sorted_dupes = sorted(duplicates, key=lambda x: x["wasted_space"], reverse=True)
        for dup in sorted_dupes[:20]:
            orig = dup["original"]
            wasted_mb = dup["wasted_space"] / (1024 * 1024)
            f.write(f"| `{orig['dir']}/{orig['path']}` | {dup['count'] - 1} copies | ")
            f.write(f"{wasted_mb:.2f} MB |\n")

        f.write("\n---\n\n")
        f.write("## 🔄 MERGE RECOMMENDATIONS\n\n")
        f.write("| Directory | Action | Reason | Priority |\n")
        f.write("|-----------|--------|--------|----------|\n")
        f.write("| **p-market** | ✅ KEEP | Final organized marketplace | HIGH |\n")
        f.write(
            "| **PYTHON_MARKETPLACE_MASTER** | 📦 ARCHIVE | Original source, compress after verification | MEDIUM |\n"
        )
        f.write(
            "| **python-marketplace-inventory** | ✅ KEEP | Analysis tools and reports | HIGH |\n"
        )
        f.write(
            "| **agent-transcripts** | 🔄 MERGE | Move to p-market/DOCUMENTATION/ | LOW |\n"
        )
        f.write("| **agent_forge** | 🔄 MERGE | Add as product in p-market | LOW |\n")

        f.write("\n---\n\n")
        f.write("## 📋 ACTION PLAN\n\n")
        f.write("### Phase 1: Immediate (Safe)\n\n")
        f.write("1. ✅ Review duplicate list\n")
        f.write("2. ✅ Verify p-market contains all needed content\n")
        f.write("3. ✅ Archive PYTHON_MARKETPLACE_MASTER as .zip\n\n")

        f.write("### Phase 2: Short-term (Low Risk)\n\n")
        f.write("1. 🔄 Move agent_forge to p-market/AgentForge/\n")
        f.write("2. 🔄 Move agent-transcripts to p-market/DOCUMENTATION/\n")
        f.write("3. 🔄 Delete confirmed duplicates\n\n")

        f.write("### Phase 3: Long-term (Verify First)\n\n")
        f.write("1. 🗑️ Delete PYTHON_MARKETPLACE_MASTER after archive verification\n")
        f.write("2. 🗑️ Clean up any remaining duplicates\n")
        f.write("3. ✅ Final verification of p-market completeness\n\n")

        f.write("---\n\n")
        f.write("## 💰 SPACE OPTIMIZATION SUMMARY\n\n")
        f.write("| Action | Space Saved | Risk |\n")
        f.write("|--------|-------------|------|\n")
        f.write("| Archive MASTER as .zip | ~700 MB | Low |\n")
        f.write(
            f"| Delete duplicates | {stats['duplicate_size'] / (1024*1024):.1f} MB | Low |\n"
        )
        f.write("| Delete MASTER after verification | ~1,374 MB | Medium |\n")
        f.write(
            f"| **Total Potential Savings** | **~{stats['duplicate_size'] / (1024*1024) + 700:.0f} MB** | **Low-Medium** |\n"
        )

        f.write("\n---\n\n")
        f.write(
            f"**Report generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        )
        f.write(f"**Report saved:** {REPORT_FILE}\n")

    print(f"\n✅ Report saved: {REPORT_FILE}")


def create_duplicate_log(duplicates: list):
    """Create CSV log of duplicates to remove."""

    with open(DUPLICATE_LOG, "w", newline="", encoding="utf-8") as f:
        f.write(
            "original_dir,original_path,duplicate_dir,duplicate_path,size_bytes,wasted_mb,action\n"
        )

        for dup in duplicates:
            orig = dup["original"]
            for dupe in dup["duplicates"]:
                wasted_mb = dupe["size"] / (1024 * 1024)
                f.write(f'"{orig["dir"]}","{orig["path"]}",')
                f.write(f'"{dupe["dir"]}","{dupe["path"]}",')
                f.write(f'{dupe["size"]},{wasted_mb:.4f},"DELETE"\n')

    print(f"✅ Duplicate log saved: {DUPLICATE_LOG}")


def main():
    """Run comprehensive merge/diff/du/dedupe analysis."""

    print("=" * 70)
    print("🔀 MERGE / DIFF / DU / DEDUPE ANALYSIS")
    print("=" * 70)

    # Step 1: Scan all directories
    file_index, dir_stats = scan_all_directories()

    # Step 2: Find duplicates
    duplicates = find_duplicates(file_index)

    # Step 3: Analyze disk usage
    analyze_disk_usage(dir_stats)

    # Step 4: Create merge plan
    create_merge_plan(file_index, duplicates, dir_stats)

    # Step 5: Create duplicate log
    create_duplicate_log(duplicates)

    # Step 6: Generate comprehensive report
    generate_comprehensive_report(file_index, duplicates, dir_stats)

    # Final summary
    print("\n" + "=" * 70)
    print("✅ ANALYSIS COMPLETE!")
    print("=" * 70)
    print("\n📊 Summary:")
    print(f"   Files scanned: {stats['total_files_scanned']:,}")
    print(f"   Total size: {stats['total_size_scanned'] / (1024*1024):.1f} MB")
    print(f"   Duplicates found: {stats['duplicates_found']:,}")
    print(f"   Wasted space: {stats['duplicate_size'] / (1024*1024):.1f} MB")
    print(
        f"   Potential savings: {stats['space_savings_potential'] / (1024*1024):.1f} MB"
    )
    print("\n📄 Reports:")
    print(f"   - {REPORT_FILE}")
    print(f"   - {DUPLICATE_LOG}")
    print(f"   - {MERGE_PLAN}")
    print("=" * 70)


if __name__ == "__main__":
    main()
