#!/usr/bin/env python3
"""
DUPLICATE REVIEW - CLEAN & ACTIONABLE
=======================================
Reviews duplicates across directories and provides clear recommendations.
"""

import csv
from pathlib import Path
from datetime import datetime
from collections import defaultdict

# ============================================================
# Configuration
# ============================================================

DUPLICATE_CSV = Path("/Users/steven/python-marketplace-inventory/DUPLICATES_TO_REMOVE.csv")
OUTPUT_REPORT = Path("/Users/steven/python-marketplace-inventory/DUPLICATE_REVIEW.md")

# ============================================================
# Analysis
# ============================================================

def review_duplicates():
    """Review and summarize duplicates."""
    
    print("="*70)
    print("🔍 DUPLICATE REVIEW")
    print("="*70)
    
    if not DUPLICATE_CSV.exists():
        print("❌ Duplicate CSV not found")
        return
    
    # Load duplicates
    duplicates = []
    with open(DUPLICATE_CSV, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            duplicates.append(row)
    
    print(f"\n📊 Total duplicate entries: {len(duplicates):,}")
    
    # Group by original file
    by_original = defaultdict(list)
    for dup in duplicates:
        key = f"{dup['original_dir']}/{dup['original_path']}"
        by_original[key].append(dup)
    
    print(f"📊 Unique original files with duplicates: {len(by_original):,}")
    
    # Calculate totals
    total_wasted = sum(float(d['wasted_mb']) for d in duplicates)
    print(f"💾 Total wasted space: {total_wasted:.1f} MB")
    
    # Analyze by directory
    print(f"\n📊 Duplicates by Directory:")
    by_dir = defaultdict(lambda: {"count": 0, "wasted": 0.0})
    for dup in duplicates:
        dir_name = dup['duplicate_dir']
        by_dir[dir_name]["count"] += 1
        by_dir[dir_name]["wasted"] += float(dup['wasted_mb'])
    
    for dir_name, data in sorted(by_dir.items(), key=lambda x: x[1]["wasted"], reverse=True):
        print(f"   {dir_name:<40} {data['count']:>6} files  {data['wasted']:>10.1f} MB")
    
    # Analyze by file type
    print(f"\n📊 Duplicates by File Type:")
    by_type = defaultdict(lambda: {"count": 0, "wasted": 0.0})
    for dup in duplicates:
        path = dup['duplicate_path']
        ext = Path(path).suffix.lower() or "no_extension"
        by_type[ext]["count"] += 1
        by_type[ext]["wasted"] += float(dup['wasted_mb'])
    
    for ext, data in sorted(by_type.items(), key=lambda x: x[1]["wasted"], reverse=True)[:15]:
        print(f"   {ext:<20} {data['count']:>6} files  {data['wasted']:>10.1f} MB")
    
    # Top 30 duplicates by wasted space
    print(f"\n🔍 Top 30 Duplicates by Wasted Space:")
    print(f"{'Original File':<70} {'Copies':>8} {'Wasted':>10}")
    print("-" * 90)
    
    sorted_dupes = sorted(by_original.items(), 
                         key=lambda x: sum(float(d['wasted_mb']) for d in x[1]), 
                         reverse=True)
    
    for orig_path, dup_list in sorted_dupes[:30]:
        copies = len(dup_list)
        wasted = sum(float(d['wasted_mb']) for d in dup_list)
        orig_short = orig_path[:68] + '...' if len(orig_path) > 70 else orig_path
        print(f"{orig_short:<70} {copies:>8} {wasted:>9.1f} MB")
    
    # Generate report
    generate_report(by_original, by_dir, by_type, total_wasted)


def generate_report(by_original, by_dir, by_type, total_wasted):
    """Generate clean duplicate review report."""
    
    with open(OUTPUT_REPORT, 'w', encoding='utf-8') as f:
        f.write("# 🔍 DUPLICATE REVIEW REPORT\n\n")
        f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        f.write("---\n\n")
        f.write("## 📊 SUMMARY\n\n")
        f.write(f"| Metric | Value |\n")
        f.write(f"|--------|-------|\n")
        f.write(f"| **Total Duplicate Entries** | {sum(len(v) for v in by_original.values()):,} |\n")
        f.write(f"| **Unique Original Files** | {len(by_original):,} |\n")
        f.write(f"| **Total Wasted Space** | {total_wasted:.1f} MB |\n\n")
        
        f.write("---\n\n")
        f.write("## 📂 DUPLICATES BY DIRECTORY\n\n")
        f.write("| Directory | Duplicate Files | Wasted Space |\n")
        f.write("|-----------|----------------|-------------|\n")
        
        for dir_name, data in sorted(by_dir.items(), key=lambda x: x[1]["wasted"], reverse=True):
            f.write(f"| {dir_name} | {data['count']:,} | {data['wasted']:.1f} MB |\n")
        
        f.write("\n---\n\n")
        f.write("## 📄 DUPLICATES BY FILE TYPE\n\n")
        f.write("| Extension | Files | Wasted Space |\n")
        f.write("|-----------|-------|-------------|\n")
        
        for ext, data in sorted(by_type.items(), key=lambda x: x[1]["wasted"], reverse=True)[:15]:
            f.write(f"| {ext} | {data['count']:,} | {data['wasted']:.1f} MB |\n")
        
        f.write("\n---\n\n")
        f.write("## 🔍 TOP 30 LARGEST DUPLICATES\n\n")
        f.write("| Original File | Copies | Wasted Space |\n")
        f.write("|--------------|--------|-------------|\n")
        
        sorted_dupes = sorted(by_original.items(), 
                             key=lambda x: sum(float(d['wasted_mb']) for d in x[1]), 
                             reverse=True)
        
        for orig_path, dup_list in sorted_dupes[:30]:
            copies = len(dup_list)
            wasted = sum(float(d['wasted_mb']) for d in dup_list)
            f.write(f"| `{orig_path[:60]}...` | {copies} | {wasted:.1f} MB |\n")
        
        f.write("\n---\n\n")
        f.write("## ✅ RECOMMENDATIONS\n\n")
        f.write("### Safe to Delete\n\n")
        f.write("The following duplicate groups can be safely deleted:\n\n")
        f.write("1. **Backup files** - Old versions with `_OLD` or `_BACKUP` suffix\n")
        f.write("2. **Worktree copies** - Files in `.claude/worktrees/` directories\n")
        f.write("3. **Git objects** - Files in `.git/` directories\n")
        f.write("4. **node_modules** - Dependency copies in `node_modules/`\n")
        f.write("5. **CSV exports** - Multiple copies of same data export\n\n")
        
        f.write("### Keep Originals In\n\n")
        f.write("- **p-market/** - Your final organized marketplace\n")
        f.write("- **python-marketplace-inventory/** - Analysis tools\n\n")
        
        f.write("### Archive or Delete\n\n")
        f.write("- **PYTHON_MARKETPLACE_MASTER/** - Can be archived after verification\n")
        f.write("- **agent-transcripts/** - Unique content, keep\n")
        f.write("- **agent_forge/** - Unique content, keep\n\n")
        
        f.write("---\n\n")
        f.write(f"**Report generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    print(f"\n✅ Report saved: {OUTPUT_REPORT}")


if __name__ == "__main__":
    review_duplicates()
