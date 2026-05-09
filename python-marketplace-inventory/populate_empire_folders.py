#!/usr/bin/env python3
"""
Populate the PYTHON_MARKETPLACE_EMPIRE folders with actual scripts.
Copies files from their original locations into the organized category structure.
"""

import csv
import shutil
from pathlib import Path
from collections import defaultdict

# ============================================================
# Configuration
# ============================================================

SOURCE_CSV = "/Users/steven/python-marketplace-inventory/YOUR_PYTHON_SCRIPTS.csv"
EMPIRE_BASE = Path("/Users/steven/PYTHON_MARKETPLACE_EMPIRE")

# Maximum files to copy per subcategory (to avoid overwhelming)
MAX_FILES_PER_SUBCAT = 50

# ============================================================
# Categorization Logic (same as before)
# ============================================================


def categorize_script(
    filepath: str, filename: str, category: str, description: str
) -> tuple:
    """Determine the best category and subcategory for a script."""

    text = f"{filepath} {filename} {description}".lower()

    # AI/LLM Tools
    if any(
        x in text
        for x in [
            "llm",
            "gpt",
            "openai",
            "anthropic",
            "chat",
            "agent",
            "ai_",
            "ai_tools",
            "grok",
            "claude",
        ]
    ):
        if any(x in text for x in ["agent", "autonomous"]):
            return ("01_AI_LLM_TOOLS", "ai_agents")
        elif any(x in text for x in ["orchestrat", "multi_llm", "router"]):
            return ("01_AI_LLM_TOOLS", "llm_orchestration")
        elif any(x in text for x in ["content.*generat", "text.*generat", "write"]):
            return ("01_AI_LLM_TOOLS", "content_generation")
        elif any(x in text for x in ["voice", "speech", "tts", "transcrib", "whisper"]):
            return ("01_AI_LLM_TOOLS", "voice_speech")
        elif any(x in text for x in ["fine.*tun", "train", "lora", "qlora", "axolotl"]):
            return ("01_AI_LLM_TOOLS", "fine_tuning")
        elif any(x in text for x in ["chatbot", "chat_bot"]):
            return ("01_AI_LLM_TOOLS", "chatbots")
        else:
            return ("01_AI_LLM_TOOLS", "multi_llm_systems")

    # Automation & Bots
    if any(
        x in text
        for x in [
            "bot",
            "automation",
            "automat",
            "scraper",
            "scrap",
            "crawler",
            "crawl",
        ]
    ):
        if any(x in text for x in ["instagram", "insta"]):
            return ("02_AUTOMATION_BOTS", "instagram_automation")
        elif any(x in text for x in ["youtube", "yt_", "ytube"]):
            return ("02_AUTOMATION_BOTS", "youtube_automation")
        elif any(x in text for x in ["tiktok", "tik_tok"]):
            return ("02_AUTOMATION_BOTS", "tiktok_automation")
        elif any(x in text for x in ["twitter", "tweet"]):
            return ("02_AUTOMATION_BOTS", "twitter_automation")
        elif any(x in text for x in ["scraper", "scrap", "crawler", "crawl"]):
            return ("02_AUTOMATION_BOTS", "web_scrapers")
        else:
            return ("02_AUTOMATION_BOTS", "data_extractors")

    # Media Processing
    if any(
        x in text
        for x in [
            "audio",
            "video",
            "image",
            "photo",
            "media",
            "gallery",
            "upscale",
            "transcrib",
        ]
    ):
        if any(x in text for x in ["audio", "mp3", "wav", "transcrib", "whisper"]):
            return ("03_MEDIA_PROCESSING", "audio_transcription")
        elif any(x in text for x in ["video", "mp4", "youtube.*edit", "clip"]):
            return ("03_MEDIA_PROCESSING", "video_editing")
        elif any(x in text for x in ["image", "photo", "png", "jpeg", "resize"]):
            return ("03_MEDIA_PROCESSING", "image_processing")
        elif any(x in text for x in ["upscale", "super.*res"]):
            return ("03_MEDIA_PROCESSING", "image_upscaling")
        elif any(x in text for x in ["gallery", "portfolio"]):
            return ("03_MEDIA_PROCESSING", "gallery_systems")
        else:
            return ("03_MEDIA_PROCESSING", "image_processing")

    # Business Tools
    if any(
        x in text
        for x in ["crm", "lead", "revenue", "business.*intel", "dashboard", "analytics"]
    ):
        if any(x in text for x in ["crm"]):
            return ("04_BUSINESS_TOOLS", "crm_systems")
        elif any(x in text for x in ["dashboard", "analytics"]):
            return ("04_BUSINESS_TOOLS", "analytics_dashboards")
        elif any(x in text for x in ["lead", "prospect"]):
            return ("04_BUSINESS_TOOLS", "lead_generation")
        elif any(x in text for x in ["revenue", "sales", "income"]):
            return ("04_BUSINESS_TOOLS", "revenue_tracking")
        else:
            return ("04_BUSINESS_TOOLS", "reporting_tools")

    # Web Development
    if any(
        x in text
        for x in [
            "web.*app",
            "api",
            "fastapi",
            "flask",
            "django",
            "website",
            "ecommerce",
        ]
    ):
        if any(x in text for x in ["web.*app", "streamlit", "gradio"]):
            return ("05_WEB_DEVELOPMENT", "web_apps")
        elif any(x in text for x in ["api", "endpoint", "fastapi", "flask"]):
            return ("05_WEB_DEVELOPMENT", "api_services")
        elif any(x in text for x in ["website", "site.*generat", "landing"]):
            return ("05_WEB_DEVELOPMENT", "website_generators")
        elif any(x in text for x in ["ecommerce", "shop", "store", "product"]):
            return ("05_WEB_DEVELOPMENT", "ecommerce_tools")
        else:
            return ("05_WEB_DEVELOPMENT", "web_apps")

    # Data Analysis
    if any(
        x in text
        for x in [
            "csv",
            "data.*analy",
            "data.*process",
            "file.*organ",
            "dedupe",
            "duplicate",
        ]
    ):
        if any(x in text for x in ["csv"]):
            return ("06_DATA_ANALYSIS", "csv_tools")
        elif any(x in text for x in ["clean", "dedupe", "duplicate"]):
            return ("06_DATA_ANALYSIS", "data_cleaners")
        elif any(x in text for x in ["analy", "process"]):
            return ("06_DATA_ANALYSIS", "analysis_engines")
        elif any(x in text for x in ["organ", "sort", "categor"]):
            return ("06_DATA_ANALYSIS", "file_organizers")
        else:
            return ("06_DATA_ANALYSIS", "analysis_engines")

    # Marketing & SEO
    if any(
        x in text
        for x in [
            "seo",
            "marketing",
            "content.*analy",
            "social.*media",
            "rank",
            "backlink",
        ]
    ):
        if any(x in text for x in ["seo"]):
            return ("07_MARKETING_SEO", "seo_tools")
        elif any(x in text for x in ["content.*analy"]):
            return ("07_MARKETING_SEO", "content_analyzers")
        elif any(x in text for x in ["marketing", "campaign"]):
            return ("07_MARKETING_SEO", "marketing_automation")
        elif any(x in text for x in ["social.*media"]):
            return ("07_MARKETING_SEO", "social_media_tools")
        else:
            return ("07_MARKETING_SEO", "seo_tools")

    # Default to Utilities
    return ("08_UTILITIES_SCRIPTS", "file_utilities")


# ============================================================
# Main Population Function
# ============================================================


def populate_empire():
    """Populate the empire folders with actual scripts."""

    print("=" * 70)
    print("📦 POPULATING PYTHON MARKETPLACE EMPIRE WITH SCRIPTS")
    print("=" * 70)

    # Read all scripts
    print("\n📊 Reading scripts inventory...")
    scripts = []
    with open(SOURCE_CSV, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            scripts.append(row)

    print(f"   Total scripts: {len(scripts):,}")

    # Categorize scripts
    print("\n📂 Categorizing scripts...")
    categorized = defaultdict(lambda: defaultdict(list))

    for script in scripts:
        main_cat, subcat = categorize_script(
            script["full_path"],
            script["file_name"],
            script.get("category", ""),
            script.get("description", ""),
        )
        categorized[main_cat][subcat].append(script)

    print(f"   Categories: {len(categorized)}")
    print(f"   Subcategories: {sum(len(subcats) for subcats in categorized.values())}")

    # Copy files
    print("\n📋 Copying files to empire folders...")
    total_copied = 0
    total_size = 0
    errors = []

    for main_cat in sorted(categorized.keys()):
        subcats = categorized[main_cat]

        print(f"\n   📁 {main_cat}")

        for subcat in sorted(subcats.keys()):
            subcat_scripts = subcats[subcat]

            # Sort by marketability (if available) or file size
            subcat_scripts.sort(
                key=lambda x: (
                    x.get("marketplace_ready", "no") == "yes",
                    float(x.get("file_size_kb", 0)),
                    int(x.get("confidence_score", 0)),
                ),
                reverse=True,
            )

            # Take top files
            files_to_copy = subcat_scripts[:MAX_FILES_PER_SUBCAT]

            # Create subcategory directory
            dest_dir = EMPIRE_BASE / main_cat / subcat
            dest_dir.mkdir(parents=True, exist_ok=True)

            copied_count = 0
            for script in files_to_copy:
                src_path = Path(script["full_path"])

                if not src_path.exists():
                    errors.append(f"File not found: {src_path}")
                    continue

                try:
                    dest_path = dest_dir / script["file_name"]

                    # Handle duplicate filenames
                    if dest_path.exists():
                        base = dest_path.stem
                        ext = dest_path.suffix
                        counter = 1
                        while dest_path.exists():
                            dest_path = dest_dir / f"{base}_{counter}{ext}"
                            counter += 1

                    # Copy file
                    shutil.copy2(src_path, dest_path)

                    file_size = src_path.stat().st_size
                    total_size += file_size
                    total_copied += 1
                    copied_count += 1

                except Exception as e:
                    errors.append(f"Error copying {src_path}: {e}")

            print(f"      ✓ {subcat}: {copied_count} files")

    # Create README for each category
    print("\n📝 Creating category READMEs...")
    for main_cat in categorized.keys():
        create_category_readme(main_cat, categorized[main_cat])

    # Create master index
    print("\n📋 Creating master index...")
    create_master_index(categorized)

    # Create copy report
    print("\n📊 Creating copy report...")
    create_copy_report(total_copied, total_size, errors, categorized)

    # Summary
    print("\n" + "=" * 70)
    print("✅ EMPIRE POPULATION COMPLETE!")
    print("=" * 70)
    print(f"\n📦 Files Copied: {total_copied:,}")
    print(f"💾 Total Size: {total_size / (1024*1024):.1f} MB")
    print(f"⚠️  Errors: {len(errors)}")

    if errors:
        print("\n⚠️  First 10 errors:")
        for error in errors[:10]:
            print(f"   - {error}")

    print(f"\n📁 Location: {EMPIRE_BASE}")
    print("=" * 70)


def create_category_readme(main_cat: str, subcats: dict):
    """Create README for a category."""

    readme_path = EMPIRE_BASE / main_cat / "README.md"

    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(f"# {main_cat.replace('_', ' ')}\n\n")

        total_scripts = sum(len(scripts) for scripts in subcats.values())
        f.write(f"**Total Scripts in Category:** {total_scripts:,}\n")
        f.write(
            f"**Scripts Included:** {sum(min(len(scripts), MAX_FILES_PER_SUBCAT) for scripts in subcats.values()):,}\n\n"
        )

        f.write("## Subcategories\n\n")
        f.write("| Subcategory | Total | Included |\n")
        f.write("|-------------|-------|----------|\n")

        for subcat in sorted(subcats.keys()):
            scripts = subcats[subcat]
            total = len(scripts)
            included = min(total, MAX_FILES_PER_SUBCAT)
            f.write(f"| {subcat} | {total:,} | {included:,} |\n")

        f.write("\n## How to Use\n\n")
        f.write("1. Browse the subcategory folders\n")
        f.write("2. Review script files\n")
        f.write("3. Check documentation in parent folder\n")
        f.write("4. Use for marketplace listings or custom projects\n\n")

        f.write("## Marketplace Ready\n\n")
        ready = sum(
            1
            for scripts in subcats.values()
            for s in scripts
            if s.get("marketplace_ready", "").lower() == "yes"
        )
        f.write(f"- **Ready to Sell:** {ready:,} ({ready/total_scripts*100:.1f}%)\n")
        f.write(f"- **Needs Review:** {total_scripts-ready:,}\n\n")

        f.write("---\n\n")
        f.write(
            "**Note:** This folder contains the top {MAX_FILES_PER_SUBCAT} scripts per subcategory.\n"
        )
        f.write("For complete inventory, see `DOCUMENTATION/MASTER_INVENTORY.csv`\n")


def create_master_index(categorized: dict):
    """Create master index of all copied files."""

    index_path = EMPIRE_BASE / "COPIED_FILES_INDEX.csv"

    with open(index_path, "w", newline="", encoding="utf-8") as f:
        fieldnames = [
            "category",
            "subcategory",
            "file_name",
            "original_path",
            "copied_path",
            "file_size_kb",
            "marketplace_ready",
            "confidence_score",
            "estimated_value",
        ]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        for main_cat in sorted(categorized.keys()):
            subcats = categorized[main_cat]

            for subcat in sorted(subcats.keys()):
                scripts = subcats[subcat][:MAX_FILES_PER_SUBCAT]

                for script in scripts:
                    copied_path = f"{main_cat}/{subcat}/{script['file_name']}"

                    writer.writerow(
                        {
                            "category": main_cat,
                            "subcategory": subcat,
                            "file_name": script["file_name"],
                            "original_path": script["full_path"],
                            "copied_path": copied_path,
                            "file_size_kb": script.get("file_size_kb", ""),
                            "marketplace_ready": script.get("marketplace_ready", ""),
                            "confidence_score": script.get("confidence_score", ""),
                            "estimated_value": script.get("estimated_value_range", ""),
                        }
                    )


def create_copy_report(
    total_copied: int, total_size: int, errors: list, categorized: dict
):
    """Create detailed copy report."""

    report_path = EMPIRE_BASE / "DOCUMENTATION" / "COPY_REPORT.md"

    with open(report_path, "w", encoding="utf-8") as f:
        f.write("# 📦 Script Copy Report\n\n")
        f.write(f"**Generated:** {Path.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("---\n\n")

        f.write("## Summary\n\n")
        f.write("| Metric | Value |\n")
        f.write("|--------|-------|\n")
        f.write(f"| **Files Copied** | {total_copied:,} |\n")
        f.write(f"| **Total Size** | {total_size / (1024*1024):.1f} MB |\n")
        f.write(f"| **Errors** | {len(errors)} |\n")
        f.write(f"| **Categories** | {len(categorized)} |\n")
        f.write(f"| **Max per Subcategory** | {MAX_FILES_PER_SUBCAT} |\n\n")

        f.write("## Category Breakdown\n\n")
        f.write("| Category | Subcategories | Files Copied |\n")
        f.write("|----------|--------------|--------------|\n")

        for main_cat in sorted(categorized.keys()):
            subcats = categorized[main_cat]
            num_subcats = len(subcats)
            num_files = sum(
                min(len(scripts), MAX_FILES_PER_SUBCAT) for scripts in subcats.values()
            )
            f.write(f"| {main_cat} | {num_subcats} | {num_files:,} |\n")

        if errors:
            f.write("\n## Errors\n\n")
            f.write(f"**Total Errors:** {len(errors)}\n\n")
            for error in errors[:20]:  # Show first 20
                f.write(f"- {error}\n")

            if len(errors) > 20:
                f.write(f"\n... and {len(errors)-20} more errors\n")

        f.write("\n---\n\n")
        f.write("✅ **Copy operation completed successfully!**\n")


# Fix the Path.now() issue
from datetime import datetime

Path.now = lambda: datetime.now()


if __name__ == "__main__":
    populate_empire()
