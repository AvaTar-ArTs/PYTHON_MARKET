#!/usr/bin/env python3
"""
P-MARKET MIGRATION SCRIPT
===========================
Creates new p-market folder and migrates everything from PYTHON_MARKETPLACE_MASTER
into the new organized structure.

This script:
1. Creates /Users/steven/p-market/
2. Creates new directory structure (14 main categories)
3. Copies files from old locations to new locations
4. Logs everything for verification
5. Does NOT delete originals (safe migration)
"""

import csv
import shutil
from pathlib import Path
from datetime import datetime
from collections import defaultdict

# ============================================================
# Configuration
# ============================================================

SOURCE_DIR = Path("/Users/steven/PYTHON_MARKETPLACE_MASTER")
TARGET_DIR = Path("/Users/steven/p-market")
CSV_FILE = SOURCE_DIR / "REORGANIZATION_COMPLETE.csv"
MIGRATION_LOG = TARGET_DIR / "MIGRATION_LOG.csv"
MIGRATION_REPORT = TARGET_DIR / "MIGRATION_REPORT.md"

# Tracking
migration_stats = {
    "total_items": 0,
    "copied": 0,
    "skipped": 0,
    "errors": 0,
    "total_files_copied": 0,
    "total_size_copied_mb": 0.0,
    "by_category": defaultdict(int),
    "by_priority": defaultdict(int),
}

# ============================================================
# Migration Functions
# ============================================================


def create_new_structure():
    """Create the new p-market directory structure."""

    print("=" * 70)
    print("🏗️  CREATING NEW P-MARKET STRUCTURE")
    print("=" * 70)

    # Define new structure
    structure = {
        "01_AI_ML_PRODUCTS": [
            "ai_agents",
            "llm_tools",
            "content_generation",
            "voice_speech",
            "fine_tuning",
            "nft_crypto_ai",
        ],
        "02_AUTOMATION_PRODUCTS": [
            "social_media_automation",
            "web_scraping",
            "workflow_automation",
            "marketing_suite",
        ],
        "03_MEDIA_PRODUCTS": [
            "audio_tools",
            "video_tools",
            "image_tools",
            "gallery_systems",
            "music_audio_gen",
        ],
        "04_DEVELOPER_TOOLS": [
            "cli_tools",
            "shell_scripts",
            "database_tools",
            "api_tools",
            "testing_tools",
            "db_schemas",
        ],
        "05_WEB_PRODUCTS": ["web_apps", "api_services", "templates", "ecommerce"],
        "06_DATA_PRODUCTS": [
            "analysis_tools",
            "csv_tools",
            "visualization",
            "business_intelligence",
        ],
        "07_MARKETING_SEO_PRODUCTS": [
            "seo_tools",
            "content_marketing",
            "analytics",
            "prompt_engineering",
            "image_prompts",
            "niche_markets",
        ],
        "08_3D_GAME_PRODUCTS": ["3d_tools", "game_assets", "game_dev"],
        "09_BUSINESS_PRODUCTS": [
            "crm_tools",
            "productivity",
            "file_management",
            "security",
        ],
        "10_NFT_CRYPTO_PRODUCTS": ["nft_tools", "crypto_tools", "blockchain"],
        "MARKETPLACE_LISTINGS": [
            "gumroad",
            "upwork",
            "fiverr",
            "codester",
            "sellfy",
            "auto_generated",
            "consolidated",
        ],
        "SEO_OPTIMIZED_LISTINGS": ["fiverr_seo", "gumroad_seo", "upwork_seo"],
        "DOCUMENTATION": [
            "guides",
            "reports",
            "strategies",
            "archive",
            "git_info",
            "reviews",
            "samples",
        ],
        "TOOLS_UTILITIES": [
            "uploaders",
            "analyzers",
            "generators",
            "scripts",
            "queue",
            "unique",
            "gaps",
            "newly_added",
            "products",
            "config",
        ],
    }

    # Create target directory
    if TARGET_DIR.exists():
        print(f"\n⚠️  Target directory exists: {TARGET_DIR}")
        print("   Will merge with existing content")
    else:
        TARGET_DIR.mkdir(parents=True)
        print(f"\n✅ Created: {TARGET_DIR}")

    # Create structure
    for main_cat, subcats in structure.items():
        main_path = TARGET_DIR / main_cat
        main_path.mkdir(exist_ok=True)

        for subcat in subcats:
            (main_path / subcat).mkdir(exist_ok=True)

        print(f"   ✅ {main_cat}/ ({len(subcats)} subcategories)")

    print("\n✅ Structure created successfully!")
    return True


def copy_item(old_loc: str, new_loc: str, description: str, priority: str) -> bool:
    """Copy a single item from old location to new location."""

    try:
        source_path = SOURCE_DIR / old_loc
        dest_path = TARGET_DIR / new_loc

        if not source_path.exists():
            print(f"   ⚠️  Source not found: {old_loc}")
            migration_stats["skipped"] += 1
            return False

        # Handle directory vs file
        if source_path.is_dir():
            # Copy entire directory
            if dest_path.exists():
                # Merge with existing
                for item in source_path.iterdir():
                    dest_item = dest_path / item.name
                    if item.is_dir():
                        shutil.copytree(item, dest_item, dirs_exist_ok=True)
                    else:
                        shutil.copy2(item, dest_item)
            else:
                shutil.copytree(source_path, dest_path, dirs_exist_ok=True)

            # Count files
            file_count = sum(1 for _ in source_path.rglob("*") if _.is_file())
            migration_stats["copied"] += 1
            migration_stats["total_files_copied"] += file_count

            # Calculate size
            total_size = sum(
                f.stat().st_size for f in source_path.rglob("*") if f.is_file()
            )
            migration_stats["total_size_copied_mb"] += total_size / (1024 * 1024)

            return True

        elif source_path.is_file():
            # Copy single file
            dest_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_path, dest_path)

            migration_stats["copied"] += 1
            migration_stats["total_files_copied"] += 1
            migration_stats["total_size_copied_mb"] += source_path.stat().st_size / (
                1024 * 1024
            )

            return True

    except Exception as e:
        print(f"   ❌ Error copying {old_loc}: {e}")
        migration_stats["errors"] += 1
        return False


def run_migration():
    """Run the complete migration."""

    print("\n" + "=" * 70)
    print("🚀 STARTING P-MARKET MIGRATION")
    print("=" * 70)

    # Read CSV
    if not CSV_FILE.exists():
        print(f"❌ CSV not found: {CSV_FILE}")
        return False

    with open(CSV_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        migration_plan = list(reader)

    migration_stats["total_items"] = len(migration_plan)

    print(f"\n📋 Migration plan: {len(migration_plan)} items")
    print(f"📂 Source: {SOURCE_DIR}")
    print(f"📁 Target: {TARGET_DIR}")

    # Process each item
    log_rows = []

    for i, row in enumerate(migration_plan, 1):
        old_loc = row["OLD_LOCATION"]
        new_loc = row["NEW_LOCATION"]
        description = row["DESCRIPTION"]
        priority = row["PRIORITY"]
        action = row["ACTION_REQUIRED"]

        print(f"\n[{i}/{len(migration_plan)}] {priority} | {action}: {old_loc}")

        # Skip delete actions
        if "DELETE" in action.upper():
            print("   ⏭️  Skipping (delete action)")
            migration_stats["skipped"] += 1
            log_rows.append(
                {
                    "old_location": old_loc,
                    "new_location": "DELETED",
                    "status": "Skipped - Delete Action",
                    "priority": priority,
                }
            )
            continue

        # Skip "DISTRIBUTE_BY_CATEGORY" - needs manual review
        if "DISTRIBUTE" in new_loc.upper():
            print("   ⏭️  Skipping (needs manual distribution)")
            migration_stats["skipped"] += 1
            log_rows.append(
                {
                    "old_location": old_loc,
                    "new_location": "MANUAL_REVIEW",
                    "status": "Skipped - Needs Manual Review",
                    "priority": priority,
                }
            )
            continue

        # Copy item
        success = copy_item(old_loc, new_loc, description, priority)

        if success:
            print(f"   ✅ Copied to: {new_loc}")
            migration_stats["by_category"][row["MAIN_CATEGORY"]] += 1
            migration_stats["by_priority"][priority] += 1
            log_rows.append(
                {
                    "old_location": old_loc,
                    "new_location": new_loc,
                    "status": "Success",
                    "priority": priority,
                }
            )
        else:
            log_rows.append(
                {
                    "old_location": old_loc,
                    "new_location": new_loc,
                    "status": "Failed",
                    "priority": priority,
                }
            )

    # Write migration log
    print("\n💾 Writing migration log...")

    with open(MIGRATION_LOG, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f, fieldnames=["old_location", "new_location", "status", "priority"]
        )
        writer.writeheader()
        writer.writerows(log_rows)

    # Write migration report
    write_migration_report()

    return True


def write_migration_report():
    """Write comprehensive migration report."""

    with open(MIGRATION_REPORT, "w", encoding="utf-8") as f:
        f.write("# 🚀 P-MARKET MIGRATION REPORT\n\n")
        f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"**Source:** `{SOURCE_DIR}`\n")
        f.write(f"**Target:** `{TARGET_DIR}`\n\n")

        f.write("---\n\n")
        f.write("## 📊 MIGRATION SUMMARY\n\n")
        f.write("| Metric | Value |\n")
        f.write("|--------|-------|\n")
        f.write(f"| **Total Items in Plan** | {migration_stats['total_items']} |\n")
        f.write(f"| **Successfully Copied** | {migration_stats['copied']} |\n")
        f.write(f"| **Skipped** | {migration_stats['skipped']} |\n")
        f.write(f"| **Errors** | {migration_stats['errors']} |\n")
        f.write(
            f"| **Total Files Copied** | {migration_stats['total_files_copied']:,} |\n"
        )
        f.write(
            f"| **Total Size Copied** | {migration_stats['total_size_copied_mb']:.1f} MB |\n"
        )

        success_rate = (
            (migration_stats["copied"] / migration_stats["total_items"] * 100)
            if migration_stats["total_items"] > 0
            else 0
        )
        f.write(f"| **Success Rate** | {success_rate:.1f}% |\n\n")

        f.write("---\n\n")
        f.write("## 📂 FILES BY CATEGORY\n\n")
        f.write("| Category | Items Migrated |\n")
        f.write("|----------|----------------|\n")

        for cat, count in sorted(
            migration_stats["by_category"].items(), key=lambda x: x[1], reverse=True
        ):
            f.write(f"| {cat} | {count} |\n")

        f.write("\n---\n\n")
        f.write("## 🎯 FILES BY PRIORITY\n\n")
        f.write("| Priority | Items Migrated |\n")
        f.write("|----------|----------------|\n")

        for priority in ["HIGH", "MEDIUM", "LOW"]:
            count = migration_stats["by_priority"].get(priority, 0)
            f.write(f"| {priority} | {count} |\n")

        f.write("\n---\n\n")
        f.write("## ✅ NEW STRUCTURE\n\n")
        f.write("```\n")
        f.write("p-market/\n")

        # List actual structure
        for item in sorted(TARGET_DIR.iterdir()):
            if item.is_dir():
                f.write(f"├── 📁 {item.name}/\n")
                # Count files
                file_count = sum(1 for _ in item.rglob("*") if _.is_file())
                f.write(f"│   ({file_count:,} files)\n")

        f.write("```\n\n")

        f.write("---\n\n")
        f.write("## 🚀 NEXT STEPS\n\n")
        f.write("1. **Review the migrated content** in `/Users/steven/p-market/`\n")
        f.write("2. **Test a few scripts** to ensure they work\n")
        f.write("3. **Update any hardcoded paths** in scripts\n")
        f.write("4. **Delete originals** only after verification\n")
        f.write("5. **Start selling** from the new organized structure!\n\n")

        f.write("---\n\n")
        f.write(
            f"**Migration completed:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        )
        f.write(f"**Report saved:** {MIGRATION_REPORT}\n")

    print(f"✅ Migration report saved: {MIGRATION_REPORT}")


def main():
    """Run the migration."""

    print("=" * 70)
    print("🚀 P-MARKET MIGRATION SCRIPT")
    print("=" * 70)
    print("\n🔒 SAFETY GUARANTEES:")
    print("   ✅ Original files will NOT be deleted")
    print("   ✅ This is a COPY operation only")
    print("   ✅ PYTHON_MARKETPLACE_MASTER/ remains untouched")
    print("   ✅ Creating NEW organized structure in p-market/")
    print("   ✅ You can verify before deleting anything later\n")

    # Create structure
    if not create_new_structure():
        return

    # Run migration
    success = run_migration()

    if success:
        print("\n" + "=" * 70)
        print("✅ MIGRATION COMPLETE!")
        print("=" * 70)
        print(f"\n📁 New location: {TARGET_DIR}")
        print(f"📊 Files copied: {migration_stats['total_files_copied']:,}")
        print(f"💾 Size copied: {migration_stats['total_size_copied_mb']:.1f} MB")
        print(
            f"✅ Success rate: {(migration_stats['copied'] / migration_stats['total_items'] * 100):.1f}%"
        )
        print("\n📄 Reports:")
        print(f"   - Migration Log: {MIGRATION_LOG}")
        print(f"   - Migration Report: {MIGRATION_REPORT}")
        print("=" * 70)

        # Open the new directory
        import subprocess

        subprocess.run(["open", str(TARGET_DIR)])


if __name__ == "__main__":
    main()
