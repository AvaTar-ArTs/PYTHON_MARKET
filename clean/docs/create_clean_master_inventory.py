#!/usr/bin/env python3
"""
CREATE CLEAN DEDUPLICATED MASTER CSV
======================================
Creates a single clean CSV with:
- All duplicates removed (only unique files kept)
- Reformatted and improved column names
- Organized by category and priority
- Ready for use as master inventory

This is your GO-TO file - one clean source of truth.
"""

import csv
from pathlib import Path
from collections import defaultdict, OrderedDict

# ============================================================
# Configuration
# ============================================================

UPDATED_CSV = Path("/Users/steven/python-marketplace-inventory/DUPLICATES_UPDATED.csv")
OUTPUT_CSV = Path(
    "/Users/steven/python-marketplace-inventory/MASTER_CLEAN_INVENTORY.csv"
)

# ============================================================
# Main Logic
# ============================================================


def compute_file_priority(directory: str) -> int:
    """Assign priority score to directory (higher = keep)."""
    priorities = {
        "p-market": 100,
        "python-marketplace-inventory": 90,
        "agent_forge": 80,
        "agent-transcripts": 70,
        "PYTHON_MARKETPLACE_MASTER": 50,
    }
    return priorities.get(directory, 0)


def categorize_file(filename: str, rel_path: str) -> str:
    """Categorize file based on name and path."""
    text = f"{rel_path} {filename}".lower()

    if "src/" in text or filename.endswith(".py"):
        return "Source Code"
    elif "docs/" in text or filename.endswith(".md"):
        return "Documentation"
    elif "test" in text:
        return "Tests"
    elif filename.endswith(".json"):
        return "Data/Config"
    elif filename.endswith(".csv"):
        return "Data/Config"
    elif filename.endswith(".html"):
        return "Web"
    elif filename.endswith(".sh"):
        return "Scripts"
    elif filename.endswith(".yml") or filename.endswith(".yaml"):
        return "Config"
    elif filename.endswith(".txt"):
        return "Text"
    else:
        return "Other"


def format_size(size_kb: float) -> str:
    """Format size to human-readable."""
    if size_kb >= 1024:
        return f"{size_kb / 1024:.1f} MB"
    elif size_kb >= 1:
        return f"{size_kb:.1f} KB"
    else:
        return f"{size_kb * 1024:.0f} B"


def create_clean_inventory():
    """Create clean deduplicated master CSV."""

    print("=" * 70)
    print("🧹 CREATING CLEAN DEDUPLICATED MASTER INVENTORY")
    print("=" * 70)

    if not UPDATED_CSV.exists():
        print(f"❌ CSV not found: {UPDATED_CSV}")
        return False

    # Read updated CSV
    print(f"\n📋 Reading {UPDATED_CSV}...")
    duplicates = []
    with open(UPDATED_CSV, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            duplicates.append(row)

    print(f"   ✅ Loaded {len(duplicates):,} entries")

    # Group by filename
    by_filename = defaultdict(list)
    for dup in duplicates:
        by_filename[dup["filename"]].append(dup)

    # Process and deduplicate
    unique_files = []
    stats = {
        "total_entries": len(duplicates),
        "unique_files": 0,
        "duplicates_removed": 0,
        "space_saved_kb": 0,
        "by_category": defaultdict(int),
        "by_directory": defaultdict(int),
        "by_type": defaultdict(lambda: {"count": 0, "size_kb": 0}),
    }

    print(f"\n🔍 Processing {len(by_filename):,} unique filenames...")

    for filename, copies in by_filename.items():
        # Find the best copy to keep (prefer p-market)
        copies_sorted = sorted(
            copies, key=lambda x: compute_file_priority(x["directory"]), reverse=True
        )
        best_copy = copies_sorted[0]

        # Calculate stats
        duplicate_count = len(copies) - 1
        wasted_size = sum(float(c["size_kb"]) for c in copies[1:])

        # Categorize
        category = categorize_file(filename, best_copy["relative_path"])

        # Create clean entry
        size_kb = float(best_copy["size_kb"])

        unique_files.append(
            OrderedDict(
                [
                    ("filename", filename),
                    ("directory", best_copy["directory"]),
                    ("relative_path", best_copy["relative_path"]),
                    ("full_path", best_copy["full_path"]),
                    ("size_kb", size_kb),
                    ("size_formatted", format_size(size_kb)),
                    ("content_hash", best_copy.get("content_hash", "")[:16]),
                    ("category", category),
                    ("duplicate_type", best_copy["duplicate_type"]),
                    ("total_copies_found", len(copies)),
                    ("duplicates_removed", duplicate_count),
                    ("space_saved_kb", round(wasted_size, 1)),
                    ("space_saved_formatted", format_size(wasted_size)),
                    ("is_primary", best_copy["is_primary_copy"]),
                    (
                        "action_taken",
                        (
                            "KEPT"
                            if best_copy["is_primary_copy"] == "YES"
                            else "KEPT_BEST_COPY"
                        ),
                    ),
                    ("priority_score", compute_file_priority(best_copy["directory"])),
                ]
            )
        )

        # Update stats
        stats["unique_files"] += 1
        stats["duplicates_removed"] += duplicate_count
        stats["space_saved_kb"] += wasted_size
        stats["by_category"][category] += 1
        stats["by_directory"][best_copy["directory"]] += 1

        ext = Path(filename).suffix.lower() or "no_extension"
        stats["by_type"][ext]["count"] += 1
        stats["by_type"][ext]["size_kb"] += size_kb

    # Sort by priority (descending), then size (descending)
    unique_files.sort(key=lambda x: (x["priority_score"], x["size_kb"]), reverse=True)

    # Write clean CSV
    print(f"\n💾 Writing clean inventory to {OUTPUT_CSV}...")

    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
        fieldnames = list(unique_files[0].keys())
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(unique_files)

    # Print summary
    print("\n✅ Clean inventory created!")
    print("\n📊 Summary:")
    print(f"   Total entries processed: {stats['total_entries']:,}")
    print(f"   Unique files kept: {stats['unique_files']:,}")
    print(f"   Duplicates removed: {stats['duplicates_removed']:,}")
    print(f"   Space saved: {stats['space_saved_kb'] / 1024:.1f} MB")

    print("\n📂 By Category:")
    for cat, count in sorted(
        stats["by_category"].items(), key=lambda x: x[1], reverse=True
    ):
        print(f"   {cat:<20} {count:,} files")

    print("\n📂 By Directory:")
    for dir_name, count in sorted(
        stats["by_directory"].items(), key=lambda x: x[1], reverse=True
    ):
        print(f"   {dir_name:<40} {count:,} files")

    print("\n📄 By File Type:")
    for ext, data in sorted(
        stats["by_type"].items(), key=lambda x: x[1]["size_kb"], reverse=True
    )[:15]:
        print(
            f"   {ext:<15} {data['count']:>6,} files  {data['size_kb']/1024:>10.1f} MB"
        )

    print(f"\n📁 Output: {OUTPUT_CSV}")
    print("=" * 70)

    return True


if __name__ == "__main__":
    create_clean_inventory()
