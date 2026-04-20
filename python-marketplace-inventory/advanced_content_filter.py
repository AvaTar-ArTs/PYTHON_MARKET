#!/usr/bin/env python3
"""
Advanced content and context analysis to identify TRUE user-created Python scripts.
Removes: system files, cloned repos, test files, examples, documentation generators.
"""

import csv
import os
import re
from pathlib import Path
from datetime import datetime
from collections import defaultdict

INPUT_CSV = "/Users/steven/python-marketplace-inventory/marketplace_inventory_CLEANED.csv"
OUTPUT_CSV = "/Users/steven/python-marketplace-inventory/YOUR_PYTHON_SCRIPTS.csv"
ANALYSIS_CSV = "/Users/steven/python-marketplace-inventory/SCRIPT_ANALYSIS_REPORT.csv"

# ============================================================
# ADVANCED FILTERING: What constitutes YOUR original work?
# ============================================================

# These patterns indicate YOUR original scripts (high confidence)
HIGH_CONFIDENCE_PATTERNS = [
    # Specific project names
    r'ice.?tracker',
    r'master.?xeo',
    r'market.?master',
    r'avatar.?arts',
    r'auto.?tagger',
    r'heavenly.?hands',
    r'quantum.*forge',
    r'nocturne',
    r'suno.*',
    r'xroad',
    r'pod.*empire',
    
    # Script-like names (indicates standalone tools)
    r'(analyze|analyzer|analysis)',
    r'(organize|organizer|organization)',
    r'(cleanup|cleaner|clean)',
    r'(convert|converter|conversion)',
    r'(upload|uploader|upload)',
    r'(download|downloader|download)',
    r'(scrape|scraper|scraping)',
    r'(bot|automation)',
    r'(generator|create|builder)',
    r'(dashboard|analytics|tracking)',
    r'(integration|connector|sync)',
    r'(pipeline|workflow|orchestrat)',
    r'(manager|management|system)',
    r'(engine|framework|platform)',
    r'(tool|toolkit|utility)',
    r'(service|server|api)',
    r'(web|website|site)',
    r'(gallery|portfolio|showcase)',
    r'(transcrib|speech|voice|audio)',
    r'(image|photo|picture|visual)',
    r'(video|movie|clip|stream)',
    r'(music|song|playlist|track)',
    r'(social|instagram|youtube|tiktok|twitter|reddit)',
    r'(seo|marketing|content|blog)',
    r'(crm|lead|sales|revenue)',
    r'(report|export|import)',
    r'(batch|bulk|mass)',
    r'(enhanced|advanced|improved|optimized)',
]

# These indicate NOT your original work (even if in your directories)
NOT_YOUR_WORK_PATTERNS = [
    # Test files
    r'/test[s]?/',
    r'/tests?/',
    r'test_.*\.py$',
    r'.*_test\.py$',
    r'.*_tests\.py$',
    
    # Examples and demos
    r'/example[s]?/',
    r'/demo[s]?/',
    r'/sample[s]?/',
    r'/fixture[s]?/',
    
    # Documentation generators
    r'mkdocs',
    r'sphinx',
    r'docs?',
    
    # CI/CD and build scripts
    r'/cicd/',
    r'/ci/',
    r'/build/',
    r'/scripts/install',
    r'/scripts/ci',
    
    # Framework internals (even in your projects)
    r'/src/axolotl/',  # Axolotl framework source
    r'/src/transformers/',  # HuggingFace transformers
    r'/src/datasets/',  # HuggingFace datasets
    
    # Migration files
    r'/migrations/',
    
    # Configuration and setup
    r'^setup\.py$',
    r'^conftest\.py$',
    r'^__init__\.py$',
    
    # Very generic names (likely copied or boilerplate)
    r'^utils?\.py$',
    r'^helpers?\.py$',
    r'^common\.py$',
    r'^constants\.py$',
    r'^exceptions?\.py$',
    r'^config\.py$',
    r'^settings?\.py$',
    r'^version\.py$',
    r'^_version\.py$',
]

# Directories that are DEFINITELY your work
YOUR_DIRECTORIES = [
    "/Users/steven/pythons/",
    "/Users/steven/MasterxEo/",
    "/Users/steven/MarketMaster/",
    "/Users/steven/ice-tracker/",
    "/Users/steven/scripts/",
    "/Users/steven/Development/active/eigent/",
    "/Users/steven/my_crew/",
    "/Users/steven/Epstein/",
    "/Users/steven/iterm2/",
    "/Users/steven/AutoTagger/",
    "/Users/steven/autotagger-lite/",
    "/Users/steven/file-tracker/",
    "/Users/steven/claudemarketplaces.com/",
    "/Users/steven/Downloads/icloud/",
    "/Users/steven/Sora/",
    "/Users/steven/sora-remover/",
    "/Users/steven/mcPHooker/",
    "/Users/steven/mcphooker-lite/",
    "/Users/steven/nocTurneMeLoDieS/",
    "/Users/steven/agent_forge/",
    "/Users/steven/ai_merge_auto/",
    "/Users/steven/Fixes/",
    "/Users/steven/fuzzy-finder/",
    "/Users/steven/git-ai/",
    "/Users/steven/grok/",
    "/Users/steven/kimi/",
    "/Users/steven/my-simple/",
    "/Users/steven/tester/",
    "/Users/steven/tools/",
    "/Users/steven/userscripts/",
    "/Users/steven/zombot-simple-gallery/",
    "/Users/steven/upWork/",
]

# Directories that are CLONED/DOWNLOADED (not your work)
NOT_YOUR_DIRECTORIES = [
    "/Users/steven/github/aider/",
    "/Users/steven/github/n8n/",
    "/Users/steven/github/supabase-py/",
    "/Users/steven/github/maigret/",
    "/Users/steven/github/deepgram-python-sdk/",
    "/Users/steven/github/gorilla/",
    "/Users/steven/github/Comicfy.ai/",
    "/Users/steven/github/self-hosted-ai-starter-kit/",
    "/Users/steven/github/telegram-bot-api/",
    "/Users/steven/github/gumroad-auto-post/",
    "/Users/steven/github/llm-course/",
    "/Users/steven/github/Dir2md-main/",
    "/Users/steven/github/mkdocs-material/",
    "/Users/steven/github/gdown/",
    "/Users/steven/github/img/",  # Might be yours, but likely cloned
]

# Your OWN GitHub repos (keep these)
YOUR_GITHUB_REPOS = [
    "/Users/steven/github/02_media_processing/",
    "/Users/steven/github/03_automation_platforms/",
]


def calculate_confidence(filepath: str, filename: str) -> tuple:
    """
    Calculate confidence score that this file is YOUR original work.
    Returns: (score 0-100, reason)
    """
    score = 0
    reasons = []
    
    filepath_normalized = filepath.replace("\\", "/")
    
    # Check if in your directories
    in_your_dir = any(d in filepath_normalized for d in YOUR_DIRECTORIES)
    in_not_your_dir = any(d in filepath_normalized for d in NOT_YOUR_DIRECTORIES)
    in_your_github = any(d in filepath_normalized for d in YOUR_GITHUB_REPOS)
    
    if in_not_your_dir:
        return (0, "cloned_repository")
    
    if in_your_dir or in_your_github:
        score += 30
        reasons.append("in_your_directory")
    
    # Check filename patterns
    filename_lower = filename.lower()
    
    # High confidence patterns
    for pattern in HIGH_CONFIDENCE_PATTERNS:
        if re.search(pattern, filename_lower, re.IGNORECASE):
            score += 40
            reasons.append(f"matches_pattern:{pattern}")
            break
    
    # Not your work patterns
    for pattern in NOT_YOUR_WORK_PATTERNS:
        if re.search(pattern, filepath_normalized, re.IGNORECASE) or \
           re.search(pattern, filename, re.IGNORECASE):
            score -= 50
            reasons.append(f"exclusion_pattern:{pattern}")
            break
    
    # File size bonus (larger files are more likely to be substantial work)
    # This will be added later when we have the size
    
    # Standalone script indicator (not in deep nested structure)
    depth = filepath_normalized.count("/")
    if depth < 8:  # Relatively shallow
        score += 10
        reasons.append("shallow_structure")
    
    # Cap at 100
    score = max(0, min(100, score))
    
    return (score, ";".join(reasons))


def advanced_filter():
    """Perform advanced filtering with confidence scores."""
    
    print("🔍 Performing advanced content and context analysis...")
    
    kept_rows = []
    removed_rows = []
    fieldnames = None
    
    with open(INPUT_CSV, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        
        # Add analysis columns
        new_fields = ['confidence_score', 'analysis_reason', 'is_likely_yours']
        for field in new_fields:
            if field not in fieldnames:
                fieldnames.append(field)
        
        total = 0
        for row in reader:
            total += 1
            if total % 5000 == 0:
                print(f"   Processed {total:,} files...")
            
            filepath = row['full_path']
            filename = row['file_name']
            
            score, reason = calculate_confidence(filepath, filename)
            row['confidence_score'] = score
            row['analysis_reason'] = reason
            row['is_likely_yours'] = 'yes' if score >= 50 else 'no'
            
            if score >= 50:
                kept_rows.append(row)
            else:
                removed_rows.append(row)
    
    print(f"\n✅ Analysis complete!")
    print(f"   Total analyzed: {total:,}")
    print(f"   YOUR scripts (≥50 confidence): {len(kept_rows):,}")
    print(f"   Not your work (<50 confidence): {len(removed_rows):,}")
    print(f"   Reduction: {len(removed_rows)/total*100:.1f}%")
    
    # Sort by confidence score (highest first)
    kept_rows.sort(key=lambda x: int(x['confidence_score']), reverse=True)
    
    # Write results
    print(f"\n💾 Writing your scripts to: {OUTPUT_CSV}")
    with open(OUTPUT_CSV, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(kept_rows)
    
    print(f"💾 Writing analysis report to: {ANALYSIS_CSV}")
    with open(ANALYSIS_CSV, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(removed_rows)
    
    # Generate detailed report
    generate_detailed_report(kept_rows, removed_rows)
    
    return kept_rows


def generate_detailed_report(kept, removed):
    """Generate comprehensive analysis report."""
    
    report_path = "/Users/steven/python-marketplace-inventory/YOUR_SCRIPTS_REPORT.md"
    
    # Category breakdown
    categories = defaultdict(int)
    for row in kept:
        categories[row.get('category', 'unknown')] += 1
    
    # Directory breakdown
    directories = defaultdict(int)
    for row in kept:
        path = row['full_path']
        parts = path.replace("/Users/steven/", "").split("/")
        if len(parts) > 1:
            directories[parts[0]] += 1
    
    # Confidence score distribution
    score_ranges = {
        '90-100 (Definitely yours)': 0,
        '70-89 (Very likely)': 0,
        '50-69 (Likely)': 0,
    }
    for row in kept:
        score = int(row['confidence_score'])
        if score >= 90:
            score_ranges['90-100 (Definitely yours)'] += 1
        elif score >= 70:
            score_ranges['70-89 (Very likely)'] += 1
        else:
            score_ranges['50-69 (Likely)'] += 1
    
    # Marketplace ready
    marketplace_ready = sum(1 for row in kept if row.get('marketplace_ready', '').lower() == 'yes')
    
    # File types
    py_count = sum(1 for row in kept if row['file_name'].endswith('.py'))
    csv_count = sum(1 for row in kept if row['file_name'].endswith('.csv'))
    
    # Top valuable files
    top_files = sorted(kept, key=lambda x: x.get('estimated_value_range', '$0'), reverse=True)[:50]
    
    # Write report
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("# Your Python Scripts - Analysis Report\n\n")
        f.write(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        f.write("## Summary\n\n")
        f.write(f"| Metric | Count |\n")
        f.write(f"|--------|-------|\n")
        f.write(f"| **Your Scripts** | {len(kept):,} |\n")
        f.write(f"| Python Files | {py_count:,} |\n")
        f.write(f"| CSV Files | {csv_count:,} |\n")
        f.write(f"| Marketplace Ready | {marketplace_ready:,} ({marketplace_ready/len(kept)*100:.1f}%) |\n")
        f.write(f"| Removed (Not your work) | {len(removed):,} |\n\n")
        
        f.write("## Confidence Score Distribution\n\n")
        f.write("| Range | Count |\n")
        f.write("|-------|-------|\n")
        for range_name, count in score_ranges.items():
            f.write(f"| {range_name} | {count:,} |\n")
        f.write("\n")
        
        f.write("## Category Breakdown\n\n")
        f.write("| Category | Files |\n")
        f.write("|----------|-------|\n")
        for cat, count in sorted(categories.items(), key=lambda x: x[1], reverse=True):
            f.write(f"| {cat} | {count:,} |\n")
        f.write("\n")
        
        f.write("## Top Source Directories\n\n")
        f.write("| Directory | Files |\n")
        f.write("|-----------|-------|\n")
        for dir_name, count in sorted(directories.items(), key=lambda x: x[1], reverse=True)[:15]:
            f.write(f"| {dir_name} | {count:,} |\n")
        f.write("\n")
        
        f.write("## Recommended Next Steps\n\n")
        f.write("1. **Review high-confidence files** (90-100 score) - these are definitely your work\n")
        f.write("2. **Package by category** - create bundles for Upwork/Fiverr gigs\n")
        f.write("3. **Add documentation** - README files for each project\n")
        f.write("4. **Create demos** - screenshots or videos showing functionality\n")
        f.write("5. **Price strategically** - start with $200-$2,000 per script/service\n\n")
        
        f.write("---\n\n")
        f.write(f"**Files removed:** {len(removed):,} system/cloned files\n")
        f.write(f"**View removed files:** `marketplace_inventory_REMOVED.csv`\n")
    
    print(f"\n📄 Report saved: {report_path}")


if __name__ == "__main__":
    kept = advanced_filter()
    print(f"\n✅ Complete! Your scripts are in:")
    print(f"   {OUTPUT_CSV}")
    print(f"\n📊 View the report:")
    print(f"   /Users/steven/python-marketplace-inventory/YOUR_SCRIPTS_REPORT.md")
