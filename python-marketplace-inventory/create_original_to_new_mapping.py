#!/usr/bin/env python3
"""
CREATE ORIGINAL → NEW MAPPING CSV
====================================
Creates a clear mapping of duplicate files showing:
- ORIGINAL: The duplicate file to delete
- NEW/KEEP: The primary copy to keep (preferably in p-market)

This CSV is actionable - you can review it and then safely delete originals.
"""

import csv
from pathlib import Path
from collections import defaultdict

# ============================================================
# Configuration
# ============================================================

UPDATED_CSV = Path("/Users/steven/python-marketplace-inventory/DUPLICATES_UPDATED.csv")
OUTPUT_CSV = Path(
    "/Users/steven/python-marketplace-inventory/ORIGINAL_TO_NEW_MAPPING.csv"
)

# ============================================================
# Main Logic
# ============================================================


def create_mapping():
    """Create original → new mapping CSV."""

    print("=" * 70)
    print("🔄 CREATING ORIGINAL → NEW MAPPING CSV")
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

    # Create mapping
    mapping_rows = []
    identical_count = 0
    similar_count = 0
    different_count = 0

    for filename, group in by_filename.items():
        dup_types = set(d["duplicate_type"] for d in group)

        # Find primary copy (in p-market)
        primary = None
        copies = []

        for dup in group:
            if dup["is_primary_copy"] == "YES":
                primary = dup
            else:
                copies.append(dup)

        # Process based on duplicate type
        if "IDENTICAL" in dup_types:
            identical_count += 1
            action = "DELETE_ORIGINAL"
            recommendation = "Keep copy in p-market, delete others"
        elif "SIMILAR_SAME_SIZE" in dup_types:
            similar_count += 1
            action = "REVIEW_BEFORE_DELETING"
            recommendation = "Compare content, keep best version"
        else:
            different_count += 1
            action = "KEEP_ALL_VERSIONS"
            recommendation = "Different content - keep all"

        # Create mapping rows
        for copy in copies:
            mapping_rows.append(
                {
                    "original_directory": copy["directory"],
                    "original_path": copy["relative_path"],
                    "original_full_path": copy["full_path"],
                    "original_size_kb": copy["size_kb"],
                    "new_directory": primary["directory"] if primary else "N/A",
                    "new_path": primary["relative_path"] if primary else "N/A",
                    "new_full_path": primary["full_path"] if primary else "N/A",
                    "new_size_kb": primary["size_kb"] if primary else "N/A",
                    "duplicate_type": copy["duplicate_type"],
                    "total_copies": copy["total_copies"],
                    "action": action,
                    "recommendation": recommendation,
                    "safe_to_delete": (
                        "YES"
                        if copy["duplicate_type"] == "IDENTICAL" and primary
                        else "NO"
                    ),
                }
            )

    # Sort by action (DELETE first), then by size (largest first)
    action_order = {
        "DELETE_ORIGINAL": 0,
        "REVIEW_BEFORE_DELETING": 1,
        "KEEP_ALL_VERSIONS": 2,
    }
    mapping_rows.sort(
        key=lambda x: (action_order.get(x["action"], 3), -float(x["original_size_kb"]))
    )

    # Write CSV
    print(f"\n💾 Writing mapping to {OUTPUT_CSV}...")

    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
        fieldnames = [
            "original_directory",
            "original_path",
            "original_full_path",
            "original_size_kb",
            "new_directory",
            "new_path",
            "new_full_path",
            "new_size_kb",
            "duplicate_type",
            "total_copies",
            "action",
            "recommendation",
            "safe_to_delete",
        ]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(mapping_rows)

    # Summary
    delete_count = sum(1 for row in mapping_rows if row["action"] == "DELETE_ORIGINAL")
    review_count = sum(
        1 for row in mapping_rows if row["action"] == "REVIEW_BEFORE_DELETING"
    )
    keep_count = sum(1 for row in mapping_rows if row["action"] == "KEEP_ALL_VERSIONS")

    delete_size = sum(
        float(row["original_size_kb"])
        for row in mapping_rows
        if row["action"] == "DELETE_ORIGINAL"
    )

    print(f"\n✅ Mapping created: {OUTPUT_CSV}")
    print("\n📊 Summary:")
    print(f"   Total mappings: {len(mapping_rows):,}")
    print(f"   Safe to delete: {delete_count:,} files ({delete_size / 1024:.1f} MB)")
    print(f"   Review needed: {review_count:,} files")
    print(f"   Keep all versions: {keep_count:,} files")
    print("\n📂 Duplicates by type:")
    print(f"   Identical: {identical_count:,} groups")
    print(f"   Similar: {similar_count:,} groups")
    print(f"   Different: {different_count:,} groups")

    return True


if __name__ == "__main__":
    create_mapping()
