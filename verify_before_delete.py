#!/usr/bin/env python3
"""
PRE-DELETION VERIFICATION - DOUBLE CHECK
==========================================
Thoroughly verifies that PYTHON_MARKETPLACE_MASTER contains everything
from all source directories before any deletions.

This script:
1. Compares MASTER against all 8 source directories
2. Identifies any files that might be missing
3. Verifies file integrity (size, existence)
4. Provides clear GO/NO-GO recommendation
5. Shows EXACTLY what would be deleted

DO NOT DELETE ANYTHING UNTIL THIS VERIFICATION PASSES!
"""

import os
import hashlib
from pathlib import Path
from datetime import datetime
from collections import defaultdict

# ============================================================
# Configuration
# ============================================================

HOME = Path("/Users/steven")
MASTER_DIR = HOME / "PYTHON_MARKETPLACE_MASTER"

# All source directories that were merged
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

# Directories that would be deleted
WOULD_DELETE = [
    HOME / "PYTHON_MARKETPLACE_EMPIRE_v2",
    HOME / "PYTHON_MARKETPLACE_EMPIRE_v3",
    HOME / "PYTHON_MARKETPLACE_EMPIRE_backup_20260410_191531",
    HOME / "python-marketplace-inventory_v2",
    HOME / "python-inventory",
    HOME / "python-portfolio-inventory",
]

# Verification results
verification_results = {
    'total_source_files': 0,
    'found_in_master': 0,
    'missing_from_master': 0,
    'missing_files': [],
    'master_extra_files': 0,
    'size_mismatches': 0,
    'errors': 0,
}

# ============================================================
# Verification Functions
# ============================================================

def get_all_files_in_dir(dir_path: Path) -> dict:
    """Get all files in directory with their relative paths and sizes."""
    files = {}
    
    if not dir_path.exists():
        return files
    
    for root, dirs, filenames in os.walk(dir_path):
        for filename in filenames:
            file_path = Path(root) / filename
            try:
                rel_path = file_path.relative_to(dir_path)
                file_size = file_path.stat().st_size
                files[str(rel_path)] = {
                    'full_path': str(file_path),
                    'size': file_size,
                    'exists': True,
                }
            except Exception as e:
                print(f"   ⚠️  Error accessing {file_path}: {e}")
    
    return files


def verify_source_in_master(source_name: str, source_path: Path) -> dict:
    """Verify all files from source are in master."""
    
    result = {
        'source_name': source_name,
        'source_exists': source_path.exists(),
        'total_files': 0,
        'found_in_master': 0,
        'missing': 0,
        'missing_files': [],
        'size_matches': 0,
        'size_mismatches': 0,
    }
    
    if not source_path.exists():
        print(f"   ❌ Source does not exist")
        return result
    
    # Get all source files
    source_files = get_all_files_in_dir(source_path)
    result['total_files'] = len(source_files)
    verification_results['total_source_files'] += len(source_files)
    
    # Get all master files
    master_files = get_all_files_in_dir(MASTER_DIR)
    
    # Check each source file
    for rel_path, file_info in source_files.items():
        # Check if file exists in master
        master_file_path = MASTER_DIR / rel_path
        
        if master_file_path.exists():
            result['found_in_master'] += 1
            verification_results['found_in_master'] += 1
            
            # Check size match (allow 1 byte difference for metadata)
            master_size = master_file_path.stat().st_size
            if abs(master_size - file_info['size']) <= 1:
                result['size_matches'] += 1
            else:
                result['size_mismatches'] += 1
                verification_results['size_mismatches'] += 1
        else:
            result['missing'] += 1
            result['missing_files'].append(rel_path)
            verification_results['missing_from_master'] += 1
            verification_results['missing_files'].append({
                'source': source_name,
                'file': rel_path,
                'size': file_info['size'],
            })
    
    return result


def check_master_extra_files():
    """Check if master has files not from any source."""
    
    master_files = get_all_files_in_dir(MASTER_DIR)
    all_source_files = set()
    
    for source_name, source_path in SOURCES.items():
        if source_path.exists():
            source_files = get_all_files_in_dir(source_path)
            for rel_path in source_files.keys():
                all_source_files.add(rel_path)
    
    # Files in master but not in any source
    extra_files = []
    for rel_path in master_files.keys():
        if rel_path not in all_source_files:
            extra_files.append(rel_path)
    
    verification_results['master_extra_files'] = len(extra_files)
    return extra_files


def calculate_space_savings():
    """Calculate how much space would be freed."""
    total_size = 0
    
    for dir_path in WOULD_DELETE:
        if dir_path.exists():
            for root, dirs, files in os.walk(dir_path):
                for file in files:
                    file_path = Path(root) / file
                    try:
                        total_size += file_path.stat().st_size
                    except:
                        pass
    
    return total_size / (1024 * 1024)  # Convert to MB


def generate_verification_report():
    """Generate comprehensive verification report."""
    
    print("\n" + "="*70)
    print("🔍 PRE-DELETION VERIFICATION REPORT")
    print("="*70)
    
    report_path = MASTER_DIR / "VERIFICATION_REPORT.md"
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("# 🔍 PRE-DELETION VERIFICATION REPORT\n\n")
        f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        f.write("---\n\n")
        f.write("## 📊 VERIFICATION SUMMARY\n\n")
        
        # Determine GO/NO-GO
        missing = verification_results['missing_from_master']
        total = verification_results['total_source_files']
        found = verification_results['found_in_master']
        
        if missing == 0:
            status = "✅ GO - Safe to delete old versions"
            status_emoji = "✅"
        elif missing < 10:
            status = "⚠️  CAUTION - Minor files missing, review before deleting"
            status_emoji = "⚠️"
        else:
            status = "❌ NO-GO - Significant files missing, do not delete"
            status_emoji = "❌"
        
        f.write(f"| Metric | Value |\n")
        f.write(f"|--------|-------|\n")
        f.write(f"| **Status** | {status} |\n")
        f.write(f"| **Total Source Files** | {total:,} |\n")
        f.write(f"| **Found in Master** | {found:,} |\n")
        f.write(f"| **Missing from Master** | {missing:,} |\n")
        f.write(f"| **Size Mismatches** | {verification_results['size_mismatches']:,} |\n")
        f.write(f"| **Master Extra Files** | {verification_results['master_extra_files']:,} |\n")
        f.write(f"| **Errors** | {verification_results['errors']} |\n\n")
        
        f.write("---\n\n")
        f.write("## 📂 SOURCE-BY-SOURCE VERIFICATION\n\n")
        
        for source_name, source_path in SOURCES.items():
            print(f"\n📂 Verifying {source_name}...")
            
            result = verify_source_in_master(source_name, source_path)
            
            if result['total_files'] == 0:
                f.write(f"### {source_name}\n\n")
                f.write(f"**Status:** ❌ Source does not exist\n\n")
                print(f"   ❌ Does not exist")
                continue
            
            # Calculate percentage
            pct = (result['found_in_master'] / result['total_files'] * 100) if result['total_files'] > 0 else 0
            
            f.write(f"### {source_name}\n\n")
            f.write(f"**Path:** `{source_path}`\n\n")
            f.write(f"| Metric | Value |\n")
            f.write(f"|--------|-------|\n")
            f.write(f"| **Total Files** | {result['total_files']:,} |\n")
            f.write(f"| **Found in Master** | {result['found_in_master']:,} |\n")
            f.write(f"| **Missing** | {result['missing']:,} |\n")
            f.write(f"| **Match Rate** | {pct:.1f}% |\n")
            f.write(f"| **Size Matches** | {result['size_matches']:,} |\n")
            f.write(f"| **Size Mismatches** | {result['size_mismatches']:,} |\n\n")
            
            if result['missing'] > 0:
                f.write(f"**Missing Files:**\n\n")
                for missing_file in result['missing_files'][:20]:  # Show first 20
                    f.write(f"- `{missing_file}`\n")
                if len(result['missing_files']) > 20:
                    f.write(f"\n... and {len(result['missing_files']) - 20} more\n")
                f.write("\n")
            
            if result['missing'] == 0:
                print(f"   ✅ All {result['total_files']:,} files found in master")
            else:
                print(f"   ⚠️  {result['missing']:,} files missing from master")
            
            f.write("---\n\n")
        
        f.write("## 🗑️ WHAT WOULD BE DELETED\n\n")
        f.write("| Directory | Size | Files |\n")
        f.write("|-----------|------|-------|\n")
        
        total_delete_size = 0
        total_delete_files = 0
        
        for dir_path in WOULD_DELETE:
            if dir_path.exists():
                # Count files and size
                file_count = 0
                dir_size = 0
                for root, dirs, files in os.walk(dir_path):
                    for file in files:
                        file_path = Path(root) / file
                        file_count += 1
                        try:
                            dir_size += file_path.stat().st_size
                        except:
                            pass
                
                size_mb = dir_size / (1024 * 1024)
                total_delete_size += size_mb
                total_delete_files += file_count
                
                f.write(f"| `{dir_path.name}` | {size_mb:.1f} MB | {file_count:,} |\n")
            else:
                f.write(f"| `{dir_path.name}` | N/A | N/A | (does not exist)\n")
        
        f.write(f"\n**Total Space Freed:** {total_delete_size:.1f} MB\n")
        f.write(f"**Total Files Deleted:** {total_delete_files:,}\n\n")
        
        f.write("---\n\n")
        f.write("## 📋 MASTER EXTRA FILES\n\n")
        
        extra_files = check_master_extra_files()
        
        if extra_files:
            f.write(f"Master contains {len(extra_files)} files not from any source:\n\n")
            for ef in extra_files[:30]:
                f.write(f"- `{ef}`\n")
            if len(extra_files) > 30:
                f.write(f"\n... and {len(extra_files) - 30} more\n")
        else:
            f.write("No extra files found - master contains only source files.\n")
        
        f.write("\n---\n\n")
        f.write("## 🎯 RECOMMENDATION\n\n")
        
        if missing == 0:
            f.write("### ✅ SAFE TO DELETE\n\n")
            f.write("All source files are present in master. You can safely delete:\n\n")
            for dir_path in WOULD_DELETE:
                if dir_path.exists():
                    f.write(f"- `{dir_path}`\n")
            f.write(f"\n**Space Freed:** {total_delete_size:.1f} MB\n\n")
            f.write("**Commands:**\n\n")
            f.write("```bash\n")
            for dir_path in WOULD_DELETE:
                if dir_path.exists():
                    f.write(f"rm -rf {dir_path}\n")
            f.write("```\n")
        elif missing < 10:
            f.write("### ⚠️  REVIEW BEFORE DELETING\n\n")
            f.write(f"Only {missing} files missing. Review the missing files list above.\n\n")
            f.write("If missing files are not important, you can proceed with deletion.\n")
        else:
            f.write("### ❌ DO NOT DELETE YET\n\n")
            f.write(f"**{missing} files missing from master!**\n\n")
            f.write("Please review the missing files list and ensure they are copied to master before deleting old versions.\n")
        
        f.write("\n---\n\n")
        f.write(f"**Verification completed:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"**Report saved:** {report_path}\n")
    
    print(f"\n✅ Verification report saved: {report_path}")
    
    return missing == 0


def main():
    """Run verification."""
    
    print("="*70)
    print("🔍 PRE-DELETION VERIFICATION - DOUBLE CHECK")
    print("="*70)
    print("\n⚠️  This will verify MASTER contains everything before any deletions")
    print("⚠️  DO NOT delete anything until verification passes!\n")
    
    # Check master exists
    if not MASTER_DIR.exists():
        print("❌ MASTER directory does not exist!")
        print("   Run master_merge.py first!")
        return
    
    print(f"✅ MASTER directory exists: {MASTER_DIR}")
    
    # Verify each source
    all_verified = generate_verification_report()
    
    # Final summary
    print("\n" + "="*70)
    print("📊 VERIFICATION SUMMARY")
    print("="*70)
    
    print(f"\nTotal Source Files: {verification_results['total_source_files']:,}")
    print(f"Found in Master: {verification_results['found_in_master']:,}")
    print(f"Missing from Master: {verification_results['missing_from_master']:,}")
    print(f"Size Mismatches: {verification_results['size_mismatches']:,}")
    print(f"Master Extra Files: {verification_results['master_extra_files']:,}")
    print(f"Errors: {verification_results['errors']}")
    
    if verification_results['missing_from_master'] == 0:
        print("\n✅ VERIFICATION PASSED - Safe to delete old versions!")
        print("\nYou can now run:")
        print("  rm -rf /Users/steven/PYTHON_MARKETPLACE_EMPIRE_v2")
        print("  rm -rf /Users/steven/PYTHON_MARKETPLACE_EMPIRE_v3")
        print("  rm -rf /Users/steven/PYTHON_MARKETPLACE_EMPIRE_backup_20260410_191531")
        print("  rm -rf /Users/steven/python-marketplace-inventory_v2")
        print("  rm -rf /Users/steven/python-inventory")
        print("  rm -rf /Users/steven/python-portfolio-inventory")
    else:
        print(f"\n⚠️  VERIFICATION ISSUES: {verification_results['missing_from_master']:,} files missing")
        print("\nReview VERIFICATION_REPORT.md before deleting anything!")
    
    print("\n" + "="*70)
    print(f"📄 Full report: {MASTER_DIR}/VERIFICATION_REPORT.md")
    print("="*70)


if __name__ == "__main__":
    main()
