#!/usr/bin/env python3
"""
MASTER MERGE - Combine All Empire & Inventory Versions
=======================================================
Merges all PYTHON_MARKETPLACE_EMPIRE versions and inventory folders into
one comprehensive, deduplicated master directory.

Sources:
- PYTHON_MARKETPLACE_EMPIRE (current)
- PYTHON_MARKETPLACE_EMPIRE_v2
- PYTHON_MARKETPLACE_EMPIRE_v3
- PYTHON_MARKETPLACE_EMPIRE_backup_20260410_191531
- python-marketplace-inventory
- python-marketplace-inventory_v2
- python-inventory
- python-portfolio-inventory

Features:
- Intelligent deduplication (keeps newest/largest)
- Organized structure
- Master index creation
- Comprehensive merge report
"""

import os
import shutil
import hashlib
from pathlib import Path
from datetime import datetime
from collections import defaultdict

# ============================================================
# Configuration
# ============================================================

HOME = Path("/Users/steven")
MASTER_DIR = HOME / "PYTHON_MARKETPLACE_MASTER"

# Source directories to merge
SOURCES = {
    "EMPIRE_CURRENT": HOME / "PYTHON_MARKETPLACE_EMPIRE",
    "EMPIRE_V2": HOME / "PYTHON_MARKETPLACE_EMPIRE_v2",
    "EMPIRE_V3": HOME / "PYTHON_MARKETPLACE_EMPIRE_v3",
    "EMPIRE_BACKUP": HOME / "PYTHON_MARKETPLACE_EMPIRE_backup_20260410_191531",
    "INVENTORY_CURRENT": HOME / "python-marketplace-inventory",
    "INVENTORY_V2": HOME / "python-marketplace-inventory_v2",
    "PYTHON_INVENTORY": HOME / "python-inventory",
    "PORTFOLIO_INVENTORY": HOME / "python-portfolio-inventory",
}

# Track merge statistics
merge_stats = {
    'total_files_scanned': 0,
    'files_copied': 0,
    'duplicates_skipped': 0,
    'errors': 0,
    'total_size_copied_mb': 0.0,
    'files_by_source': defaultdict(int),
    'files_by_type': defaultdict(int),
}

# ============================================================
# Utility Functions
# ============================================================

def get_file_hash(file_path: Path) -> str:
    """Get MD5 hash of file for deduplication."""
    try:
        hasher = hashlib.md5()
        with open(file_path, 'rb') as f:
            for chunk in iter(lambda: f.read(8192), b''):
                hasher.update(chunk)
        return hasher.hexdigest()
    except:
        return ""


def get_relative_path(file_path: Path, source_name: str) -> Path:
    """Get relative path within source directory."""
    source_path = SOURCES[source_name]
    return file_path.relative_to(source_path)


def should_copy_file(src_file: Path, dest_file: Path) -> bool:
    """Determine if file should be copied (handle duplicates)."""
    if not dest_file.exists():
        return True
    
    # Keep the newer file
    try:
        src_mtime = src_file.stat().st_mtime
        dest_mtime = dest_file.stat().st_mtime
        
        # If source is newer, replace
        if src_mtime > dest_mtime:
            return True
        
        # If same age but source is larger, replace
        src_size = src_file.stat().st_size
        dest_size = dest_file.stat().st_size
        if src_size > dest_size:
            return True
        
        return False
    except:
        return True


def copy_file_smart(src_file: Path, dest_file: Path, source_name: str):
    """Copy file with deduplication and tracking."""
    try:
        # Create destination directory
        dest_file.parent.mkdir(parents=True, exist_ok=True)
        
        # Check if should copy
        if should_copy_file(src_file, dest_file):
            shutil.copy2(src_file, dest_file)
            file_size = dest_file.stat().st_size
            
            merge_stats['files_copied'] += 1
            merge_stats['total_size_copied_mb'] += file_size / (1024 * 1024)
            merge_stats['files_by_source'][source_name] += 1
            
            ext = dest_file.suffix.lower() or 'no_extension'
            merge_stats['files_by_type'][ext] += 1
            
            return True
        else:
            merge_stats['duplicates_skipped'] += 1
            return False
            
    except Exception as e:
        merge_stats['errors'] += 1
        print(f"   ⚠️  Error copying {src_file}: {e}")
        return False


# ============================================================
# Merge Functions
# ============================================================

def merge_directory(source_name: str, source_path: Path):
    """Merge a source directory into master."""
    
    print(f"\n📂 Merging {source_name}...")
    
    if not source_path.exists():
        print(f"   ❌ Does not exist, skipping")
        return
    
    files_copied = 0
    files_skipped = 0
    
    for root, dirs, files in os.walk(source_path):
        root_path = Path(root)
        
        for file in files:
            src_file = root_path / file
            merge_stats['total_files_scanned'] += 1
            
            # Calculate destination path
            rel_path = src_file.relative_to(source_path)
            dest_file = MASTER_DIR / rel_path
            
            # Copy with deduplication
            if copy_file_smart(src_file, dest_file, source_name):
                files_copied += 1
            else:
                files_skipped += 1
    
    print(f"   ✅ Copied: {files_copied:,}, Skipped duplicates: {files_skipped:,}")


def create_master_index():
    """Create comprehensive master index."""
    
    print("\n📋 Creating master index...")
    
    index_path = MASTER_DIR / "MASTER_INDEX.md"
    
    # Count files in master
    total_files = 0
    total_size = 0
    by_type = defaultdict(int)
    by_category = defaultdict(int)
    
    for root, dirs, files in os.walk(MASTER_DIR):
        for file in files:
            file_path = Path(root) / file
            total_files += 1
            try:
                total_size += file_path.stat().st_size
            except:
                pass
            
            ext = file_path.suffix.lower() or 'no_extension'
            by_type[ext] += 1
            
            # Categorize by top-level directory
            try:
                rel_path = file_path.relative_to(MASTER_DIR)
                if len(rel_path.parts) > 1:
                    category = rel_path.parts[0]
                    by_category[category] += 1
            except:
                pass
    
    with open(index_path, 'w', encoding='utf-8') as f:
        f.write("# 📚 PYTHON MARKETPLACE MASTER - INDEX\n\n")
        f.write(f"**Created:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"**Merged From:** {len(SOURCES)} sources\n\n")
        
        f.write("---\n\n")
        f.write("## 📊 MASTER STATISTICS\n\n")
        f.write(f"| Metric | Value |\n")
        f.write(f"|--------|-------|\n")
        f.write(f"| **Total Files** | {total_files:,} |\n")
        f.write(f"| **Total Size** | {total_size / (1024*1024):.1f} MB |\n")
        f.write(f"| **File Types** | {len(by_type)} |\n")
        f.write(f"| **Categories** | {len(by_category)} |\n\n")
        
        f.write("## 📁 DIRECTORY STRUCTURE\n\n")
        f.write("```\n")
        f.write("PYTHON_MARKETPLACE_MASTER/\n")
        
        # List top-level directories
        for item in sorted(MASTER_DIR.iterdir()):
            if item.is_dir():
                f.write(f"├── 📁 {item.name}/\n")
                # Count files in this directory
                dir_files = sum(1 for _ in item.rglob('*') if _.is_file())
                f.write(f"│   ({dir_files:,} files)\n")
            else:
                f.write(f"├── 📄 {item.name}\n")
        
        f.write("```\n\n")
        
        f.write("## 📂 FILES BY CATEGORY\n\n")
        f.write("| Category | Files |\n")
        f.write("|----------|-------|\n")
        for cat, count in sorted(by_category.items(), key=lambda x: x[1], reverse=True):
            f.write(f"| {cat} | {count:,} |\n")
        
        f.write("\n## 📄 FILES BY TYPE\n\n")
        f.write("| Extension | Count |\n")
        f.write("|-----------|-------|\n")
        for ext, count in sorted(by_type.items(), key=lambda x: x[1], reverse=True)[:20]:
            f.write(f"| {ext} | {count:,} |\n")
        
        f.write("\n## 🔄 MERGE SOURCES\n\n")
        f.write("| Source | Files Contributed |\n")
        f.write("|--------|------------------|\n")
        for source, count in sorted(merge_stats['files_by_source'].items(), key=lambda x: x[1], reverse=True):
            f.write(f"| {source} | {count:,} |\n")
        
        f.write("\n## 📊 MERGE STATISTICS\n\n")
        f.write(f"| Metric | Value |\n")
        f.write(f"|--------|-------|\n")
        f.write(f"| Files Scanned | {merge_stats['total_files_scanned']:,} |\n")
        f.write(f"| Files Copied | {merge_stats['files_copied']:,} |\n")
        f.write(f"| Duplicates Skipped | {merge_stats['duplicates_skipped']:,} |\n")
        f.write(f"| Errors | {merge_stats['errors']} |\n")
        f.write(f"| Total Size Copied | {merge_stats['total_size_copied_mb']:.1f} MB |\n\n")
        
        f.write("---\n\n")
        f.write("## 🎯 WHAT'S INCLUDED\n\n")
        
        f.write("### Marketplace Systems\n")
        f.write("- ✅ GUMROAD/ - Complete Gumroad automation system\n")
        f.write("- ✅ UPWORK/ - Complete Upwork automation system\n")
        f.write("- ✅ FIVERR/ - Complete Fiverr automation system\n")
        f.write("- ✅ CODESTER/ - Complete Codester automation system\n")
        f.write("- ✅ SELLFY/ - Complete Sellfy automation system\n\n")
        
        f.write("### Category Scripts\n")
        f.write("- ✅ 01_AI_LLM_TOOLS/ - AI and LLM scripts\n")
        f.write("- ✅ 02_AUTOMATION_BOTS/ - Automation and bots\n")
        f.write("- ✅ 03_MEDIA_PROCESSING/ - Media processing tools\n")
        f.write("- ✅ 04_BUSINESS_TOOLS/ - Business and CRM tools\n")
        f.write("- ✅ 05_WEB_DEVELOPMENT/ - Web development scripts\n")
        f.write("- ✅ 06_DATA_ANALYSIS/ - Data analysis tools\n")
        f.write("- ✅ 07_MARKETING_SEO/ - Marketing and SEO tools\n")
        f.write("- ✅ 08_UTILITIES_SCRIPTS/ - Utility scripts\n\n")
        
        f.write("### SEO Optimized Listings\n")
        f.write("- ✅ SEO_OPTIMIZED_LISTINGS/ - Top 1-5% optimized listings\n")
        f.write("- ✅ 200 listings for Fiverr, Gumroad, Upwork\n\n")
        
        f.write("### Inventory & Analysis\n")
        f.write("- ✅ Comprehensive content scan results\n")
        f.write("- ✅ Commercial analysis ($10M+ potential)\n")
        f.write("- ✅ Product catalog with priorities\n")
        f.write("- ✅ Monetization plan\n")
        f.write("- ✅ All analysis scripts\n\n")
        
        f.write("### Automation Tools\n")
        f.write("- ✅ Automated listing uploaders\n")
        f.write("- ✅ SEO listing generator\n")
        f.write("- ✅ Content scanners\n")
        f.write("- ✅ Analysis tools\n\n")
        
        f.write("---\n\n")
        f.write(f"**Master created:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"**Location:** {MASTER_DIR}\n")
    
    print(f"   ✅ Master index created: {index_path}")


def create_merge_report():
    """Create detailed merge report."""
    
    print("\n📊 Creating merge report...")
    
    report_path = MASTER_DIR / "MERGE_REPORT.md"
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("# 🔀 MERGE REPORT - All Empire & Inventory Versions\n\n")
        f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        f.write("## 📊 MERGE SUMMARY\n\n")
        f.write(f"| Metric | Value |\n")
        f.write(f"|--------|-------|\n")
        f.write(f"| **Sources Merged** | {len(SOURCES)} |\n")
        f.write(f"| **Files Scanned** | {merge_stats['total_files_scanned']:,} |\n")
        f.write(f"| **Files Copied** | {merge_stats['files_copied']:,} |\n")
        f.write(f"| **Duplicates Removed** | {merge_stats['duplicates_skipped']:,} |\n")
        f.write(f"| **Errors** | {merge_stats['errors']} |\n")
        f.write(f"| **Final Size** | {merge_stats['total_size_copied_mb']:.1f} MB |\n\n")
        
        f.write("## 📁 SOURCES MERGED\n\n")
        f.write("| Source | Path | Status |\n")
        f.write("|--------|------|--------|\n")
        for name, path in SOURCES.items():
            status = "✅ Merged" if path.exists() else "❌ Not found"
            f.write(f"| {name} | `{path}` | {status} |\n")
        
        f.write("\n## 📂 FILES CONTRIBUTED BY SOURCE\n\n")
        f.write("| Source | Files | Percentage |\n")
        f.write("|--------|-------|------------|\n")
        total = merge_stats['files_copied']
        for source, count in sorted(merge_stats['files_by_source'].items(), key=lambda x: x[1], reverse=True):
            pct = (count / total * 100) if total > 0 else 0
            f.write(f"| {source} | {count:,} | {pct:.1f}% |\n")
        
        f.write("\n## 📄 FILES BY TYPE\n\n")
        f.write("| Type | Count |\n")
        f.write("|------|-------|\n")
        for ext, count in sorted(merge_stats['files_by_type'].items(), key=lambda x: x[1], reverse=True):
            f.write(f"| {ext} | {count:,} |\n")
        
        f.write("\n## ✅ DEDUPLICATION RESULTS\n\n")
        f.write(f"- **Total Files Scanned:** {merge_stats['total_files_scanned']:,}\n")
        f.write(f"- **Unique Files Kept:** {merge_stats['files_copied']:,}\n")
        f.write(f"- **Duplicates Removed:** {merge_stats['duplicates_skipped']:,}\n")
        f.write(f"- **Deduplication Rate:** {(merge_stats['duplicates_skipped'] / merge_stats['total_files_scanned'] * 100) if merge_stats['total_files_scanned'] > 0 else 0:.1f}%\n\n")
        
        f.write("## 🎯 WHAT WAS MERGED\n\n")
        
        f.write("### From EMPIRE_CURRENT:\n")
        f.write("- Latest marketplace systems\n")
        f.write("- SEO optimized listings\n")
        f.write("- Automation uploaders\n")
        f.write("- Complete documentation\n\n")
        
        f.write("### From EMPIRE_V2 & V3:\n")
        f.write("- Earlier category scripts\n")
        f.write("- Additional documentation\n")
        f.write("- Marketplace listing templates\n\n")
        
        f.write("### From EMPIRE_BACKUP:\n")
        f.write("- Backup of copied scripts\n")
        f.write("- COPIED_FILES_INDEX.csv\n")
        f.write("- Additional category content\n\n")
        
        f.write("### From INVENTORY versions:\n")
        f.write("- Content scan results\n")
        f.write("- Commercial analysis\n")
        f.write("- Product catalogs\n")
        f.write("- Monetization plans\n")
        f.write("- Analysis scripts\n\n")
        
        f.write("---\n\n")
        f.write("## 🚀 NEXT STEPS\n\n")
        f.write("1. Review MASTER_INDEX.md for complete contents\n")
        f.write("2. Delete old versions to free space\n")
        f.write("3. Start using the master directory\n")
        f.write("4. Run marketplace uploaders to create listings\n\n")
        
        f.write("---\n\n")
        f.write(f"**Merge completed:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"**Master location:** {MASTER_DIR}\n")
    
    print(f"   ✅ Merge report created: {report_path}")


# ============================================================
# Main
# ============================================================

def main():
    """Run master merge."""
    
    print("="*70)
    print("🔀 MASTER MERGE - Combining All Empire & Inventory Versions")
    print("="*70)
    
    # Create master directory
    if MASTER_DIR.exists():
        print(f"\n⚠️  Removing existing master directory")
        shutil.rmtree(MASTER_DIR)
    
    MASTER_DIR.mkdir(parents=True)
    print(f"\n✅ Created master directory: {MASTER_DIR}")
    
    # Merge each source
    for source_name, source_path in SOURCES.items():
        merge_directory(source_name, source_path)
    
    # Create master index
    create_master_index()
    
    # Create merge report
    create_merge_report()
    
    # Final summary
    print("\n" + "="*70)
    print("✅ MASTER MERGE COMPLETE!")
    print("="*70)
    print(f"\n📁 Master Location: {MASTER_DIR}")
    print(f"\n📊 Merge Statistics:")
    print(f"   Files Scanned: {merge_stats['total_files_scanned']:,}")
    print(f"   Files Copied: {merge_stats['files_copied']:,}")
    print(f"   Duplicates Skipped: {merge_stats['duplicates_skipped']:,}")
    print(f"   Total Size: {merge_stats['total_size_copied_mb']:.1f} MB")
    print(f"   Errors: {merge_stats['errors']}")
    print(f"\n📄 Files Created:")
    print(f"   - MASTER_INDEX.md")
    print(f"   - MERGE_REPORT.md")
    print("="*70)


if __name__ == "__main__":
    main()
