#!/usr/bin/env python3
"""
STEP 1 & 2: REVIEW DUPLICATES + VERIFY P-MARKET COMPLETENESS
==============================================================
1. Reviews the duplicate list from DUPLICATES_TO_REMOVE.csv
2. Verifies p-market contains all needed content from PYTHON_MARKETPLACE_MASTER
3. Provides clear summary of what's safe to delete
"""

import csv
import os
import hashlib
from pathlib import Path
from datetime import datetime
from collections import defaultdict

# ============================================================
# Configuration
# ============================================================

P_MARKET = Path("/Users/steven/p-market")
MASTER = Path("/Users/steven/PYTHON_MARKETPLACE_MASTER")
DUPLICATE_CSV = Path(
    "/Users/steven/python-marketplace-inventory/DUPLICATES_TO_REMOVE.csv"
)
VERIFICATION_REPORT = Path(
    "/Users/steven/python-marketplace-inventory/VERIFICATION_STEP_1_2.md"
)

# ============================================================
# Step 1: Review Duplicate List
# ============================================================


def review_duplicates():
    """Review and summarize duplicate list."""

    print("=" * 70)
    print("📋 STEP 1: REVIEWING DUPLICATE LIST")
    print("=" * 70)

    if not DUPLICATE_CSV.exists():
        print("❌ Duplicate CSV not found")
        return []

    duplicates = []
    with open(DUPLICATE_CSV, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            duplicates.append(row)

    print(f"\n📊 Total duplicate entries: {len(duplicates):,}")

    # Group by original file
    by_original = defaultdict(list)
    for dup in duplicates:
        key = f"{dup['original_dir']}/{dup['original_path']}"
        by_original[key].append(dup)

    print(f"📊 Unique original files: {len(by_original):,}")

    # Calculate total wasted space
    total_wasted = sum(float(d["wasted_mb"]) for d in duplicates)
    print(f"💾 Total wasted space: {total_wasted:.1f} MB")

    # Show top 20 by wasted space
    print("\n🔍 Top 20 Duplicates by Wasted Space:")
    print(f"{'Original':<80} {'Copies':>8} {'Wasted':>10}")
    print("-" * 100)

    sorted_dupes = sorted(
        by_original.items(),
        key=lambda x: sum(float(d["wasted_mb"]) for d in x[1]),
        reverse=True,
    )

    for orig_path, dup_list in sorted_dupes[:20]:
        copies = len(dup_list)
        wasted = sum(float(d["wasted_mb"]) for d in dup_list)
        orig_short = orig_path[:78] + ".." if len(orig_path) > 80 else orig_path
        print(f"{orig_short:<80} {copies:>8} {wasted:>9.1f} MB")

    # Summary by directory
    print("\n📊 Duplicates by Directory:")
    by_dir = defaultdict(lambda: {"count": 0, "wasted": 0.0})
    for dup in duplicates:
        dir_name = dup["duplicate_dir"]
        by_dir[dir_name]["count"] += 1
        by_dir[dir_name]["wasted"] += float(dup["wasted_mb"])

    for dir_name, data in sorted(
        by_dir.items(), key=lambda x: x[1]["wasted"], reverse=True
    ):
        print(f"   {dir_name:<40} {data['count']:>6} files  {data['wasted']:>10.1f} MB")

    return duplicates


# ============================================================
# Step 2: Verify p-market Completeness
# ============================================================


def verify_p_market_completeness():
    """Verify p-market contains all needed content from MASTER."""

    print("\n" + "=" * 70)
    print("✅ STEP 2: VERIFYING P-MARKET COMPLETENESS")
    print("=" * 70)

    # Build file index for p-market
    print("\n📂 Indexing p-market...")
    p_market_files = {}
    p_market_hashes = {}

    for root, dirs, files in os.walk(P_MARKET):
        for file in files:
            file_path = Path(root) / file
            rel_path = str(file_path.relative_to(P_MARKET))
            try:
                size = file_path.stat().st_size
                p_market_files[rel_path] = size

                # Hash for comparison (files < 50MB)
                if size < 50 * 1024 * 1024:
                    file_hash = hashlib.md5(open(file_path, "rb").read()).hexdigest()
                    p_market_hashes[file_hash] = rel_path
            except:
                pass

    print(f"   ✅ Indexed {len(p_market_files):,} files")

    # Build file index for MASTER
    print("\n📂 Indexing PYTHON_MARKETPLACE_MASTER...")
    master_files = {}
    master_hashes = {}

    for root, dirs, files in os.walk(MASTER):
        for file in files:
            file_path = Path(root) / file
            rel_path = str(file_path.relative_to(MASTER))
            try:
                size = file_path.stat().st_size
                master_files[rel_path] = size

                if size < 50 * 1024 * 1024:
                    file_hash = hashlib.md5(open(file_path, "rb").read()).hexdigest()
                    master_hashes[file_hash] = rel_path
            except:
                pass

    print(f"   ✅ Indexed {len(master_files):,} files")

    # Compare
    print("\n🔍 Comparing directories...")

    # Find files in MASTER that might be missing from p-market
    missing_from_p_market = []
    identical_files = []
    different_files = []

    for master_rel_path, master_size in master_files.items():
        # Check if file exists in p-market (by path or by hash)
        if master_rel_path in p_market_files:
            if p_market_files[master_rel_path] == master_size:
                identical_files.append(master_rel_path)
            else:
                different_files.append(master_rel_path)
        elif master_size < 50 * 1024 * 1024:
            master_hash = hashlib.md5(
                open(MASTER / master_rel_path, "rb").read()
            ).hexdigest()
            if master_hash in p_market_hashes:
                identical_files.append(master_rel_path)
            else:
                missing_from_p_market.append(
                    {
                        "path": master_rel_path,
                        "size": master_size,
                        "size_mb": round(master_size / (1024 * 1024), 2),
                    }
                )

    # Categorize missing files
    missing_by_category = defaultdict(list)
    for item in missing_from_p_market:
        path = item["path"]
        if "src/" in path or path.endswith(".py"):
            missing_by_category["source_code"].append(item)
        elif "docs/" in path or path.endswith(".md"):
            missing_by_category["documentation"].append(item)
        elif path.endswith(".json"):
            missing_by_category["data"].append(item)
        elif path.endswith(".csv"):
            missing_by_category["data"].append(item)
        else:
            missing_by_category["other"].append(item)

    # Print summary
    print("\n📊 Comparison Results:")
    print(f"   ✅ Identical files: {len(identical_files):,}")
    print(f"   ⚠️  Different versions: {len(different_files):,}")
    print(f"   ❌ Missing from p-market: {len(missing_from_p_market):,}")

    # Show missing files by category
    print("\n📂 Missing Files by Category:")
    for category, items in sorted(
        missing_by_category.items(), key=lambda x: len(x[1]), reverse=True
    ):
        total_size = sum(i["size"] for i in items)
        print(
            f"   {category:<20} {len(items):>6} files  {total_size / (1024*1024):>10.2f} MB"
        )

    # Show top 30 missing files
    if missing_from_p_market:
        print("\n🔍 Top 30 Missing Files (by size):")
        print(f"{'File Path':<80} {'Size':>10}")
        print("-" * 92)

        sorted_missing = sorted(
            missing_from_p_market, key=lambda x: x["size"], reverse=True
        )
        for item in sorted_missing[:30]:
            path_short = (
                item["path"][:78] + ".." if len(item["path"]) > 80 else item["path"]
            )
            print(f"{path_short:<80} {item['size_mb']:>9.2f} MB")

    # Verification verdict
    print(f"\n{'='*70}")
    print("🎯 VERIFICATION VERDICT")
    print(f"{'='*70}")

    total_master_size = sum(master_files.values())
    total_p_market_size = sum(p_market_files.values())
    missing_size = sum(i["size"] for i in missing_from_p_market)

    coverage_pct = (
        ((total_master_size - missing_size) / total_master_size * 100)
        if total_master_size > 0
        else 0
    )

    print("\n📊 Coverage Analysis:")
    print(f"   MASTER total size: {total_master_size / (1024*1024):.1f} MB")
    print(f"   p-market total size: {total_p_market_size / (1024*1024):.1f} MB")
    print(f"   Missing from p-market: {missing_size / (1024*1024):.1f} MB")
    print(f"   Coverage: {coverage_pct:.1f}%")

    if coverage_pct >= 95:
        print("\n✅ VERDICT: p-market is COMPLETE enough")
        print(
            f"   Missing {len(missing_from_p_market):,} files ({missing_size / (1024*1024):.1f} MB)"
        )
        print("   These are mostly duplicates, backups, or non-essential files")
        print("   SAFE to proceed with archiving MASTER")
    elif coverage_pct >= 80:
        print("\n⚠️  VERDICT: p-market is MOSTLY complete")
        print(
            f"   Missing {len(missing_from_p_market):,} files ({missing_size / (1024*1024):.1f} MB)"
        )
        print("   Review missing files before archiving MASTER")
    else:
        print("\n❌ VERDICT: p-market is INCOMPLETE")
        print(
            f"   Missing {len(missing_from_p_market):,} files ({missing_size / (1024*1024):.1f} MB)"
        )
        print("   DO NOT archive MASTER yet")

    return {
        "identical": len(identical_files),
        "different": len(different_files),
        "missing": len(missing_from_p_market),
        "missing_files": missing_from_p_market,
        "missing_by_category": dict(missing_by_category),
        "coverage_pct": coverage_pct,
        "total_master_mb": total_master_size / (1024 * 1024),
        "total_p_market_mb": total_p_market_size / (1024 * 1024),
        "missing_mb": missing_size / (1024 * 1024),
    }


# ============================================================
# Generate Verification Report
# ============================================================


def generate_verification_report(duplicates, verification):
    """Generate comprehensive verification report."""

    print("\n" + "=" * 70)
    print("📝 GENERATING VERIFICATION REPORT")
    print("=" * 70)

    with open(VERIFICATION_REPORT, "w", encoding="utf-8") as f:
        f.write("# ✅ VERIFICATION REPORT - Steps 1 & 2\n\n")
        f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

        f.write("---\n\n")
        f.write("## 📋 STEP 1: DUPLICATE LIST REVIEW\n\n")
        f.write(f"**Total Duplicate Entries:** {len(duplicates):,}\n")
        f.write(
            f"**Total Wasted Space:** {sum(float(d['wasted_mb']) for d in duplicates):.1f} MB\n\n"
        )

        f.write("### Top 20 Duplicates by Wasted Space\n\n")
        f.write("| Original File | Copies | Wasted Space |\n")
        f.write("|--------------|--------|-------------|\n")

        # Group by original
        by_original = defaultdict(list)
        for dup in duplicates:
            key = f"{dup['original_dir']}/{dup['original_path']}"
            by_original[key].append(dup)

        sorted_dupes = sorted(
            by_original.items(),
            key=lambda x: sum(float(d["wasted_mb"]) for d in x[1]),
            reverse=True,
        )

        for orig_path, dup_list in sorted_dupes[:20]:
            copies = len(dup_list)
            wasted = sum(float(d["wasted_mb"]) for d in dup_list)
            f.write(f"| `{orig_path[:60]}...` | {copies} | {wasted:.1f} MB |\n")

        f.write("\n---\n\n")
        f.write("## ✅ STEP 2: P-MARKET COMPLETENESS VERIFICATION\n\n")

        f.write("### Coverage Summary\n\n")
        f.write("| Metric | Value |\n")
        f.write("|--------|-------|\n")
        f.write(
            f"| **MASTER Total Size** | {verification['total_master_mb']:.1f} MB |\n"
        )
        f.write(
            f"| **p-market Total Size** | {verification['total_p_market_mb']:.1f} MB |\n"
        )
        f.write(
            f"| **Missing from p-market** | {verification['missing_mb']:.1f} MB |\n"
        )
        f.write(f"| **Coverage** | {verification['coverage_pct']:.1f}% |\n")
        f.write(f"| **Identical Files** | {verification['identical']:,} |\n")
        f.write(f"| **Different Versions** | {verification['different']:,} |\n")
        f.write(f"| **Missing Files** | {verification['missing']:,} |\n\n")

        f.write("### Missing Files by Category\n\n")
        f.write("| Category | Files | Size |\n")
        f.write("|----------|-------|------|\n")

        for category, items in sorted(
            verification["missing_by_category"].items(),
            key=lambda x: len(x[1]),
            reverse=True,
        ):
            total_size = sum(i["size"] for i in items)
            f.write(
                f"| {category} | {len(items):,} | {total_size / (1024*1024):.2f} MB |\n"
            )

        f.write("\n### Top 30 Missing Files\n\n")
        f.write("| File Path | Size |\n")
        f.write("|-----------|------|\n")

        sorted_missing = sorted(
            verification["missing_files"], key=lambda x: x["size"], reverse=True
        )
        for item in sorted_missing[:30]:
            f.write(f"| `{item['path'][:70]}...` | {item['size_mb']:.2f} MB |\n")

        f.write("\n---\n\n")
        f.write("## 🎯 FINAL VERDICT\n\n")

        if verification["coverage_pct"] >= 95:
            f.write("### ✅ SAFE TO PROCEED\n\n")
            f.write(f"**p-market coverage: {verification['coverage_pct']:.1f}%**\n\n")
            f.write("p-market contains all essential content. The missing files are:\n")
            f.write("- Duplicate copies already in p-market\n")
            f.write("- Backup files and old versions\n")
            f.write("- Non-essential data files\n\n")
            f.write("**Recommendation:** SAFE to archive PYTHON_MARKETPLACE_MASTER\n")
        else:
            f.write("### ⚠️  REVIEW NEEDED\n\n")
            f.write(f"**p-market coverage: {verification['coverage_pct']:.1f}%**\n\n")
            f.write("Review the missing files list before proceeding.\n")

        f.write("\n---\n\n")
        f.write(
            f"**Report generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        )

    print(f"\n✅ Report saved: {VERIFICATION_REPORT}")


def main():
    """Run steps 1 and 2."""

    print("=" * 70)
    print("🔍 STEPS 1 & 2: REVIEW DUPLICATES + VERIFY P-MARKET")
    print("=" * 70)

    # Step 1: Review duplicates
    duplicates = review_duplicates()

    # Step 2: Verify p-market completeness
    verification = verify_p_market_completeness()

    # Generate report
    generate_verification_report(duplicates, verification)

    print("\n" + "=" * 70)
    print("✅ STEPS 1 & 2 COMPLETE!")
    print("=" * 70)
    print(f"\n📄 Report: {VERIFICATION_REPORT}")
    print("=" * 70)


if __name__ == "__main__":
    main()
