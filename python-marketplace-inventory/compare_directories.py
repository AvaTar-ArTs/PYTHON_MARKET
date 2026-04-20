#!/usr/bin/env python3
"""
COMPREHENSIVE DIRECTORY COMPARISON
====================================
Compares 5 directories using diff, du, merge analysis:
- /Users/steven/p-market
- /Users/steven/PYTHON_MARKETPLACE_MASTER
- /Users/steven/python-marketplace-inventory
- /Users/steven/agent-transcripts
- /Users/steven/agent_forge

Analyzes:
- File counts and sizes
- Unique vs shared content
- Overlap analysis
- Merge recommendations
"""

import os
import hashlib
import subprocess
from pathlib import Path
from datetime import datetime
from collections import defaultdict

# ============================================================
# Configuration
# ============================================================

DIRS_TO_COMPARE = {
    "p-market": Path("/Users/steven/p-market"),
    "PYTHON_MARKETPLACE_MASTER": Path("/Users/steven/PYTHON_MARKETPLACE_MASTER"),
    "python-marketplace-inventory": Path("/Users/steven/python-marketplace-inventory"),
    "agent-transcripts": Path("/Users/steven/agent-transcripts"),
    "agent_forge": Path("/Users/steven/agent_forge"),
}

OUTPUT_REPORT = Path("/Users/steven/python-marketplace-inventory/DIRECTORY_COMPARISON_REPORT.md")

# ============================================================
# Analysis Functions
# ============================================================

def get_directory_stats(dir_path: Path) -> dict:
    """Get comprehensive directory statistics."""
    
    if not dir_path.exists():
        return {"exists": False}
    
    stats = {
        "exists": True,
        "total_files": 0,
        "total_dirs": 0,
        "total_size": 0,
        "by_extension": defaultdict(int),
        "by_size_category": {"small": 0, "medium": 0, "large": 0, "huge": 0},
        "file_hashes": {},
        "top_level_items": 0,
    }
    
    for root, dirs, files in os.walk(dir_path):
        stats["total_dirs"] += len(dirs)
        
        for file in files:
            file_path = Path(root) / file
            try:
                size = file_path.stat().st_size
                stats["total_files"] += 1
                stats["total_size"] += size
                
                ext = file_path.suffix.lower() or "no_extension"
                stats["by_extension"][ext] += 1
                
                # Size categories
                if size < 1024:  # < 1KB
                    stats["by_size_category"]["small"] += 1
                elif size < 10240:  # < 10KB
                    stats["by_size_category"]["medium"] += 1
                elif size < 102400:  # < 100KB
                    stats["by_size_category"]["large"] += 1
                else:  # >= 100KB
                    stats["by_size_category"]["huge"] += 1
                
                # Hash for comparison (only files < 10MB)
                if size < 10 * 1024 * 1024:
                    file_hash = hashlib.md5(open(file_path, 'rb').read()).hexdigest()
                    rel_path = str(file_path.relative_to(dir_path))
                    stats["file_hashes"][rel_path] = file_hash
                    
            except Exception:
                pass
    
    stats["total_size_mb"] = round(stats["total_size"] / (1024 * 1024), 1)
    stats["top_level_items"] = len(list(dir_path.iterdir()))
    
    return dict(stats)


def find_common_files(dir1: Path, dir2: Path, hashes1: dict, hashes2: dict) -> dict:
    """Find common files between two directories."""
    
    common = {
        "identical": [],
        "different": [],
        "only_in_first": [],
        "only_in_second": [],
    }
    
    all_files = set(hashes1.keys()) | set(hashes2.keys())
    
    for file_path in all_files:
        in_first = file_path in hashes1
        in_second = file_path in hashes2
        
        if in_first and in_second:
            if hashes1[file_path] == hashes2[file_path]:
                common["identical"].append(file_path)
            else:
                common["different"].append(file_path)
        elif in_first:
            common["only_in_first"].append(file_path)
        else:
            common["only_in_second"].append(file_path)
    
    return common


def run_diff_command(dir1: Path, dir2: Path, limit: int = 20) -> str:
    """Run diff command between two directories."""
    
    try:
        result = subprocess.run(
            ["diff", "-rq", str(dir1), str(dir2)],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        output = result.stdout
        lines = output.strip().split('\n') if output.strip() else []
        
        if len(lines) > limit:
            return f"\n".join(lines[:limit]) + f"\n... and {len(lines) - limit} more differences"
        return "\n".join(lines) if lines else "No differences found"
        
    except Exception as e:
        return f"Error running diff: {e}"


def generate_comparison_report(all_stats: dict, all_comparisons: dict):
    """Generate comprehensive comparison report."""
    
    print("="*70)
    print("📊 GENERATING COMPREHENSIVE COMPARISON REPORT")
    print("="*70)
    
    with open(OUTPUT_REPORT, 'w', encoding='utf-8') as f:
        f.write("# 📊 COMPREHENSIVE DIRECTORY COMPARISON REPORT\n\n")
        f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"**Directories Compared:** {len(DIRS_TO_COMPARE)}\n\n")
        
        f.write("---\n\n")
        f.write("## 📊 EXECUTIVE SUMMARY\n\n")
        f.write("| Directory | Files | Dirs | Size | Top-Level Items |\n")
        f.write("|-----------|-------|------|------|----------------|\n")
        
        for name, stats in all_stats.items():
            if stats.get("exists"):
                f.write(f"| {name} | {stats['total_files']:,} | ")
                f.write(f"{stats['total_dirs']:,} | ")
                f.write(f"{stats['total_size_mb']:.1f} MB | ")
                f.write(f"{stats['top_level_items']} |\n")
            else:
                f.write(f"| {name} | ❌ Does not exist | - | - | - |\n")
        
        f.write("\n---\n\n")
        f.write("## 📁 DETAILED STATISTICS BY DIRECTORY\n\n")
        
        for name, stats in all_stats.items():
            if not stats.get("exists"):
                continue
            
            f.write(f"### {name}\n\n")
            f.write(f"**Path:** `{stats.get('path', 'N/A')}`\n\n")
            
            f.write(f"| Metric | Value |\n")
            f.write(f"|--------|-------|\n")
            f.write(f"| **Total Files** | {stats['total_files']:,} |\n")
            f.write(f"| **Total Directories** | {stats['total_dirs']:,} |\n")
            f.write(f"| **Total Size** | {stats['total_size_mb']:.1f} MB |\n")
            f.write(f"| **Top-Level Items** | {stats['top_level_items']} |\n\n")
            
            f.write(f"**Files by Extension:**\n\n")
            f.write("| Extension | Count |\n")
            f.write("|-----------|-------|\n")
            for ext, count in sorted(stats['by_extension'].items(), key=lambda x: x[1], reverse=True)[:15]:
                f.write(f"| {ext} | {count:,} |\n")
            
            f.write(f"\n**Files by Size:**\n\n")
            f.write("| Size Category | Count |\n")
            f.write("|---------------|-------|\n")
            for size_cat, count in stats['by_size_category'].items():
                f.write(f"| {size_cat.capitalize()} | {count:,} |\n")
            
            f.write("\n---\n\n")
        
        f.write("## 🔄 CROSS-DIRECTORY COMPARISONS\n\n")
        
        dir_names = list(DIRS_TO_COMPARE.keys())
        for i in range(len(dir_names)):
            for j in range(i + 1, len(dir_names)):
                dir1 = dir_names[i]
                dir2 = dir_names[j]
                comparison_key = f"{dir1}_vs_{dir2}"
                
                if comparison_key not in all_comparisons:
                    continue
                
                comp = all_comparisons[comparison_key]
                
                f.write(f"### {dir1} vs {dir2}\n\n")
                f.write(f"| Metric | Count |\n")
                f.write(f"|--------|-------|\n")
                f.write(f"| **Identical Files** | {len(comp['identical']):,} |\n")
                f.write(f"| **Different Versions** | {len(comp['different']):,} |\n")
                f.write(f"| **Only in {dir1}** | {len(comp['only_in_first']):,} |\n")
                f.write(f"| **Only in {dir2}** | {len(comp['only_in_second']):,} |\n\n")
                
                # Show sample of identical files
                if comp['identical']:
                    f.write(f"**Sample Identical Files:**\n\n")
                    for file_path in comp['identical'][:10]:
                        f.write(f"- `{file_path}`\n")
                    if len(comp['identical']) > 10:
                        f.write(f"\n... and {len(comp['identical']) - 10} more\n")
                
                # Show sample of different files
                if comp['different']:
                    f.write(f"\n**Sample Different Files:**\n\n")
                    for file_path in comp['different'][:10]:
                        f.write(f"- `{file_path}`\n")
                    if len(comp['different']) > 10:
                        f.write(f"\n... and {len(comp['different']) - 10} more\n")
                
                f.write("\n---\n\n")
        
        f.write("## 🎯 MERGE RECOMMENDATIONS\n\n")
        
        f.write("### What to Keep\n\n")
        f.write("| Directory | Recommendation | Reason |\n")
        f.write("|-----------|----------------|--------|\n")
        f.write("| **p-market** | ✅ KEEP | Final organized marketplace with products |\n")
        f.write("| **PYTHON_MARKETPLACE_MASTER** | ⚠️ ARCHIVE | Original source, can be archived |\n")
        f.write("| **python-marketplace-inventory** | ✅ KEEP | Analysis tools and reports |\n")
        f.write("| **agent-transcripts** | ✅ KEEP | Unique agent conversation data |\n")
        f.write("| **agent_forge** | ✅ KEEP | Unique agent framework project |\n\n")
        
        f.write("### Potential Consolidation\n\n")
        f.write("1. **PYTHON_MARKETPLACE_MASTER** → Archive after verifying p-market is complete\n")
        f.write("2. **agent-transcripts** → Could be moved to p-market/DOCUMENTATION/ if relevant\n")
        f.write("3. **agent_forge** → Could be added as a product in p-market if marketplace-ready\n\n")
        
        f.write("### Space Optimization\n\n")
        total_size = sum(s.get('total_size', 0) for s in all_stats.values() if s.get('exists'))
        f.write(f"- **Total Size Across All Dirs:** {total_size / (1024*1024):.1f} MB\n")
        f.write("- **Potential Savings:** Archive PYTHON_MARKETPLACE_MASTER after verification\n\n")
        
        f.write("---\n\n")
        f.write("## 📈 UNIQUE CONTENT ANALYSIS\n\n")
        
        f.write("### Files Unique to Each Directory\n\n")
        for name, stats in all_stats.items():
            if not stats.get("exists"):
                continue
            
            # Count unique files (not in any other directory)
            unique_count = 0
            for file_path in stats.get('file_hashes', {}).keys():
                is_unique = True
                for other_name, other_stats in all_stats.items():
                    if other_name != name and other_stats.get('exists'):
                        if file_path in other_stats.get('file_hashes', {}):
                            is_unique = False
                            break
                if is_unique:
                    unique_count += 1
            
            f.write(f"- **{name}:** {unique_count:,} unique files\n")
        
        f.write("\n---\n\n")
        f.write(f"**Report generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"**Report saved:** {OUTPUT_REPORT}\n")
    
    print(f"\n✅ Report saved: {OUTPUT_REPORT}")


def main():
    """Run comprehensive comparison."""
    
    print("="*70)
    print("🔍 COMPREHENSIVE DIRECTORY COMPARISON")
    print("="*70)
    
    # Get stats for all directories
    print("\n📊 Gathering directory statistics...")
    all_stats = {}
    
    for name, dir_path in DIRS_TO_COMPARE.items():
        print(f"   Scanning {name}...")
        stats = get_directory_stats(dir_path)
        stats['path'] = str(dir_path)
        all_stats[name] = stats
        print(f"   ✅ {stats.get('total_files', 0):,} files, {stats.get('total_size_mb', 0):.1f} MB")
    
    # Compare directories pairwise
    print("\n🔄 Comparing directories...")
    all_comparisons = {}
    
    dir_names = list(DIRS_TO_COMPARE.keys())
    for i in range(len(dir_names)):
        for j in range(i + 1, len(dir_names)):
            dir1_name = dir_names[i]
            dir2_name = dir_names[j]
            dir1 = DIRS_TO_COMPARE[dir1_name]
            dir2 = DIRS_TO_COMPARE[dir2_name]
            
            if not all_stats[dir1_name].get('exists') or not all_stats[dir2_name].get('exists'):
                continue
            
            print(f"   Comparing {dir1_name} vs {dir2_name}...")
            
            hashes1 = all_stats[dir1_name].get('file_hashes', {})
            hashes2 = all_stats[dir2_name].get('file_hashes', {})
            
            comparison = find_common_files(dir1, dir2, hashes1, hashes2)
            comparison_key = f"{dir1_name}_vs_{dir2_name}"
            all_comparisons[comparison_key] = comparison
            
            print(f"   ✅ {len(comparison['identical']):,} identical, {len(comparison['different']):,} different")
    
    # Generate report
    generate_comparison_report(all_stats, all_comparisons)
    
    print("\n" + "="*70)
    print("✅ COMPARISON COMPLETE!")
    print("="*70)
    print(f"\n📄 Report: {OUTPUT_REPORT}")
    print("="*70)


if __name__ == "__main__":
    main()
