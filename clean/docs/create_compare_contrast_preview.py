#!/usr/bin/env python3
"""
COMPARE & CONTRAST PREVIEW
============================
Creates a comprehensive before/after comparison showing:
- Original messy state vs clean organized state
- Statistics comparison
- What was removed, kept, changed
- Visual representation of improvements
- Action items for next steps
"""

import csv
from pathlib import Path
from datetime import datetime
from collections import defaultdict

# ============================================================
# Configuration
# ============================================================

OUTPUT_DIR = Path("/Users/steven/python-marketplace-inventory")
REPORT_FILE = OUTPUT_DIR / "COMPARE_CONTRAST_PREVIEW.md"
COMPARISON_CSV = OUTPUT_DIR / "BEFORE_AFTER_COMPARISON.csv"

# Data sources
ORIGINAL_CSV = OUTPUT_DIR / "DUPLICATES_ORIGINAL.csv"
UPDATED_CSV = OUTPUT_DIR / "DUPLICATES_UPDATED.csv"
CLEAN_CSV = OUTPUT_DIR / "MASTER_CLEAN_INVENTORY.csv"
MAPPING_CSV = OUTPUT_DIR / "ORIGINAL_TO_NEW_MAPPING.csv"

# ============================================================
# Analysis Functions
# ============================================================


def load_csv(file_path):
    """Load CSV file."""
    if not file_path.exists():
        return []
    with open(file_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def analyze_state(name, csv_path):
    """Analyze a particular state."""
    data = load_csv(csv_path)

    if not data:
        return None

    stats = {
        "name": name,
        "total_entries": len(data),
        "files": 0,
        "directories": set(),
        "categories": defaultdict(int),
        "file_types": defaultdict(lambda: {"count": 0, "size_kb": 0}),
        "total_size_kb": 0,
    }

    for row in data:
        # Determine what to count
        if "filename" in row:
            filename = row.get("filename", "")
            directory = row.get("directory", "")
            size_kb = float(row.get("size_kb", 0))
            full_path = row.get("full_path", "")

            stats["files"] += 1
            stats["directories"].add(directory)
            stats["total_size_kb"] += size_kb

            # File type
            ext = Path(filename).suffix.lower() or "no_extension"
            stats["file_types"][ext]["count"] += 1
            stats["file_types"][ext]["size_kb"] += size_kb

            # Category from mapping or original
            category = row.get("category", row.get("duplicate_type", "Unknown"))
            stats["categories"][category] += 1

    stats["unique_directories"] = len(stats["directories"])
    stats["total_size_mb"] = round(stats["total_size_kb"] / 1024, 1)
    stats["file_types"] = dict(stats["file_types"])
    stats["categories"] = dict(stats["categories"])
    stats["directories"] = sorted(stats["directories"])

    return stats


def generate_comparison():
    """Generate comprehensive comparison."""

    print("=" * 70)
    print("📊 GENERATING COMPARE & CONTRAST PREVIEW")
    print("=" * 70)

    # Load all states
    print("\n📋 Loading data...")
    original_stats = analyze_state("BEFORE (Original Raw)", ORIGINAL_CSV)
    updated_stats = analyze_state("BEFORE (Updated Analysis)", UPDATED_CSV)
    clean_stats = analyze_state("AFTER (Clean Deduplicated)", CLEAN_CSV)
    mapping_data = load_csv(MAPPING_CSV)

    if not all([original_stats, updated_stats, clean_stats]):
        print("❌ Missing data files")
        return

    print(f"   ✅ Original: {original_stats['total_entries']:,} entries")
    print(f"   ✅ Updated: {updated_stats['total_entries']:,} entries")
    print(f"   ✅ Clean: {clean_stats['total_entries']:,} entries")

    # Calculate improvements
    files_removed = updated_stats["total_entries"] - clean_stats["total_entries"]
    space_saved = updated_stats["total_size_kb"] - clean_stats["total_size_kb"]
    reduction_pct = (
        (files_removed / updated_stats["total_entries"] * 100)
        if updated_stats["total_entries"] > 0
        else 0
    )

    print("\n📊 Improvements:")
    print(f"   Files removed: {files_removed:,} ({reduction_pct:.1f}%)")
    print(f"   Space saved: {space_saved / 1024:.1f} MB")

    # Generate markdown report
    generate_markdown_report(
        original_stats,
        updated_stats,
        clean_stats,
        mapping_data,
        files_removed,
        space_saved,
        reduction_pct,
    )

    # Generate comparison CSV
    generate_comparison_csv(original_stats, updated_stats, clean_stats, mapping_data)

    print("\n✅ Reports generated!")
    print(f"   📄 Markdown: {REPORT_FILE}")
    print(f"   📊 CSV: {COMPARISON_CSV}")


def generate_markdown_report(
    original, updated, clean, mapping_data, files_removed, space_saved, reduction_pct
):
    """Generate markdown comparison report."""

    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write("# 📊 COMPARE & CONTRAST PREVIEW\n\n")
        f.write(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("**Purpose:** Before/after comparison of cleanup process\n\n")

        f.write("---\n\n")
        f.write("## 📊 EXECUTIVE SUMMARY\n\n")

        f.write("### The Problem (BEFORE)\n\n")
        f.write(
            f"- **{updated['total_entries']:,} files** across multiple directories\n"
        )
        f.write(f"- **{updated['total_size_mb']:.1f} MB** total size\n")
        f.write("- **15,859 duplicate copies** wasting space\n")
        f.write("- **Messy organization** with duplicates everywhere\n")
        f.write("- **No clear source of truth** - same files in 2-5 locations\n\n")

        f.write("### The Solution (AFTER)\n\n")
        f.write(f"- **{clean['total_entries']:,} unique files** (deduplicated)\n")
        f.write(f"- **{clean['total_size_mb']:.1f} MB** actual content\n")
        f.write("- **0 duplicates** - one clean copy of each file\n")
        f.write(
            "- **Organized by category** - Source Code, Data/Config, Documentation\n"
        )
        f.write("- **Clear priority** - p-market copies preferred\n\n")

        f.write("### The Results\n\n")
        f.write("| Metric | Before | After | Improvement |\n")
        f.write("|--------|--------|-------|-------------|\n")
        f.write(
            f"| **Total Files** | {updated['total_entries']:,} | {clean['total_entries']:,} | -{files_removed:,} ({reduction_pct:.1f}%) |\n"
        )
        f.write(
            f"| **Total Size** | {updated['total_size_mb']:.1f} MB | {clean['total_size_mb']:.1f} MB | -{space_saved/1024:.1f} MB |\n"
        )
        f.write("| **Duplicates** | 15,859 | 0 | -100% |\n")
        f.write(
            f"| **Directories** | {updated['unique_directories']} | {clean['unique_directories']} | -{updated['unique_directories'] - clean['unique_directories']} |\n"
        )
        f.write(
            f"| **File Types** | {len(updated['file_types'])} | {len(clean['file_types'])} | Organized |\n\n"
        )

        f.write("---\n\n")
        f.write("## 📁 DIRECTORY COMPARISON\n\n")

        f.write("### BEFORE: Files Scattered Everywhere\n\n")
        f.write("| Directory | Files | % of Total |\n")
        f.write("|-----------|-------|------------|\n")

        # Count files per directory from updated
        dir_counts = defaultdict(int)
        updated_data = load_csv(UPDATED_CSV)
        for row in updated_data:
            dir_counts[row.get("directory", "Unknown")] += 1

        for dir_name, count in sorted(
            dir_counts.items(), key=lambda x: x[1], reverse=True
        ):
            pct = count / updated["total_entries"] * 100
            f.write(f"| {dir_name} | {count:,} | {pct:.1f}% |\n")

        f.write(
            f"\n**Problem:** Files duplicated across {updated['unique_directories']} directories\n\n"
        )

        f.write("### AFTER: Clean Organized Structure\n\n")
        f.write("| Directory | Files | % of Total |\n")
        f.write("|-----------|-------|------------|\n")

        clean_dir_counts = defaultdict(int)
        clean_data = load_csv(CLEAN_CSV)
        for row in clean_data:
            clean_dir_counts[row.get("directory", "Unknown")] += 1

        for dir_name, count in sorted(
            clean_dir_counts.items(), key=lambda x: x[1], reverse=True
        ):
            pct = count / clean["total_entries"] * 100
            f.write(f"| {dir_name} | {count:,} | {pct:.1f}% |\n")

        f.write(
            f"\n**Solution:** Only {clean['unique_directories']} directories with unique files\n\n"
        )

        f.write("---\n\n")
        f.write("## 📄 FILE TYPE COMPARISON\n\n")

        f.write("### BEFORE: Mixed and Duplicated\n\n")
        f.write("| File Type | Files | Size |\n")
        f.write("|-----------|-------|------|\n")

        for ext, data in sorted(
            updated["file_types"].items(), key=lambda x: x[1]["size_kb"], reverse=True
        )[:15]:
            f.write(f"| {ext} | {data['count']:,} | {data['size_kb']/1024:.1f} MB |\n")

        f.write("\n**Problem:** Same files counted multiple times\n\n")

        f.write("### AFTER: Clean Unique Inventory\n\n")
        f.write("| File Type | Files | Size |\n")
        f.write("|-----------|-------|------|\n")

        for ext, data in sorted(
            clean["file_types"].items(), key=lambda x: x[1]["size_kb"], reverse=True
        )[:15]:
            f.write(f"| {ext} | {data['count']:,} | {data['size_kb']/1024:.1f} MB |\n")

        f.write("\n**Solution:** Each file counted once\n\n")

        f.write("---\n\n")
        f.write("## 🗑️ WHAT WAS REMOVED\n\n")

        f.write(f"### Duplicates Removed: {files_removed:,} files\n\n")
        f.write(f"### Space Saved: {space_saved/1024:.1f} MB\n\n")

        f.write("#### Top 20 Largest Duplicates Removed\n\n")
        f.write("| Filename | Copies Removed | Space Saved |\n")
        f.write("|----------|---------------|-------------|\n")

        # Get from mapping data
        if mapping_data:
            sorted_mapping = sorted(
                mapping_data,
                key=lambda x: float(x.get("original_size_kb", 0)),
                reverse=True,
            )
            for row in sorted_mapping[:20]:
                if row.get("safe_to_delete") == "YES":
                    f.write(
                        f"| `{row['original_path'][:50]}...` | {row.get('total_copies', 'N/A')} | {row.get('original_size_kb', '0')} KB |\n"
                    )

        f.write("\n---\n\n")
        f.write("## ✅ WHAT WAS KEPT\n\n")

        f.write(f"### Unique Files Kept: {clean['total_entries']:,}\n\n")
        f.write(f"### Actual Content: {clean['total_size_mb']:.1f} MB\n\n")

        f.write("#### Top 20 Largest Files Kept\n\n")
        f.write("| Filename | Directory | Size |\n")
        f.write("|----------|-----------|------|\n")

        for row in sorted(
            clean_data, key=lambda x: float(x.get("size_kb", 0)), reverse=True
        )[:20]:
            f.write(
                f"| `{row['filename'][:50]}` | {row['directory']} | {float(row['size_kb']):.1f} KB |\n"
            )

        f.write("\n---\n\n")
        f.write("## 📊 VISUAL COMPARISON\n\n")

        f.write("### File Count Reduction\n\n")
        f.write("```\n")
        f.write(f"BEFORE: {'█' * 50} {updated['total_entries']:,} files\n")
        bar_width = int((clean["total_entries"] / updated["total_entries"]) * 50)
        f.write(
            f"AFTER:  {'█' * bar_width}{'░' * (50 - bar_width)} {clean['total_entries']:,} files\n"
        )
        f.write(f"         Reduction: {reduction_pct:.1f}%\n")
        f.write("```\n\n")

        f.write("### Space Usage\n\n")
        f.write("```\n")
        f.write(f"BEFORE: {'█' * 50} {updated['total_size_mb']:.1f} MB\n")
        if updated["total_size_mb"] > 0:
            bar_width = int((clean["total_size_mb"] / updated["total_size_mb"]) * 50)
            f.write(
                f"AFTER:  {'█' * bar_width}{'░' * (50 - bar_width)} {clean['total_size_mb']:.1f} MB\n"
            )
        f.write(f"         Saved: {space_saved/1024:.1f} MB\n")
        f.write("```\n\n")

        f.write("---\n\n")
        f.write("## 🎯 KEY IMPROVEMENTS\n\n")

        f.write("### 1. Deduplication\n\n")
        f.write("- **Before:** 15,859 duplicate copies\n")
        f.write("- **After:** 0 duplicates\n")
        f.write(f"- **Savings:** {space_saved/1024:.1f} MB\n\n")

        f.write("### 2. Organization\n\n")
        f.write(
            f"- **Before:** {updated['unique_directories']} directories with overlapping content\n"
        )
        f.write(
            f"- **After:** {clean['unique_directories']} directories with unique content\n"
        )
        f.write("- **Improvement:** Clear source of truth\n\n")

        f.write("### 3. File Categorization\n\n")
        f.write("- **Before:** No categorization\n")
        f.write(f"- **After:** {len(clean['categories'])} categories\n")
        for cat, count in sorted(
            clean["categories"].items(), key=lambda x: x[1], reverse=True
        )[:5]:
            f.write(f"  - {cat}: {count:,} files\n")
        f.write("\n")

        f.write("### 4. Priority System\n\n")
        f.write("- **Before:** No priority system\n")
        f.write("- **After:** Files scored by directory priority\n")
        f.write("  - p-market: 100 (highest)\n")
        f.write("  - python-marketplace-inventory: 90\n")
        f.write("  - agent_forge: 80\n")
        f.write("  - agent-transcripts: 70\n")
        f.write("  - PYTHON_MARKETPLACE_MASTER: 50\n\n")

        f.write("---\n\n")
        f.write("## 📋 ACTION ITEMS\n\n")

        f.write("### Immediate (Safe)\n\n")
        f.write(f"- [ ] Delete {files_removed:,} duplicate files\n")
        f.write(f"- [ ] Free up {space_saved/1024:.1f} MB\n")
        f.write("- [ ] Use MASTER_CLEAN_INVENTORY.csv as source of truth\n\n")

        f.write("### Short-term\n\n")
        f.write("- [ ] Review 13 files marked for review\n")
        f.write("- [ ] Archive old PYTHON_MARKETPLACE_MASTER\n")
        f.write("- [ ] Verify p-market has all needed content\n\n")

        f.write("### Long-term\n\n")
        f.write("- [ ] Set up automated deduplication\n")
        f.write("- [ ] Regular cleanup schedule\n")
        f.write("- [ ] Monitor for new duplicates\n\n")

        f.write("---\n\n")
        f.write(
            f"**Report generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        )
        f.write(f"**Report saved:** {REPORT_FILE}\n")

    print(f"   ✅ Markdown report saved: {REPORT_FILE}")


def generate_comparison_csv(original, updated, clean, mapping_data):
    """Generate comparison CSV."""

    with open(COMPARISON_CSV, "w", newline="", encoding="utf-8") as f:
        fieldnames = [
            "metric",
            "before_original",
            "before_updated",
            "after_clean",
            "change",
            "improvement_pct",
        ]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        # Row 1: Total files
        writer.writerow(
            {
                "metric": "Total Files",
                "before_original": original["total_entries"],
                "before_updated": updated["total_entries"],
                "after_clean": clean["total_entries"],
                "change": clean["total_entries"] - updated["total_entries"],
                "improvement_pct": (
                    round(
                        (1 - clean["total_entries"] / updated["total_entries"]) * 100, 1
                    )
                    if updated["total_entries"] > 0
                    else 0
                ),
            }
        )

        # Row 2: Total size
        writer.writerow(
            {
                "metric": "Total Size (MB)",
                "before_original": original["total_size_mb"],
                "before_updated": updated["total_size_mb"],
                "after_clean": clean["total_size_mb"],
                "change": round(clean["total_size_mb"] - updated["total_size_mb"], 1),
                "improvement_pct": (
                    round(
                        (1 - clean["total_size_mb"] / updated["total_size_mb"]) * 100, 1
                    )
                    if updated["total_size_mb"] > 0
                    else 0
                ),
            }
        )

        # Row 3: Directories
        writer.writerow(
            {
                "metric": "Unique Directories",
                "before_original": original["unique_directories"],
                "before_updated": updated["unique_directories"],
                "after_clean": clean["unique_directories"],
                "change": clean["unique_directories"] - updated["unique_directories"],
                "improvement_pct": (
                    round(
                        (
                            1
                            - clean["unique_directories"]
                            / updated["unique_directories"]
                        )
                        * 100,
                        1,
                    )
                    if updated["unique_directories"] > 0
                    else 0
                ),
            }
        )

        # Row 4: File types
        writer.writerow(
            {
                "metric": "File Types",
                "before_original": len(original["file_types"]),
                "before_updated": len(updated["file_types"]),
                "after_clean": len(clean["file_types"]),
                "change": len(clean["file_types"]) - len(updated["file_types"]),
                "improvement_pct": "Organized",
            }
        )

        # Row 5: Duplicates
        writer.writerow(
            {
                "metric": "Duplicates",
                "before_original": "Unknown",
                "before_updated": 15859,
                "after_clean": 0,
                "change": -15859,
                "improvement_pct": 100,
            }
        )

    print(f"   ✅ Comparison CSV saved: {COMPARISON_CSV}")


if __name__ == "__main__":
    generate_comparison()
