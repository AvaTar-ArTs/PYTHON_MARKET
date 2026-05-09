#!/usr/bin/env python3
"""
FILENAME DUPLICATE COMPARISON
===============================
Finds files with the SAME FILENAME across directories.
Compares them by size and content hash.
Provides clear recommendations on what's safe to delete.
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
    "/Users/steven/python-marketplace-inventory/FILENAME_DUPLICATE_COMPARISON.md"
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


def scan_directories():
    """Scan all directories and build filename index."""

    print("=" * 70)
    print("🔍 SCANNING DIRECTORIES FOR FILENAME DUPLICATES")
    print("=" * 70)

    # filename -> list of {dir, path, size, hash}
    filename_index = defaultdict(list)

    for dir_name, dir_path in DIRS_TO_SCAN.items():
        print(f"\n📂 Scanning {dir_name}...")

        if not dir_path.exists():
            print("   ❌ Does not exist")
            continue

        file_count = 0
        for root, dirs, files in os.walk(dir_path):
            for file in files:
                file_path = Path(root) / file
                rel_path = str(file_path.relative_to(dir_path))

                try:
                    size = file_path.stat().st_size
                    file_hash = ""

                    # Hash files < 50MB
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

                except Exception:
                    pass

        print(f"   ✅ {file_count:,} files indexed")

    return filename_index


def analyze_filename_duplicates(filename_index: dict):
    """Analyze files with same filename."""

    print("\n" + "=" * 70)
    print("🔍 ANALYZING FILENAME DUPLICATES")
    print("=" * 70)

    # Filter to only filenames that appear in multiple directories
    filename_duplicates = {}

    for filename, locations in filename_index.items():
        # Check if file appears in multiple directories
        dirs_with_file = set(loc["dir"] for loc in locations)
        if len(dirs_with_file) > 1:
            filename_duplicates[filename] = locations

    print(f"\n📊 Total unique filenames: {len(filename_index):,}")
    print(f"📊 Filenames in multiple directories: {len(filename_duplicates):,}")

    # Categorize duplicates
    identical = []
    similar = []
    different = []

    for filename, locations in filename_duplicates.items():
        # Get unique hashes
        hashes = set(loc["hash"] for loc in locations if loc["hash"])
        sizes = set(loc["size"] for loc in locations)

        if len(hashes) == 1 and len(sizes) == 1:
            # All identical
            identical.append(
                {
                    "filename": filename,
                    "locations": locations,
                    "count": len(locations),
                    "dirs": len(set(loc["dir"] for loc in locations)),
                    "size": locations[0]["size"],
                    "size_kb": locations[0]["size_kb"],
                    "wasted_kb": sum(loc["size_kb"] for loc in locations[1:]),
                }
            )
        elif len(sizes) == 1:
            # Same size, different content (similar)
            similar.append(
                {
                    "filename": filename,
                    "locations": locations,
                    "count": len(locations),
                    "dirs": len(set(loc["dir"] for loc in locations)),
                    "size": locations[0]["size"],
                    "size_kb": locations[0]["size_kb"],
                }
            )
        else:
            # Different sizes
            different.append(
                {
                    "filename": filename,
                    "locations": locations,
                    "count": len(locations),
                    "dirs": len(set(loc["dir"] for loc in locations)),
                    "sizes": sorted(
                        set(loc["size"] for loc in locations), reverse=True
                    ),
                }
            )

    # Print summary
    print("\n📊 Filename Duplicate Analysis:")
    print(f"   ✅ Truly identical: {len(identical):,} filenames")
    print(f"   ⚠️  Similar (same size): {len(similar):,} filenames")
    print(f"   ❌ Different sizes: {len(different):,} filenames")

    # Calculate wasted space
    total_identical_wasted = sum(d["wasted_kb"] for d in identical)
    print(
        f"\n💾 Wasted space from identical duplicates: {total_identical_wasted / 1024:.1f} MB"
    )

    # Show top 30 identical duplicates
    print("\n🔍 Top 30 Identical Filename Duplicates (SAFE TO DELETE EXTRAS):")
    print(f"{'Filename':<50} {'Copies':>8} {'Dirs':>6} {'Wasted':>10}")
    print("-" * 76)

    sorted_identical = sorted(identical, key=lambda x: x["wasted_kb"], reverse=True)
    for dup in sorted_identical[:30]:
        filename_short = (
            dup["filename"][:48] + "..."
            if len(dup["filename"]) > 50
            else dup["filename"]
        )
        print(
            f"{filename_short:<50} {dup['count']:>8} {dup['dirs']:>6} {dup['wasted_kb']:>9.1f} KB"
        )

    # Show top 20 similar files
    if similar:
        print("\n⚠️  Top 20 Similar Files (Same Size, Different Content):")
        print(f"{'Filename':<50} {'Copies':>8} {'Dirs':>6} {'Size':>10}")
        print("-" * 76)

        sorted_similar = sorted(similar, key=lambda x: x["size"], reverse=True)
        for dup in sorted_similar[:20]:
            filename_short = (
                dup["filename"][:48] + "..."
                if len(dup["filename"]) > 50
                else dup["filename"]
            )
            print(
                f"{filename_short:<50} {dup['count']:>8} {dup['dirs']:>6} {dup['size_kb']:>9.1f} KB"
            )

    # Generate report
    generate_report(identical, similar, different, total_identical_wasted)

    return identical, similar, different


def generate_report(identical, similar, different, total_identical_wasted):
    """Generate comprehensive filename duplicate comparison report."""

    with open(OUTPUT_REPORT, "w", encoding="utf-8") as f:
        f.write("# 📁 FILENAME DUPLICATE COMPARISON REPORT\n\n")
        f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

        f.write("---\n\n")
        f.write("## 📊 EXECUTIVE SUMMARY\n\n")
        f.write("| Category | Filenames | Wasted Space | Action |\n")
        f.write("|----------|-----------|-------------|--------|\n")
        f.write(
            f"| **✅ Truly Identical** | {len(identical):,} | {total_identical_wasted / 1024:.1f} MB | SAFE to delete extras |\n"
        )
        f.write(
            f"| **⚠️  Similar (same size)** | {len(similar):,} | - | REVIEW before deleting |\n"
        )
        f.write(
            f"| **❌ Different sizes** | {len(different):,} | - | KEEP all versions |\n\n"
        )

        f.write("---\n\n")
        f.write("## ✅ TRULY IDENTICAL FILENAME DUPLICATES (SAFE TO DELETE EXTRAS)\n\n")
        f.write(
            f"**{len(identical):,} filenames** with identical content across directories\n\n"
        )
        f.write(f"**Total wasted space:** {total_identical_wasted / 1024:.1f} MB\n\n")

        f.write("| Filename | Copies | Dirs | Size | Wasted Space | Locations |\n")
        f.write("|----------|--------|------|------|-------------|-----------|\n")

        sorted_identical = sorted(identical, key=lambda x: x["wasted_kb"], reverse=True)
        for dup in sorted_identical[:50]:
            filename_short = (
                dup["filename"][:40] + "..."
                if len(dup["filename"]) > 42
                else dup["filename"]
            )
            locations = ", ".join(set(loc["dir"] for loc in dup["locations"]))
            f.write(f"| `{filename_short}` | {dup['count']} | {dup['dirs']} | ")
            f.write(
                f"{dup['size_kb']:.1f} KB | {dup['wasted_kb']:.1f} KB | {locations} |\n"
            )

        f.write("\n---\n\n")
        f.write("## ⚠️  SIMILAR FILES (SAME SIZE, DIFFERENT CONTENT)\n\n")
        f.write(
            f"**{len(similar):,} filenames** with same size but different content\n\n"
        )

        if similar:
            f.write("| Filename | Copies | Dirs | Size | Locations |\n")
            f.write("|----------|--------|------|------|-----------|\n")

            sorted_similar = sorted(similar, key=lambda x: x["size"], reverse=True)
            for dup in sorted_similar[:30]:
                filename_short = (
                    dup["filename"][:40] + "..."
                    if len(dup["filename"]) > 42
                    else dup["filename"]
                )
                locations = ", ".join(set(loc["dir"] for loc in dup["locations"]))
                f.write(f"| `{filename_short}` | {dup['count']} | {dup['dirs']} | ")
                f.write(f"{dup['size_kb']:.1f} KB | {locations} |\n")

        f.write("\n---\n\n")
        f.write("## ❌ DIFFERENT FILENAME DUPLICATES (DIFFERENT SIZES)\n\n")
        f.write(
            f"**{len(different):,} filenames** with different sizes across directories\n\n"
        )

        if different:
            f.write("| Filename | Copies | Dirs | Sizes | Locations |\n")
            f.write("|----------|--------|------|-------|-----------|\n")

            sorted_different = sorted(
                different, key=lambda x: max(x["sizes"]), reverse=True
            )
            for dup in sorted_different[:30]:
                filename_short = (
                    dup["filename"][:40] + "..."
                    if len(dup["filename"]) > 42
                    else dup["filename"]
                )
                sizes_str = ", ".join(f"{s / 1024:.1f} KB" for s in dup["sizes"][:3])
                locations = ", ".join(set(loc["dir"] for loc in dup["locations"]))
                f.write(f"| `{filename_short}` | {dup['count']} | {dup['dirs']} | ")
                f.write(f"{sizes_str} | {locations} |\n")

        f.write("\n---\n\n")
        f.write("## 🎯 RECOMMENDATIONS\n\n")
        f.write("### ✅ Safe to Delete Immediately\n\n")
        f.write(f"- **{len(identical):,} identical filename duplicates**\n")
        f.write(f"- **Space savings: {total_identical_wasted / 1024:.1f} MB**\n")
        f.write("- Keep one copy (preferably in p-market), delete all others\n\n")

        f.write("### ⚠️  Review Before Deleting\n\n")
        f.write(f"- **{len(similar):,} similar filename duplicates**\n")
        f.write("- Same filename and size, but different content\n")
        f.write("- Compare content before deciding which to keep\n\n")

        f.write("### ❌ Keep All Versions\n\n")
        f.write(f"- **{len(different):,} different filename duplicates**\n")
        f.write("- Different sizes indicate different content\n")
        f.write("- Each version may serve a different purpose\n\n")

        f.write("---\n\n")
        f.write(
            f"**Report generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        )
        f.write(f"**Report saved:** {OUTPUT_REPORT}\n")

    print(f"\n✅ Report saved: {OUTPUT_REPORT}")


def main():
    """Run filename duplicate comparison."""

    print("=" * 70)
    print("📁 FILENAME DUPLICATE COMPARISON")
    print("=" * 70)

    # Step 1: Scan directories
    filename_index = scan_directories()

    # Step 2: Analyze duplicates
    identical, similar, different = analyze_filename_duplicates(filename_index)

    print("\n" + "=" * 70)
    print("✅ FILENAME DUPLICATE COMPARISON COMPLETE!")
    print("=" * 70)
    print(f"\n📄 Report: {OUTPUT_REPORT}")
    print("=" * 70)


if __name__ == "__main__":
    main()
