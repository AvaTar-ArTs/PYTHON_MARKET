#!/usr/bin/env python3
"""
CREATE ORIGINAL AND UPDATED DUPLICATE CSVs
===========================================
Creates two CSV files:
1. DUPLICATES_ORIGINAL.csv - Original duplicate analysis data
2. DUPLICATES_UPDATED.csv - Updated filename duplicate comparison data
"""

import os
import csv
import hashlib
from pathlib import Path
from collections import defaultdict

# ============================================================
# Configuration
# ============================================================

OUTPUT_DIR = Path("/Users/steven/python-marketplace-inventory")
ORIGINAL_CSV = OUTPUT_DIR / "DUPLICATES_ORIGINAL.csv"
UPDATED_CSV = OUTPUT_DIR / "DUPLICATES_UPDATED.csv"

DIRS_TO_SCAN = {
    "p-market": Path("/Users/steven/p-market"),
    "PYTHON_MARKETPLACE_MASTER": Path("/Users/steven/PYTHON_MARKETPLACE_MASTER"),
    "python-marketplace-inventory": Path("/Users/steven/python-marketplace-inventory"),
    "agent-transcripts": Path("/Users/steven/agent-transcripts"),
    "agent_forge": Path("/Users/steven/agent_forge"),
}

# ============================================================
# Helper Functions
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


# ============================================================
# Create Original CSV
# ============================================================


def create_original_csv():
    """Create CSV with original duplicate analysis data."""

    print("=" * 70)
    print("📋 CREATING ORIGINAL DUPLICATE CSV")
    print("=" * 70)

    # Original data from previous analysis
    original_data = []

    # Read from existing DUPLICATES_TO_REMOVE.csv if it exists
    existing_csv = OUTPUT_DIR / "DUPLICATES_TO_REMOVE.csv"
    if existing_csv.exists():
        print(f"\n📂 Reading from {existing_csv}...")
        with open(existing_csv, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                original_data.append(
                    {
                        "original_dir": row.get("original_dir", ""),
                        "original_path": row.get("original_path", ""),
                        "duplicate_dir": row.get("duplicate_dir", ""),
                        "duplicate_path": row.get("duplicate_path", ""),
                        "size_bytes": row.get("size_bytes", ""),
                        "wasted_mb": row.get("wasted_mb", ""),
                        "action": "DELETE_DUPLICATE",
                        "analysis_date": "2026-04-10",
                        "analysis_type": "Original Hash-Based Analysis",
                        "notes": "Identical content verified by SHA256 hash",
                    }
                )

        print(f"   ✅ Loaded {len(original_data):,} entries")
    else:
        print("   ❌ Original CSV not found")
        return False

    # Write original CSV
    with open(ORIGINAL_CSV, "w", newline="", encoding="utf-8") as f:
        fieldnames = [
            "original_dir",
            "original_path",
            "duplicate_dir",
            "duplicate_path",
            "size_bytes",
            "wasted_mb",
            "action",
            "analysis_date",
            "analysis_type",
            "notes",
        ]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(original_data)

    print(f"\n✅ Original CSV saved: {ORIGINAL_CSV}")
    print(f"   Total entries: {len(original_data):,}")

    return True


# ============================================================
# Create Updated CSV
# ============================================================


def create_updated_csv():
    """Create CSV with updated filename duplicate comparison data."""

    print("\n" + "=" * 70)
    print("📋 CREATING UPDATED FILENAME DUPLICATE CSV")
    print("=" * 70)

    # Scan directories
    print("\n🔍 Scanning directories...")
    filename_index = defaultdict(list)

    for dir_name, dir_path in DIRS_TO_SCAN.items():
        if not dir_path.exists():
            continue

        file_count = 0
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
                    file_count += 1
                except:
                    pass

        print(f"   ✅ {dir_name}: {file_count:,} files")

    # Analyze duplicates
    print("\n🔍 Analyzing filename duplicates...")

    updated_data = []
    identical_count = 0
    similar_count = 0
    different_count = 0

    for filename, locations in filename_index.items():
        dirs_with_file = set(loc["dir"] for loc in locations)
        if len(dirs_with_file) <= 1:
            continue

        hashes = set(loc["hash"] for loc in locations if loc["hash"])
        sizes = set(loc["size"] for loc in locations)

        # Determine duplicate type
        if len(hashes) == 1 and len(sizes) == 1:
            dup_type = "IDENTICAL"
            identical_count += 1
            action = "KEEP_ONE_DELETE_OTHERS"
            recommendation = "Keep copy in p-market, delete from other directories"
        elif len(sizes) == 1:
            dup_type = "SIMILAR_SAME_SIZE"
            similar_count += 1
            action = "REVIEW_BEFORE_DELETING"
            recommendation = "Compare content, keep best version"
        else:
            dup_type = "DIFFERENT_SIZES"
            different_count += 1
            action = "KEEP_ALL_VERSIONS"
            recommendation = "Different content - keep all versions"

        # Create entry for each location
        for i, loc in enumerate(locations):
            is_primary = "YES" if loc["dir"] == "p-market" else "NO"

            updated_data.append(
                {
                    "filename": filename,
                    "directory": loc["dir"],
                    "relative_path": loc["rel_path"],
                    "full_path": loc["full_path"],
                    "size_bytes": loc["size"],
                    "size_kb": loc["size_kb"],
                    "content_hash": loc["hash"][:16] if loc["hash"] else "",
                    "duplicate_type": dup_type,
                    "total_copies": len(locations),
                    "directories_with_file": "; ".join(sorted(dirs_with_file)),
                    "is_primary_copy": is_primary,
                    "action": action,
                    "recommendation": recommendation,
                    "analysis_date": "2026-04-11",
                    "analysis_type": "Updated Filename-Based Analysis",
                    "notes": f"Duplicate group #{identical_count + similar_count + different_count}",
                }
            )

    # Sort by size (largest first)
    updated_data.sort(key=lambda x: x["size_bytes"], reverse=True)

    # Write updated CSV
    with open(UPDATED_CSV, "w", newline="", encoding="utf-8") as f:
        fieldnames = [
            "filename",
            "directory",
            "relative_path",
            "full_path",
            "size_bytes",
            "size_kb",
            "content_hash",
            "duplicate_type",
            "total_copies",
            "directories_with_file",
            "is_primary_copy",
            "action",
            "recommendation",
            "analysis_date",
            "analysis_type",
            "notes",
        ]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(updated_data)

    print(f"\n✅ Updated CSV saved: {UPDATED_CSV}")
    print(f"   Total entries: {len(updated_data):,}")
    print(f"   Identical: {identical_count:,}")
    print(f"   Similar: {similar_count:,}")
    print(f"   Different: {different_count:,}")

    return True


# ============================================================
# Main
# ============================================================


def main():
    """Create both CSVs."""

    print("=" * 70)
    print("📋 CREATING ORIGINAL AND UPDATED DUPLICATE CSVs")
    print("=" * 70)

    # Create original CSV
    original_success = create_original_csv()

    # Create updated CSV
    updated_success = create_updated_csv()

    # Summary
    print("\n" + "=" * 70)
    print("✅ BOTH CSVs CREATED!")
    print("=" * 70)

    if original_success:
        print(f"\n📄 Original CSV: {ORIGINAL_CSV}")
        print("   Contains: Original hash-based duplicate analysis")

    if updated_success:
        print(f"\n📄 Updated CSV: {UPDATED_CSV}")
        print("   Contains: Updated filename-based duplicate comparison")

    print("\n" + "=" * 70)


if __name__ == "__main__":
    main()
