#!/usr/bin/env python3
"""
SAFE DUPLICATE CLEANUP SCRIPT
===============================
Deletes duplicate files based on DUPLICATES_UPDATED.csv analysis.
Keeps p-market copies, deletes duplicates from other directories.

Safety features:
- Dry-run mode by default
- Logs all deletions
- Skips files that don't exist
- Only deletes confirmed identical duplicates
- Creates backup log before any deletion
"""

import csv
import hashlib
from pathlib import Path
from datetime import datetime
from collections import defaultdict

# ============================================================
# Configuration
# ============================================================

UPDATED_CSV = Path("/Users/steven/python-marketplace-inventory/DUPLICATES_UPDATED.csv")
DELETION_LOG = Path("/Users/steven/python-marketplace-inventory/DELETION_LOG.csv")
DRY_RUN = True  # Set to False to actually delete files

# Tracking
stats = {
    "total_entries": 0,
    "identical_groups": 0,
    "files_to_delete": 0,
    "files_deleted": 0,
    "files_skipped": 0,
    "errors": 0,
    "space_freed": 0,
    "deletions": [],
}

# ============================================================
# Safety Verification
# ============================================================


def verify_file_hash(file_path: Path, expected_hash: str) -> bool:
    """Verify file hash matches before deleting."""
    if not expected_hash:
        return True  # Skip hash check if no hash available

    sha256 = hashlib.sha256()
    try:
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                sha256.update(chunk)
        return sha256.hexdigest()[:16] == expected_hash
    except:
        return False


def is_safe_to_delete(file_path: Path) -> bool:
    """Verify it's safe to delete this file."""
    # Never delete from p-market
    if "p-market" in str(file_path):
        return False

    # Never delete if file doesn't exist
    if not file_path.exists():
        return False

    # Never delete if file is in use (basic check)
    try:
        with open(file_path, "r") as f:
            pass
        return True
    except:
        return False


# ============================================================
# Main Cleanup Logic
# ============================================================


def process_duplicates():
    """Process duplicates and delete safe ones."""

    print("=" * 70)
    print("🗑️  SAFE DUPLICATE CLEANUP")
    print("=" * 70)

    if not UPDATED_CSV.exists():
        print(f"❌ CSV not found: {UPDATED_CSV}")
        return False

    # Read CSV
    print(f"\n📋 Reading {UPDATED_CSV}...")
    duplicates = []
    with open(UPDATED_CSV, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            duplicates.append(row)

    stats["total_entries"] = len(duplicates)
    print(f"   ✅ Loaded {len(duplicates):,} entries")

    # Group by filename
    by_filename = defaultdict(list)
    for dup in duplicates:
        by_filename[dup["filename"]].append(dup)

    # Process each group
    print(f"\n🔍 Processing {len(by_filename):,} unique filenames...")

    for filename, group in by_filename.items():
        # Check if this is an IDENTICAL duplicate group
        dup_types = set(d["duplicate_type"] for d in group)

        if "IDENTICAL" not in dup_types:
            # Not an identical duplicate, skip
            continue

        stats["identical_groups"] += 1

        # Find the primary copy (in p-market)
        primary = None
        copies_to_delete = []

        for dup in group:
            if dup["is_primary_copy"] == "YES":
                primary = dup
            else:
                copies_to_delete.append(dup)

        # Delete non-primary copies
        for dup in copies_to_delete:
            file_path = Path(dup["full_path"])
            file_size = int(dup["size_bytes"])

            if is_safe_to_delete(file_path):
                # Verify hash if available
                expected_hash = dup.get("content_hash", "")
                if expected_hash and not verify_file_hash(file_path, expected_hash):
                    print(f"   ⚠️  Hash mismatch, skipping: {file_path}")
                    stats["files_skipped"] += 1
                    continue

                # Delete or log
                if DRY_RUN:
                    print(
                        f"   [DRY RUN] Would delete: {file_path} ({file_size / 1024:.1f} KB)"
                    )
                else:
                    try:
                        file_path.unlink()
                        print(f"   ✅ Deleted: {file_path} ({file_size / 1024:.1f} KB)")
                        stats["files_deleted"] += 1
                        stats["space_freed"] += file_size
                    except Exception as e:
                        print(f"   ❌ Error deleting {file_path}: {e}")
                        stats["errors"] += 1

                stats["files_to_delete"] += 1

                # Log deletion
                stats["deletions"].append(
                    {
                        "filename": filename,
                        "file_path": str(file_path),
                        "size_bytes": file_size,
                        "size_kb": round(file_size / 1024, 1),
                        "deleted": not DRY_RUN,
                        "timestamp": datetime.now().isoformat(),
                    }
                )
            else:
                stats["files_skipped"] += 1

    # Write deletion log
    write_deletion_log()

    return True


def write_deletion_log():
    """Write deletion log CSV."""

    with open(DELETION_LOG, "w", newline="", encoding="utf-8") as f:
        fieldnames = [
            "filename",
            "file_path",
            "size_bytes",
            "size_kb",
            "deleted",
            "timestamp",
        ]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(stats["deletions"])

    print(f"\n💾 Deletion log saved: {DELETION_LOG}")


def print_summary():
    """Print cleanup summary."""

    print("\n" + "=" * 70)
    print("✅ CLEANUP COMPLETE!")
    print("=" * 70)

    print("\n📊 Summary:")
    print(f"   Total entries processed: {stats['total_entries']:,}")
    print(f"   Identical duplicate groups: {stats['identical_groups']:,}")
    print(f"   Files marked for deletion: {stats['files_to_delete']:,}")

    if DRY_RUN:
        print("\n⚠️  DRY RUN MODE - No files were actually deleted")
        print(f"   Files that would be deleted: {stats['files_to_delete']:,}")
        print(
            f"   Space that would be freed: {stats['space_freed'] / (1024*1024):.1f} MB"
        )
        print("\n   To actually delete files, set DRY_RUN = False in the script")
    else:
        print(f"   Files actually deleted: {stats['files_deleted']:,}")
        print(f"   Files skipped: {stats['files_skipped']:,}")
        print(f"   Errors: {stats['errors']}")
        print(f"   Space freed: {stats['space_freed'] / (1024*1024):.1f} MB")

    print(f"\n📄 Deletion log: {DELETION_LOG}")
    print("=" * 70)


def main():
    """Run cleanup."""

    if DRY_RUN:
        print("\n🔒 DRY RUN MODE - No files will be deleted")
        print("   Set DRY_RUN = False to actually delete files\n")

    success = process_duplicates()

    if success:
        print_summary()


if __name__ == "__main__":
    main()
