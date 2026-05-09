#!/usr/bin/env python3
"""
DUPLICATE IDENTITY ANALYSIS
=============================
Analyzes duplicates to identify:
- Truly identical files (same content, same hash)
- Similar files (same name, different content)
- Different files (completely different)

Provides clear recommendations on what's safe to delete.
"""

import csv
import hashlib
from pathlib import Path
from datetime import datetime
from collections import defaultdict

# ============================================================
# Configuration
# ============================================================

DUPLICATE_CSV = Path(
    "/Users/steven/python-marketplace-inventory/DUPLICATES_TO_REMOVE.csv"
)
OUTPUT_REPORT = Path(
    "/Users/steven/python-marketplace-inventory/DUPLICATE_IDENTITY_ANALYSIS.md"
)

# ============================================================
# Analysis Functions
# ============================================================


def compute_file_hash(file_path: Path) -> str:
    """Compute SHA256 hash of file."""
    sha256 = hashlib.sha256()
    try:
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                sha256.update(chunk)
        return sha256.hexdigest()
    except:
        return ""


def analyze_duplicate_identity():
    """Analyze duplicates to identify truly identical files."""

    print("=" * 70)
    print("🔍 DUPLICATE IDENTITY ANALYSIS")
    print("=" * 70)

    if not DUPLICATE_CSV.exists():
        print("❌ Duplicate CSV not found")
        return

    # Load duplicates
    duplicates = []
    with open(DUPLICATE_CSV, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            duplicates.append(row)

    print(f"\n📊 Loaded {len(duplicates):,} duplicate entries")

    # Group by original file
    by_original = defaultdict(list)
    for dup in duplicates:
        key = f"{dup['original_dir']}/{dup['original_path']}"
        by_original[key].append(dup)

    print(f"📊 Unique original files: {len(by_original):,}")

    # Analyze each duplicate group
    identity_results = {
        "identical": [],
        "similar": [],
        "different": [],
        "errors": [],
    }

    print("\n🔍 Analyzing duplicate groups...")

    for i, (orig_path, dup_list) in enumerate(by_original.items()):
        if i % 100 == 0:
            print(f"   Processed {i}/{len(by_original)} groups...")

        # Get all file paths
        all_paths = []

        # Add original
        orig_dir = dup_list[0]["original_dir"]
        orig_rel = dup_list[0]["original_path"]
        all_paths.append(
            {
                "dir": orig_dir,
                "path": orig_rel,
                "full_path": f"/Users/steven/{orig_dir}/{orig_rel}",
                "is_original": True,
            }
        )

        # Add duplicates
        for dup in dup_list:
            all_paths.append(
                {
                    "dir": dup["duplicate_dir"],
                    "path": dup["duplicate_path"],
                    "full_path": f"/Users/steven/{dup['duplicate_dir']}/{dup['duplicate_path']}",
                    "is_original": False,
                }
            )

        # Compute hashes
        hashes = {}
        for file_info in all_paths:
            file_path = Path(file_info["full_path"])
            if file_path.exists():
                file_hash = compute_file_hash(file_path)
                if file_hash:
                    hashes[file_info["full_path"]] = file_hash

        # Analyze identity
        unique_hashes = set(hashes.values())

        if len(unique_hashes) == 1:
            # All files are identical
            identity_results["identical"].append(
                {
                    "original": orig_path,
                    "count": len(all_paths),
                    "hash": list(unique_hashes)[0],
                    "wasted_mb": sum(float(d.get("wasted_mb", 0)) for d in dup_list),
                }
            )
        elif len(unique_hashes) == 2:
            # Some files are similar (2 versions)
            identity_results["similar"].append(
                {
                    "original": orig_path,
                    "count": len(all_paths),
                    "unique_versions": len(unique_hashes),
                    "wasted_mb": sum(float(d.get("wasted_mb", 0)) for d in dup_list),
                }
            )
        else:
            # Multiple different versions
            identity_results["different"].append(
                {
                    "original": orig_path,
                    "count": len(all_paths),
                    "unique_versions": len(unique_hashes),
                    "wasted_mb": sum(float(d.get("wasted_mb", 0)) for d in dup_list),
                }
            )

    # Print summary
    print(f"\n{'='*70}")
    print("📊 IDENTITY ANALYSIS RESULTS")
    print(f"{'='*70}")

    print(
        f"\n✅ Truly Identical (same content): {len(identity_results['identical']):,} groups"
    )
    print(f"⚠️  Similar (2 versions): {len(identity_results['similar']):,} groups")
    print(
        f"❌ Different (multiple versions): {len(identity_results['different']):,} groups"
    )

    # Calculate space savings
    identical_wasted = sum(g["wasted_mb"] for g in identity_results["identical"])
    similar_wasted = sum(g["wasted_mb"] for g in identity_results["similar"])
    different_wasted = sum(g["wasted_mb"] for g in identity_results["different"])

    print("\n💾 Space Analysis:")
    print(f"   Identical files waste: {identical_wasted:.1f} MB (SAFE to delete)")
    print(f"   Similar files waste: {similar_wasted:.1f} MB (REVIEW before deleting)")
    print(f"   Different files waste: {different_wasted:.1f} MB (KEEP all versions)")

    # Show top 20 identical groups
    print("\n🔍 Top 20 Identical Duplicate Groups (SAFE TO DELETE):")
    print(f"{'Original File':<70} {'Copies':>8} {'Wasted':>10}")
    print("-" * 90)

    sorted_identical = sorted(
        identity_results["identical"], key=lambda x: x["wasted_mb"], reverse=True
    )
    for group in sorted_identical[:20]:
        orig_short = (
            group["original"][:68] + "..."
            if len(group["original"]) > 70
            else group["original"]
        )
        print(f"{orig_short:<70} {group['count']:>8} {group['wasted_mb']:>9.1f} MB")

    # Generate report
    generate_identity_report(
        identity_results, identical_wasted, similar_wasted, different_wasted
    )


def generate_identity_report(
    identity_results, identical_wasted, similar_wasted, different_wasted
):
    """Generate comprehensive identity analysis report."""

    with open(OUTPUT_REPORT, "w", encoding="utf-8") as f:
        f.write("# 🔍 DUPLICATE IDENTITY ANALYSIS REPORT\n\n")
        f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

        f.write("---\n\n")
        f.write("## 📊 EXECUTIVE SUMMARY\n\n")
        f.write("| Category | Groups | Wasted Space | Action |\n")
        f.write("|----------|--------|-------------|--------|\n")
        f.write(
            f"| **✅ Truly Identical** | {len(identity_results['identical']):,} | {identical_wasted:.1f} MB | SAFE to delete duplicates |\n"
        )
        f.write(
            f"| **⚠️  Similar (2 versions)** | {len(identity_results['similar']):,} | {similar_wasted:.1f} MB | REVIEW before deleting |\n"
        )
        f.write(
            f"| **❌ Different (multiple)** | {len(identity_results['different']):,} | {different_wasted:.1f} MB | KEEP all versions |\n\n"
        )

        f.write("---\n\n")
        f.write("## ✅ TRULY IDENTICAL FILES (SAFE TO DELETE DUPLICATES)\n\n")
        f.write(
            f"**{len(identity_results['identical']):,} groups** wasting **{identical_wasted:.1f} MB**\n\n"
        )
        f.write(
            "These files have identical content across all copies. Safe to keep only one copy.\n\n"
        )

        f.write("| Original File | Copies | Wasted Space |\n")
        f.write("|--------------|--------|-------------|\n")

        sorted_identical = sorted(
            identity_results["identical"], key=lambda x: x["wasted_mb"], reverse=True
        )
        for group in sorted_identical[:50]:
            f.write(
                f"| `{group['original'][:60]}...` | {group['count']} | {group['wasted_mb']:.1f} MB |\n"
            )

        f.write("\n---\n\n")
        f.write("## ⚠️  SIMILAR FILES (2 VERSIONS - REVIEW NEEDED)\n\n")
        f.write(
            f"**{len(identity_results['similar']):,} groups** wasting **{similar_wasted:.1f} MB**\n\n"
        )
        f.write("These files have 2 different versions. Review before deleting.\n\n")

        f.write("| Original File | Versions | Wasted Space |\n")
        f.write("|--------------|----------|-------------|\n")

        sorted_similar = sorted(
            identity_results["similar"], key=lambda x: x["wasted_mb"], reverse=True
        )
        for group in sorted_similar[:30]:
            f.write(
                f"| `{group['original'][:60]}...` | {group['unique_versions']} | {group['wasted_mb']:.1f} MB |\n"
            )

        f.write("\n---\n\n")
        f.write("## ❌ DIFFERENT FILES (MULTIPLE VERSIONS - KEEP ALL)\n\n")
        f.write(
            f"**{len(identity_results['different']):,} groups** wasting **{different_wasted:.1f} MB**\n\n"
        )
        f.write("These files have multiple different versions. Keep all versions.\n\n")

        f.write("| Original File | Versions | Wasted Space |\n")
        f.write("|--------------|----------|-------------|\n")

        sorted_different = sorted(
            identity_results["different"], key=lambda x: x["wasted_mb"], reverse=True
        )
        for group in sorted_different[:30]:
            f.write(
                f"| `{group['original'][:60]}...` | {group['unique_versions']} | {group['wasted_mb']:.1f} MB |\n"
            )

        f.write("\n---\n\n")
        f.write("## 🎯 RECOMMENDATIONS\n\n")
        f.write("### ✅ Safe to Delete Immediately\n\n")
        f.write(
            f"- **{len(identity_results['identical']):,} identical duplicate groups**\n"
        )
        f.write(f"- **Space savings: {identical_wasted:.1f} MB**\n")
        f.write("- Keep one copy, delete all others\n\n")

        f.write("### ⚠️  Review Before Deleting\n\n")
        f.write(f"- **{len(identity_results['similar']):,} similar file groups**\n")
        f.write(f"- **Space savings: {similar_wasted:.1f} MB**\n")
        f.write("- Compare versions, keep the best one\n\n")

        f.write("### ❌ Keep All Versions\n\n")
        f.write(f"- **{len(identity_results['different']):,} different file groups**\n")
        f.write(f"- **Space savings: {different_wasted:.1f} MB** (but don't delete!)\n")
        f.write("- Each version serves a different purpose\n\n")

        f.write("---\n\n")
        f.write(
            f"**Report generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        )
        f.write(f"**Report saved:** {OUTPUT_REPORT}\n")

    print(f"\n✅ Report saved: {OUTPUT_REPORT}")


if __name__ == "__main__":
    analyze_duplicate_identity()
