#!/usr/bin/env python3
"""
ADD MISSED SCRIPTS TO MARKETPLACE EMPIRE
==========================================
Takes the newly found scripts and adds them to the marketplace empire.
"""

import csv
import shutil
from pathlib import Path
from datetime import datetime
from collections import defaultdict

# ============================================================
# Configuration
# ============================================================

MISSED_SCRIPTS_CSV = "/Users/steven/python-marketplace-inventory/MISSED_SCRIPTS.csv"
EMPIRE_BASE = Path("/Users/steven/PYTHON_MARKETPLACE_EMPIRE")
ADDED_DIR = EMPIRE_BASE / "NEWLY_ADDED_SCRIPTS"
ADDED_CSV = ADDED_DIR / "added_scripts.csv"

# ============================================================
# Categorization (same as before)
# ============================================================

def categorize_script(filepath: str, filename: str) -> tuple:
    """Categorize a script."""
    text = f"{filepath} {filename}".lower()
    
    # AI/LLM
    if any(x in text for x in ['llm', 'gpt', 'openai', 'anthropic', 'chat', 'agent', 'ai_', 'grok', 'claude']):
        return ("01_AI_LLM_TOOLS", "ai_agents")
    
    # Automation
    if any(x in text for x in ['bot', 'automation', 'automat', 'scraper', 'scrap', 'crawler']):
        return ("02_AUTOMATION_BOTS", "data_extractors")
    
    # Media
    if any(x in text for x in ['audio', 'video', 'image', 'photo', 'media', 'gallery']):
        return ("03_MEDIA_PROCESSING", "image_processing")
    
    # Business
    if any(x in text for x in ['crm', 'lead', 'revenue', 'dashboard', 'analytics']):
        return ("04_BUSINESS_TOOLS", "analytics_dashboards")
    
    # Web
    if any(x in text for x in ['web', 'api', 'fastapi', 'flask', 'django']):
        return ("05_WEB_DEVELOPMENT", "web_apps")
    
    # Data
    if any(x in text for x in ['csv', 'data', 'pandas', 'analyze']):
        return ("06_DATA_ANALYSIS", "analysis_engines")
    
    # Marketing
    if any(x in text for x in ['seo', 'marketing', 'content']):
        return ("07_MARKETING_SEO", "seo_tools")
    
    # Default
    return ("08_UTILITIES_SCRIPTS", "file_utilities")


def main():
    """Add missed scripts to empire."""
    
    print("="*70)
    print("📦 ADDING MISSED SCRIPTS TO MARKETPLACE EMPIRE")
    print("="*70)
    
    # Create output directory
    ADDED_DIR.mkdir(parents=True, exist_ok=True)
    
    # Load missed scripts
    if not Path(MISSED_SCRIPTS_CSV).exists():
        print(f"❌ File not found: {MISSED_SCRIPTS_CSV}")
        return
    
    with open(MISSED_SCRIPTS_CSV, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        missed_scripts = list(reader)
    
    print(f"\n📊 Loaded {len(missed_scripts):,} missed scripts")
    
    # Categorize and count
    categories = defaultdict(list)
    
    for script in missed_scripts:
        cat, subcat = categorize_script(script['full_path'], script['file_name'])
        script['assigned_category'] = cat
        script['assigned_subcategory'] = subcat
        categories[cat].append(script)
    
    print(f"\n📂 Category Breakdown:")
    for cat, scripts in sorted(categories.items(), key=lambda x: len(x[1]), reverse=True):
        print(f"   {cat:40s} {len(scripts):,} scripts")
    
    # Copy files to empire (top 50 per category to avoid overwhelming)
    print(f"\n📋 Copying files to empire...")
    
    total_copied = 0
    total_size = 0
    
    for cat, scripts in categories.items():
        cat_dir = EMPIRE_BASE / cat / "newly_added"
        cat_dir.mkdir(parents=True, exist_ok=True)
        
        # Sort by size (larger files first - more likely to be substantial)
        scripts.sort(key=lambda x: float(x.get('file_size_kb', 0)), reverse=True)
        
        # Copy top 50
        for script in scripts[:50]:
            src_path = Path(script['full_path'])
            
            if not src_path.exists():
                continue
            
            try:
                dest_path = cat_dir / script['file_name']
                
                # Handle duplicates
                if dest_path.exists():
                    base = dest_path.stem
                    ext = dest_path.suffix
                    counter = 1
                    while dest_path.exists():
                        dest_path = cat_dir / f"{base}_{counter}{ext}"
                        counter += 1
                
                shutil.copy2(src_path, dest_path)
                
                file_size = src_path.stat().st_size
                total_size += file_size
                total_copied += 1
                
            except Exception as e:
                pass
    
    print(f"\n✅ Copied {total_copied:,} files")
    print(f"💾 Total size: {total_size / (1024*1024):.1f} MB")
    
    # Save record
    with open(ADDED_CSV, 'w', newline='', encoding='utf-8') as f:
        if missed_scripts:
            fieldnames = list(missed_scripts[0].keys())
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(missed_scripts)
    
    print(f"\n📄 Record saved: {ADDED_CSV}")
    
    # Summary
    print("\n" + "="*70)
    print("✅ MISSED SCRIPTS ADDED TO EMPIRE!")
    print("="*70)
    print(f"\n📊 Summary:")
    print(f"   Total Missed: {len(missed_scripts):,}")
    print(f"   Added to Empire: {total_copied:,}")
    print(f"   Categories: {len(categories)}")
    
    print(f"\n📁 Location: {ADDED_DIR}")
    print("="*70)


if __name__ == "__main__":
    main()
