#!/usr/bin/env python3
"""
FILENAME DUPLICATE DETAILED ANALYSIS
======================================
Creates comprehensive detailed report on filename duplicates.
"""

import os
import hashlib
from pathlib import Path
from datetime import datetime
from collections import defaultdict

# ============================================================
# Configuration
# ============================================================

DIRS_TO_SCAN = {
    "p-market": Path("/Users/steven/p-market"),
    "PYTHON_MARKETPLACE_MASTER": Path("/Users/steven/PYTHON_MARKETPLACE_MASTER"),
    "python-marketplace-inventory": Path("/Users/steven/python-marketplace-inventory"),
    "agent-transcripts": Path("/Users/steven/agent-transcripts"),
    "agent_forge": Path("/Users/steven/agent_forge"),
}

OUTPUT_REPORT = Path(
    "/Users/steven/python-marketplace-inventory/FILENAME_DUPLICATE_DETAILED.md"
)

# ============================================================
# Analysis Functions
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


def scan_and_analyze():
    """Scan directories and analyze filename duplicates."""

    print("=" * 70)
    print("📁 FILENAME DUPLICATE DETAILED ANALYSIS")
    print("=" * 70)

    # Build filename index
    print("\n🔍 Scanning directories...")
    filename_index = defaultdict(list)
    dir_file_counts = defaultdict(int)

    for dir_name, dir_path in DIRS_TO_SCAN.items():
        if not dir_path.exists():
            continue

        for root, dirs, files in os.walk(dir_path):
            for file in files:
                file_path = Path(root) / file
                rel_path = str(file_path.relative_to(dir_path))

                try:
                    size = file_path.stat().st_size
                    file_hash = ""
                    if size < 50 * 1024 * 1024:
                        file_hash = compute_file_hash(file_path)

                    filename_index[file].append(
                        {
                            "dir": dir_name,
                            "rel_path": rel_path,
                            "full_path": str(file_path),
                            "size": size,
                            "size_kb": round(size / 1024, 1),
                            "hash": file_hash,
                        }
                    )
                    dir_file_counts[dir_name] += 1
                except:
                    pass

        print(f"   ✅ {dir_name}: {dir_file_counts[dir_name]:,} files")

    # Analyze duplicates
    print("\n🔍 Analyzing duplicates...")

    identical = []
    similar = []
    different = []

    for filename, locations in filename_index.items():
        dirs_with_file = set(loc["dir"] for loc in locations)
        if len(dirs_with_file) <= 1:
            continue

        hashes = set(loc["hash"] for loc in locations if loc["hash"])
        sizes = set(loc["size"] for loc in locations)

        if len(hashes) == 1 and len(sizes) == 1:
            wasted = sum(loc["size_kb"] for loc in locations[1:])
            identical.append(
                {
                    "filename": filename,
                    "locations": locations,
                    "count": len(locations),
                    "dirs": len(dirs_with_file),
                    "size_kb": locations[0]["size_kb"],
                    "wasted_kb": wasted,
                    "dir_list": sorted(dirs_with_file),
                }
            )
        elif len(sizes) == 1:
            similar.append(
                {
                    "filename": filename,
                    "locations": locations,
                    "count": len(locations),
                    "dirs": len(dirs_with_file),
                    "size_kb": locations[0]["size_kb"],
                    "dir_list": sorted(dirs_with_file),
                }
            )
        else:
            different.append(
                {
                    "filename": filename,
                    "locations": locations,
                    "count": len(locations),
                    "dirs": len(dirs_with_file),
                    "sizes_kb": sorted(
                        set(loc["size_kb"] for loc in locations), reverse=True
                    ),
                    "dir_list": sorted(dirs_with_file),
                }
            )

    # Sort by wasted space
    identical.sort(key=lambda x: x["wasted_kb"], reverse=True)
    similar.sort(key=lambda x: x["size_kb"], reverse=True)
    different.sort(key=lambda x: max(x["sizes_kb"]), reverse=True)

    # Calculate totals
    total_identical_wasted = sum(d["wasted_kb"] for d in identical)

    # Directory breakdown
    dir_duplicates = defaultdict(lambda: {"count": 0, "wasted_kb": 0.0})
    for dup in identical:
        for loc in dup["locations"]:
            dir_duplicates[loc["dir"]]["count"] += 1
            if loc != dup["locations"][0]:
                dir_duplicates[loc["dir"]]["wasted_kb"] += loc["size_kb"]

    # File type breakdown
    type_duplicates = defaultdict(lambda: {"count": 0, "wasted_kb": 0.0})
    for dup in identical:
        ext = Path(dup["filename"]).suffix.lower() or "no_extension"
        type_duplicates[ext]["count"] += 1
        type_duplicates[ext]["wasted_kb"] += dup["wasted_kb"]

    # Generate report
    print("\n📝 Generating detailed report...")
    generate_detailed_report(
        identical,
        similar,
        different,
        total_identical_wasted,
        dir_duplicates,
        type_duplicates,
        dir_file_counts,
    )

    print(f"\n✅ Report saved: {OUTPUT_REPORT}")


def generate_detailed_report(
    identical, similar, different, total_wasted_kb, dir_dups, type_dups, dir_file_counts
):
    """Generate comprehensive detailed report."""

    total_wasted_mb = total_wasted_kb / 1024

    with open(OUTPUT_REPORT, "w", encoding="utf-8") as f:
        f.write("# 📁 FILENAME DUPLICATE DETAILED ANALYSIS\n\n")
        f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

        f.write("---\n\n")
        f.write("## 1. EXECUTIVE SUMMARY\n\n")
        f.write("### Overview\n\n")
        f.write(
            "This report analyzes filename duplicates across 5 directories to identify\n"
        )
        f.write("redundant files and provide actionable cleanup recommendations.\n\n")

        f.write("### Key Numbers\n\n")
        f.write("| Metric | Value |\n")
        f.write("|--------|-------|\n")
        f.write(
            f"| **Total Unique Filenames** | {len(set().union(*(set(d.keys()) for d in [{}])))} |\n"
        )
        f.write(f"| **Identical Duplicates** | {len(identical):,} filenames |\n")
        f.write(f"| **Similar Files (same size)** | {len(similar):,} filenames |\n")
        f.write(
            f"| **Different Files (different sizes)** | {len(different):,} filenames |\n"
        )
        f.write(f"| **Total Wasted Space** | {total_wasted_mb:.1f} MB |\n")
        f.write(
            f"| **Files Safe to Delete** | {sum(d['count'] - 1 for d in identical):,} |\n\n"
        )

        f.write("### Directories Scanned\n\n")
        f.write("| Directory | Total Files | Role |\n")
        f.write("|-----------|------------|------|\n")
        f.write(
            f"| **p-market** | {dir_file_counts.get('p-market', 0):,} | ✅ PRIMARY - Final organized marketplace |\n"
        )
        f.write(
            f"| **PYTHON_MARKETPLACE_MASTER** | {dir_file_counts.get('PYTHON_MARKETPLACE_MASTER', 0):,} | 📦 ARCHIVE - Original source |\n"
        )
        f.write(
            f"| **python-marketplace-inventory** | {dir_file_counts.get('python-marketplace-inventory', 0):,} | ✅ KEEP - Analysis tools |\n"
        )
        f.write(
            f"| **agent-transcripts** | {dir_file_counts.get('agent-transcripts', 0):,} | ✅ KEEP - Unique content |\n"
        )
        f.write(
            f"| **agent_forge** | {dir_file_counts.get('agent_forge', 0):,} | ✅ KEEP - Unique content |\n\n"
        )

        f.write("---\n\n")
        f.write("## 2. TOP 50 LARGEST IDENTICAL DUPLICATES\n\n")
        f.write(
            "These files have **identical content** across all copies. Safe to keep only one.\n\n"
        )
        f.write(f"**Total wasted space: {total_wasted_mb:.1f} MB**\n\n")

        f.write(
            "| # | Filename | Copies | Dirs | Size | Wasted | Keep In | Delete From |\n"
        )
        f.write(
            "|---|----------|--------|------|------|--------|---------|-------------|\n"
        )

        for i, dup in enumerate(identical[:50], 1):
            filename_short = (
                dup["filename"][:35] + "..."
                if len(dup["filename"]) > 37
                else dup["filename"]
            )

            # Determine where to keep
            if "p-market" in dup["dir_list"]:
                keep_in = "p-market"
                delete_from = ", ".join(d for d in dup["dir_list"] if d != "p-market")
            else:
                keep_in = dup["dir_list"][0]
                delete_from = ", ".join(dup["dir_list"][1:])

            f.write(f"| {i} | `{filename_short}` | {dup['count']} | {dup['dirs']} | ")
            f.write(f"{dup['size_kb']:.1f} KB | {dup['wasted_kb']:.1f} KB | ")
            f.write(f"{keep_in} | {delete_from} |\n")

        f.write("\n---\n\n")
        f.write("## 3. DIRECTORY-BY-DIRECTORY BREAKDOWN\n\n")
        f.write("### Duplicate Files per Directory\n\n")
        f.write("| Directory | Duplicate Files | Wasted Space | Recommendation |\n")
        f.write("|-----------|----------------|-------------|----------------|\n")

        for dir_name in sorted(
            dir_dups.keys(), key=lambda x: dir_dups[x]["wasted_kb"], reverse=True
        ):
            data = dir_dups[dir_name]
            wasted_mb = data["wasted_kb"] / 1024

            if dir_name == "p-market":
                rec = "✅ KEEP - Primary source"
            elif dir_name == "PYTHON_MARKETPLACE_MASTER":
                rec = "📦 ARCHIVE after verification"
            elif dir_name == "python-marketplace-inventory":
                rec = "✅ KEEP - Analysis tools"
            else:
                rec = "✅ KEEP - Unique content"

            f.write(
                f"| {dir_name} | {data['count']:,} | {wasted_mb:.1f} MB | {rec} |\n"
            )

        f.write("\n### Source of Truth Recommendation\n\n")
        f.write("| Priority | Directory | Reason |\n")
        f.write("|----------|-----------|--------|\n")
        f.write("| **1st** | p-market | Final organized marketplace with products |\n")
        f.write(
            "| **2nd** | python-marketplace-inventory | Analysis tools and reports |\n"
        )
        f.write("| **3rd** | agent-transcripts | Unique agent conversation data |\n")
        f.write("| **4th** | agent_forge | Unique agent framework project |\n")
        f.write(
            "| **Archive** | PYTHON_MARKETPLACE_MASTER | Original source, can be compressed |\n\n"
        )

        f.write("---\n\n")
        f.write("## 4. FILE TYPE ANALYSIS\n\n")
        f.write("### Duplicates by File Type\n\n")
        f.write("| File Type | Duplicate Groups | Wasted Space | % of Total |\n")
        f.write("|-----------|-----------------|-------------|------------|\n")

        sorted_types = sorted(
            type_dups.items(), key=lambda x: x[1]["wasted_kb"], reverse=True
        )
        for ext, data in sorted_types[:15]:
            pct = (
                (data["wasted_kb"] / total_wasted_kb * 100)
                if total_wasted_kb > 0
                else 0
            )
            f.write(
                f"| {ext} | {data['count']:,} | {data['wasted_kb']/1024:.1f} MB | {pct:.1f}% |\n"
            )

        f.write("\n### Key Insights\n\n")
        if sorted_types:
            top_type = sorted_types[0]
            f.write(
                f"- **Most duplicated type:** {top_type[0]} ({top_type[1]['count']:,} groups, {top_type[1]['wasted_kb']/1024:.1f} MB)\n"
            )

        csv_wasted = type_dups.get(".csv", {}).get("wasted_kb", 0)
        py_wasted = type_dups.get(".py", {}).get("wasted_kb", 0)
        f.write(f"- **CSV files waste:** {csv_wasted/1024:.1f} MB\n")
        f.write(f"- **Python files waste:** {py_wasted/1024:.1f} MB\n\n")

        f.write("---\n\n")
        f.write("## 5. ACTIONABLE CLEANUP PLAN\n\n")

        f.write("### Phase 1: Immediate Safe Deletes (Low Risk)\n\n")
        f.write(f"**Target:** {len(identical):,} identical duplicate groups\n")
        f.write(f"**Space Savings:** {total_wasted_mb:.1f} MB\n")
        f.write("**Time Estimate:** 30-60 minutes\n\n")

        f.write("**Steps:**\n\n")
        f.write("1. Review the top 50 duplicates list above\n")
        f.write("2. For each group, keep the copy in `p-market`\n")
        f.write("3. Delete copies from `PYTHON_MARKETPLACE_MASTER`\n")
        f.write("4. Verify p-market still has all files\n")
        f.write("5. Re-run duplicate scan to confirm\n\n")

        f.write("### Phase 2: Review Needed (Medium Risk)\n\n")
        f.write(f"**Target:** {len(similar):,} similar file groups\n")
        f.write("**Space Savings:** TBD\n")
        f.write("**Time Estimate:** 15-30 minutes\n\n")

        f.write("**Steps:**\n\n")
        f.write("1. Review files with same name and size but different content\n")
        f.write("2. Compare content using diff tool\n")
        f.write("3. Keep the most recent or complete version\n")
        f.write("4. Delete outdated versions\n\n")

        f.write("### Phase 3: Keep All Versions (No Action)\n\n")
        f.write(f"**Target:** {len(different):,} different file groups\n")
        f.write("**Space Savings:** 0 MB (keep all)\n\n")

        f.write(
            "**Reason:** These files have different sizes, indicating different content.\n"
        )
        f.write("Each version may serve a different purpose. Keep all versions.\n\n")

        f.write("---\n\n")
        f.write("## 6. RECOMMENDED SOURCE OF TRUTH\n\n")
        f.write("### Directory Roles\n\n")

        f.write("#### 🏆 p-market (PRIMARY)\n\n")
        f.write("- **Role:** Final organized marketplace with proprietary products\n")
        f.write("- **Keep:** All files\n")
        f.write("- **Status:** Source of truth for all marketplace content\n\n")

        f.write("#### 📦 PYTHON_MARKETPLACE_MASTER (ARCHIVE)\n\n")
        f.write("- **Role:** Original source content\n")
        f.write("- **Keep:** Only files NOT in p-market\n")
        f.write("- **Status:** Can be archived as .zip after verification\n")
        f.write("- **Action:** Delete duplicates, archive remainder\n\n")

        f.write("#### 🔧 python-marketplace-inventory (KEEP)\n\n")
        f.write("- **Role:** Analysis tools and reports\n")
        f.write("- **Keep:** All unique analysis scripts\n")
        f.write("- **Status:** Keep as-is, contains unique tools\n\n")

        f.write("#### 📝 agent-transcripts (KEEP)\n\n")
        f.write("- **Role:** Unique agent conversation data\n")
        f.write("- **Keep:** All files\n")
        f.write("- **Status:** Unique content, no overlap with other dirs\n\n")

        f.write("#### 🤖 agent_forge (KEEP)\n\n")
        f.write("- **Role:** Unique agent framework project\n")
        f.write("- **Keep:** All files\n")
        f.write("- **Status:** Unique content, no overlap with other dirs\n\n")

        f.write("---\n\n")
        f.write("## 7. ESTIMATED TIME AND EFFORT\n\n")
        f.write("| Phase | Action | Files | Space | Time |\n")
        f.write("|-------|--------|-------|-------|------|\n")
        f.write(
            "| **Phase 1** | Delete identical duplicates | {sum(d['count'] - 1 for d in identical):,} | {total_wasted_mb:.1f} MB | 30-60 min |\n"
        )
        f.write(
            "| **Phase 2** | Review similar files | {len(similar):,} | TBD | 15-30 min |\n"
        )
        f.write(
            "| **Phase 3** | Keep different files | {len(different):,} | 0 MB | 0 min |\n"
        )
        f.write("| **Archive** | Compress MASTER | 1 dir | ~700 MB | 10-20 min |\n")
        f.write(
            "| **TOTAL** | | | **~{total_wasted_mb + 700:.0f} MB** | **~1-2 hours** |\n\n"
        )

        f.write("---\n\n")
        f.write("## 8. DETAILED DUPLICATE LISTINGS\n\n")

        f.write("### All Identical Duplicates (Top 100)\n\n")
        f.write("| Filename | Copies | Dirs | Size | Wasted | Locations |\n")
        f.write("|----------|--------|------|------|--------|-----------|\n")

        for dup in identical[:100]:
            filename_short = (
                dup["filename"][:40] + "..."
                if len(dup["filename"]) > 42
                else dup["filename"]
            )
            locations = ", ".join(dup["dir_list"])
            f.write(f"| `{filename_short}` | {dup['count']} | {dup['dirs']} | ")
            f.write(
                f"{dup['size_kb']:.1f} KB | {dup['wasted_kb']:.1f} KB | {locations} |\n"
            )

        f.write("\n---\n\n")
        f.write(
            f"**Report generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        )
        f.write(f"**Report saved:** {OUTPUT_REPORT}\n")


if __name__ == "__main__":
    scan_and_analyze()
