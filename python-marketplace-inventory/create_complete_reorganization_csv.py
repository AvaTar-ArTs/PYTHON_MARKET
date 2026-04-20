#!/usr/bin/env python3
"""
UPDATED REORGANIZATION CSV - COMPLETE MAPPING
===============================================
Creates comprehensive old → new mapping CSV including:
- Original 61 CSV plan items
- 15 missing directories discovered in analysis
- 88 root-level files
- Clear old → new mappings with priorities
"""

import csv
from pathlib import Path
from datetime import datetime

MASTER_DIR = Path("/Users/steven/PYTHON_MARKETPLACE_MASTER")
CSV_OUTPUT = MASTER_DIR / "REORGANIZATION_COMPLETE.csv"

# ============================================================
# COMPLETE MAPPING DATA
# ============================================================

MAPPING_DATA = [
    # =================================================================
    # SECTION 1: ORIGINAL 8 CATEGORY DIRECTORIES
    # =================================================================
    ["01_AI_LLM_TOOLS", "01_AI_ML_PRODUCTS/ai_agents", "01_AI_ML_PRODUCTS", "ai_agents", 745, "AI Agent Frameworks & Tools", "Move & Reorganize", "HIGH", "Original category"],
    ["02_AUTOMATION_BOTS", "02_AUTOMATION_PRODUCTS/social_media_automation", "02_AUTOMATION_PRODUCTS", "social_media_automation", 295, "Social Media Bots & Tools", "Move & Reorganize", "HIGH", "Original category"],
    ["03_MEDIA_PROCESSING", "03_MEDIA_PRODUCTS/image_tools", "03_MEDIA_PRODUCTS", "image_tools", 302, "Image Processing & Upscaling", "Move & Reorganize", "HIGH", "Original category"],
    ["04_BUSINESS_TOOLS", "09_BUSINESS_PRODUCTS/crm_tools", "09_BUSINESS_PRODUCTS", "crm_tools", 60, "CRM & Customer Management", "Move & Reorganize", "HIGH", "Original category"],
    ["05_WEB_DEVELOPMENT", "05_WEB_PRODUCTS/web_apps", "05_WEB_PRODUCTS", "web_apps", 401, "Complete Web Applications", "Move & Reorganize", "HIGH", "Original category"],
    ["06_DATA_ANALYSIS", "06_DATA_PRODUCTS/analysis_tools", "06_DATA_PRODUCTS", "analysis_tools", 159, "Data Analysis Scripts", "Move & Reorganize", "HIGH", "Original category"],
    ["07_MARKETING_SEO", "07_MARKETING_SEO_PRODUCTS/seo_tools", "07_MARKETING_SEO_PRODUCTS", "seo_tools", 79, "SEO Optimization Tools", "Move & Reorganize", "HIGH", "Original category"],
    ["08_UTILITIES_SCRIPTS", "04_DEVELOPER_TOOLS/shell_scripts", "04_DEVELOPER_TOOLS", "shell_scripts", 103, "Shell Script Collection", "Move & Reorganize", "MEDIUM", "Original category"],
    
    # =================================================================
    # SECTION 2: MARKETPLACE SYSTEMS (5 separate folders)
    # =================================================================
    ["GUMROAD", "MARKETPLACE_LISTINGS/gumroad", "MARKETPLACE_LISTINGS", "gumroad", 5, "Gumroad Product Listings", "Move & Consolidate", "HIGH", "Marketplace system"],
    ["UPWORK", "MARKETPLACE_LISTINGS/upwork", "MARKETPLACE_LISTINGS", "upwork", 5, "Upwork Project Catalog", "Move & Consolidate", "HIGH", "Marketplace system"],
    ["FIVERR", "MARKETPLACE_LISTINGS/fiverr", "MARKETPLACE_LISTINGS", "fiverr", 5, "Fiverr Gig Listings", "Move & Consolidate", "HIGH", "Marketplace system"],
    ["CODESTER", "MARKETPLACE_LISTINGS/codester", "MARKETPLACE_LISTINGS", "codester", 5, "Codester Item Listings", "Move & Consolidate", "HIGH", "Marketplace system"],
    ["SELLFY", "MARKETPLACE_LISTINGS/sellfy", "MARKETPLACE_LISTINGS", "sellfy", 5, "Sellfy Product Listings", "Move & Consolidate", "HIGH", "Marketplace system"],
    
    # =================================================================
    # SECTION 3: SEO OPTIMIZED LISTINGS
    # =================================================================
    ["SEO_OPTIMIZED_LISTINGS", "SEO_OPTIMIZED_LISTINGS", "SEO_OPTIMIZED_LISTINGS", "consolidated", 202, "Top 1-5% SEO Listings", "Keep & Organize", "HIGH", "SEO listings"],
    
    # =================================================================
    # SECTION 4: DOCUMENTATION
    # =================================================================
    ["DOCUMENTATION", "DOCUMENTATION", "DOCUMENTATION", "consolidated", 15, "Master Documentation", "Keep & Organize", "MEDIUM", "Documentation"],
    
    # =================================================================
    # SECTION 5: NEWLY GENERATED CONTENT (9 categories, 22 files)
    # =================================================================
    ["NEW_CONTENT_GENERATED/3D_MODELS", "08_3D_GAME_PRODUCTS/3d_tools", "08_3D_GAME_PRODUCTS", "3d_tools", 4, "3D Model Generation & Tools", "Move & Reorganize", "MEDIUM", "New content"],
    ["NEW_CONTENT_GENERATED/GAME_ASSETS", "08_3D_GAME_PRODUCTS/game_assets", "08_3D_GAME_PRODUCTS", "game_assets", 3, "Game Asset Tools & Generators", "Move & Reorganize", "MEDIUM", "New content"],
    ["NEW_CONTENT_GENERATED/NFT_TOOLS", "10_NFT_CRYPTO_PRODUCTS/nft_tools", "10_NFT_CRYPTO_PRODUCTS", "nft_tools", 3, "NFT Generation & Management", "Move & Reorganize", "MEDIUM", "New content"],
    ["NEW_CONTENT_GENERATED/CRYPTO_TOOLS", "10_NFT_CRYPTO_PRODUCTS/crypto_tools", "10_NFT_CRYPTO_PRODUCTS", "crypto_tools", 2, "Cryptocurrency Tools", "Move & Reorganize", "MEDIUM", "New content"],
    ["NEW_CONTENT_GENERATED/MUSIC_AUDIO", "03_MEDIA_PRODUCTS/music_audio_gen", "03_MEDIA_PRODUCTS", "music_audio_gen", 2, "Music & Audio Generation", "Move & Reorganize", "MEDIUM", "New content"],
    ["NEW_CONTENT_GENERATED/VIDEO_TOOLS", "03_MEDIA_PRODUCTS/video_tools", "03_MEDIA_PRODUCTS", "video_tools", 2, "Video Editing Tools", "Move & Reorganize", "MEDIUM", "New content"],
    ["NEW_CONTENT_GENERATED/IMAGE_PROMPTS", "07_MARKETING_SEO_PRODUCTS/image_prompts", "07_MARKETING_SEO_PRODUCTS", "image_prompts", 2, "Image Generation Prompts", "Move & Reorganize", "MEDIUM", "New content"],
    ["NEW_CONTENT_GENERATED/DATABASE_SCHEMAS", "04_DEVELOPER_TOOLS/db_schemas", "04_DEVELOPER_TOOLS", "db_schemas", 2, "Database Schema Tools", "Move & Reorganize", "MEDIUM", "New content"],
    ["NEW_CONTENT_GENERATED/MARKETING_TOOLS", "02_AUTOMATION_PRODUCTS/marketing_suite", "02_AUTOMATION_PRODUCTS", "marketing_suite", 2, "Marketing Automation Suite", "Move & Reorganize", "MEDIUM", "New content"],
    
    # =================================================================
    # SECTION 6: MISSING DIRECTORIES (15 discovered in analysis)
    # =================================================================
    ["AUTO_LISTINGS", "MARKETPLACE_LISTINGS/auto_generated", "MARKETPLACE_LISTINGS", "auto_generated", 1133, "Auto-generated listings", "Move & Consolidate", "HIGH", "Missing from original CSV"],
    ["FINISHED_PRODUCTS", "DISTRIBUTE_BY_CATEGORY", "VARIOUS", "various", 391, "Finished products - distribute", "Review & Distribute", "HIGH", "Missing from original CSV"],
    ["ORIGINAL_PRODUCTS_v1", "DOCUMENTATION/archive/v1", "DOCUMENTATION", "archive", 51, "Original products v1", "Archive", "LOW", "Missing from original CSV"],
    ["ORIGINAL_PRODUCTS_v2", "DOCUMENTATION/archive/v2", "DOCUMENTATION", "archive", 111, "Original products v2", "Archive", "LOW", "Missing from original CSV"],
    ["SELLABLE_HOME_QUEUE", "TOOLS_UTILITIES/queue", "TOOLS_UTILITIES", "queue", 12, "Sellable home queue", "Move & Organize", "MEDIUM", "Missing from original CSV"],
    ["UNIQUE_PRODUCTS", "TOOLS_UTILITIES/unique", "TOOLS_UTILITIES", "unique", 14, "Unique products", "Move & Organize", "MEDIUM", "Missing from original CSV"],
    ["GAP_PRODUCTS", "TOOLS_UTILITIES/gaps", "TOOLS_UTILITIES", "gaps", 19, "Gap products", "Move & Organize", "LOW", "Missing from original CSV"],
    ["NEWLY_ADDED_SCRIPTS", "TOOLS_UTILITIES/newly_added", "TOOLS_UTILITIES", "newly_added", 1, "Newly added scripts", "Move & Organize", "LOW", "Missing from original CSV"],
    ["avatararts_site", "05_WEB_PRODUCTS/web_apps/avatararts", "05_WEB_PRODUCTS", "web_apps", 56, "AvatarArts website", "Move & Reorganize", "MEDIUM", "Missing from original CSV"],
    ["niche-market", "07_MARKETING_SEO_PRODUCTS/niche_markets", "07_MARKETING_SEO_PRODUCTS", "niche_markets", 23, "Niche market tools", "Move & Reorganize", "MEDIUM", "Missing from original CSV"],
    ["products", "TOOLS_UTILITIES/products", "TOOLS_UTILITIES", "products", 5, "Products folder", "Move & Organize", "LOW", "Missing from original CSV"],
    ["review", "DOCUMENTATION/reviews", "DOCUMENTATION", "reviews", 20, "Review files", "Move & Organize", "LOW", "Missing from original CSV"],
    ["backup", "DELETE_OR_ARCHIVE", "N/A", "N/A", 9, "Backup folder", "Delete or Archive", "LOW", "Missing from original CSV"],
    ["MARKETPLACE_LISTINGS", "MARKETPLACE_LISTINGS/consolidated", "MARKETPLACE_LISTINGS", "consolidated", 3, "Marketplace listings root", "Consolidate", "MEDIUM", "Missing from original CSV"],
    ["GIT_REPO", "DOCUMENTATION/git_info", "DOCUMENTATION", "git_info", 1, "Git repo info", "Move & Organize", "LOW", "Missing from original CSV"],
    
    # =================================================================
    # SECTION 7: ROOT-LEVEL PYTHON SCRIPTS (29 files)
    # =================================================================
    ["AUTOMATED_LISTING_UPLOADER.py", "TOOLS_UTILITIES/uploaders/AUTOMATED_LISTING_UPLOADER.py", "TOOLS_UTILITIES", "uploaders", 1, "Automated listing uploader", "Move", "MEDIUM", "Root file"],
    ["advanced_seo_listings.py", "TOOLS_UTILITIES/generators/advanced_seo_listings.py", "TOOLS_UTILITIES", "generators", 1, "Advanced SEO listings generator", "Move", "MEDIUM", "Root file"],
    ["analyze_empire_versions.py", "TOOLS_UTILITIES/analyzers/analyze_empire_versions.py", "TOOLS_UTILITIES", "analyzers", 1, "Empire versions analyzer", "Move", "LOW", "Root file"],
    ["add_missed_scripts.py", "TOOLS_UTILITIES/scripts/add_missed_scripts.py", "TOOLS_UTILITIES", "scripts", 1, "Add missed scripts tool", "Move", "LOW", "Root file"],
    ["advanced_content_filter.py", "TOOLS_UTILITIES/scripts/advanced_content_filter.py", "TOOLS_UTILITIES", "scripts", 1, "Advanced content filter", "Move", "LOW", "Root file"],
    ["build_finished_products.py", "TOOLS_UTILITIES/scripts/build_finished_products.py", "TOOLS_UTILITIES", "scripts", 1, "Build finished products", "Move", "MEDIUM", "Root file"],
    ["build_portfolio_inventory.py", "TOOLS_UTILITIES/scripts/build_portfolio_inventory.py", "TOOLS_UTILITIES", "scripts", 1, "Build portfolio inventory", "Move", "MEDIUM", "Root file"],
    ["codester_uploader.py", "TOOLS_UTILITIES/uploaders/codester_uploader.py", "TOOLS_UTILITIES", "uploaders", 1, "Codester uploader", "Move", "MEDIUM", "Root file"],
    ["comprehensive_content_scan.py", "TOOLS_UTILITIES/analyzers/comprehensive_content_scan.py", "TOOLS_UTILITIES", "analyzers", 1, "Comprehensive content scan", "Move", "LOW", "Root file"],
    ["comprehensive_scan.py", "TOOLS_UTILITIES/analyzers/comprehensive_scan.py", "TOOLS_UTILITIES", "analyzers", 1, "Comprehensive scan tool", "Move", "LOW", "Root file"],
    ["create_comprehensive_package.py", "TOOLS_UTILITIES/generators/create_comprehensive_package.py", "TOOLS_UTILITIES", "generators", 1, "Create comprehensive package", "Move", "MEDIUM", "Root file"],
    ["create_separate_systems.py", "TOOLS_UTILITIES/generators/create_separate_systems.py", "TOOLS_UTILITIES", "generators", 1, "Create separate systems", "Move", "MEDIUM", "Root file"],
    ["deep_commercial_analysis.py", "TOOLS_UTILITIES/analyzers/deep_commercial_analysis.py", "TOOLS_UTILITIES", "analyzers", 1, "Deep commercial analysis", "Move", "LOW", "Root file"],
    ["extract_top_scripts.py", "TOOLS_UTILITIES/scripts/extract_top_scripts.py", "TOOLS_UTILITIES", "scripts", 1, "Extract top scripts", "Move", "MEDIUM", "Root file"],
    ["filter_system_files.py", "TOOLS_UTILITIES/scripts/filter_system_files.py", "TOOLS_UTILITIES", "scripts", 1, "Filter system files", "Move", "LOW", "Root file"],
    ["fiverr_uploader.py", "TOOLS_UTILITIES/uploaders/fiverr_uploader.py", "TOOLS_UTILITIES", "uploaders", 1, "Fiverr uploader", "Move", "MEDIUM", "Root file"],
    ["generate_inventory.py", "TOOLS_UTILITIES/generators/generate_inventory.py", "TOOLS_UTILITIES", "generators", 1, "Generate inventory", "Move", "MEDIUM", "Root file"],
    ["gumroad_uploader.py", "TOOLS_UTILITIES/uploaders/gumroad_uploader.py", "TOOLS_UTILITIES", "uploaders", 1, "Gumroad uploader", "Move", "MEDIUM", "Root file"],
    ["marketplace_sell_automation.py", "TOOLS_UTILITIES/uploaders/marketplace_sell_automation.py", "TOOLS_UTILITIES", "uploaders", 1, "Marketplace sell automation", "Move", "MEDIUM", "Root file"],
    ["master_merge.py", "TOOLS_UTILITIES/scripts/master_merge.py", "TOOLS_UTILITIES", "scripts", 1, "Master merge tool", "Move", "LOW", "Root file"],
    ["populate_empire_folders.py", "TOOLS_UTILITIES/scripts/populate_empire_folders.py", "TOOLS_UTILITIES", "scripts", 1, "Populate empire folders", "Move", "LOW", "Root file"],
    ["rebuild_empire.py", "TOOLS_UTILITIES/scripts/rebuild_empire.py", "TOOLS_UTILITIES", "scripts", 1, "Rebuild empire tool", "Move", "LOW", "Root file"],
    ["rebuild_empire_v3.py", "TOOLS_UTILITIES/scripts/rebuild_empire_v3.py", "TOOLS_UTILITIES", "scripts", 1, "Rebuild empire v3", "Move", "LOW", "Root file"],
    ["rebuild_marketplace_inventory.py", "TOOLS_UTILITIES/scripts/rebuild_marketplace_inventory.py", "TOOLS_UTILITIES", "scripts", 1, "Rebuild marketplace inventory", "Move", "LOW", "Root file"],
    ["rebuild_marketplace_inventory_v2.py", "TOOLS_UTILITIES/scripts/rebuild_marketplace_inventory_v2.py", "TOOLS_UTILITIES", "scripts", 1, "Rebuild marketplace inventory v2", "Move", "LOW", "Root file"],
    ["run_all_marketplaces.py", "TOOLS_UTILITIES/scripts/run_all_marketplaces.py", "TOOLS_UTILITIES", "scripts", 1, "Run all marketplaces", "Move", "MEDIUM", "Root file"],
    ["scan_python_inventory.py", "TOOLS_UTILITIES/analyzers/scan_python_inventory.py", "TOOLS_UTILITIES", "analyzers", 1, "Scan Python inventory", "Move", "LOW", "Root file"],
    ["upwork_uploader.py", "TOOLS_UTILITIES/uploaders/upwork_uploader.py", "TOOLS_UTILITIES", "uploaders", 1, "Upwork uploader", "Move", "MEDIUM", "Root file"],
    ["verify_before_delete.py", "TOOLS_UTILITIES/scripts/verify_before_delete.py", "TOOLS_UTILITIES", "scripts", 1, "Verify before delete", "Move", "LOW", "Root file"],
    
    # =================================================================
    # SECTION 8: ROOT-LEVEL MARKDOWN DOCUMENTS (31 files)
    # =================================================================
    ["AUTOMATION_GUIDE.md", "DOCUMENTATION/guides/AUTOMATION_GUIDE.md", "DOCUMENTATION", "guides", 1, "Automation guide", "Move", "MEDIUM", "Root file"],
    ["COMMERCIAL_ANALYSIS.md", "DOCUMENTATION/reports/COMMERCIAL_ANALYSIS.md", "DOCUMENTATION", "reports", 1, "Commercial analysis", "Move", "MEDIUM", "Root file"],
    ["COMPLETE_ANALYSIS_SUMMARY.md", "DOCUMENTATION/guides/COMPLETE_ANALYSIS_SUMMARY.md", "DOCUMENTATION", "guides", 1, "Complete analysis summary", "Move", "LOW", "Root file"],
    ["COMPLETE_INDEX.md", "DOCUMENTATION/guides/COMPLETE_INDEX.md", "DOCUMENTATION", "guides", 1, "Complete index", "Move", "MEDIUM", "Root file"],
    ["COMPLETE_MARKETPLACE_INDEX.md", "DOCUMENTATION/guides/COMPLETE_MARKETPLACE_INDEX.md", "DOCUMENTATION", "guides", 1, "Complete marketplace index", "Move", "MEDIUM", "Root file"],
    ["COMPREHENSIVE_CONTENT_SCAN_RESULTS.md", "DOCUMENTATION/reports/COMPREHENSIVE_CONTENT_SCAN_RESULTS.md", "DOCUMENTATION", "reports", 1, "Comprehensive content scan results", "Move", "LOW", "Root file"],
    ["COMPREHENSIVE_SCAN_SUMMARY.md", "DOCUMENTATION/reports/COMPREHENSIVE_SCAN_SUMMARY.md", "DOCUMENTATION", "reports", 1, "Comprehensive scan summary", "Move", "LOW", "Root file"],
    ["CONTENT_SCAN_SUMMARY.md", "DOCUMENTATION/reports/CONTENT_SCAN_SUMMARY.md", "DOCUMENTATION", "reports", 1, "Content scan summary", "Move", "LOW", "Root file"],
    ["DEEP_DIVE_ANALYSIS.md", "DOCUMENTATION/reports/DEEP_DIVE_ANALYSIS.md", "DOCUMENTATION", "reports", 1, "Deep dive analysis", "Move", "MEDIUM", "Root file"],
    ["EMPIRE_OVERVIEW.md", "DOCUMENTATION/guides/EMPIRE_OVERVIEW.md", "DOCUMENTATION", "guides", 1, "Empire overview", "Move", "MEDIUM", "Root file"],
    ["EMPIRE_VERSIONS_ANALYSIS.md", "DOCUMENTATION/reports/EMPIRE_VERSIONS_ANALYSIS.md", "DOCUMENTATION", "reports", 1, "Empire versions analysis", "Move", "LOW", "Root file"],
    ["HOME_COMPARISON_REPORT.md", "DOCUMENTATION/reports/HOME_COMPARISON_REPORT.md", "DOCUMENTATION", "reports", 1, "Home comparison report", "Move", "MEDIUM", "Root file"],
    ["HOME_COMPARISON_REPORT_TIER_A.md", "DOCUMENTATION/reports/HOME_COMPARISON_REPORT_TIER_A.md", "DOCUMENTATION", "reports", 1, "Home comparison tier A", "Move", "LOW", "Root file"],
    ["HOME_COMPARISON_REPORT_TIER_B.md", "DOCUMENTATION/reports/HOME_COMPARISON_REPORT_TIER_B.md", "DOCUMENTATION", "reports", 1, "Home comparison tier B", "Move", "LOW", "Root file"],
    ["ITEMS_TXT_DEEP_ANALYSIS.md", "DOCUMENTATION/reports/ITEMS_TXT_DEEP_ANALYSIS.md", "DOCUMENTATION", "reports", 1, "Items.txt deep analysis", "Move", "LOW", "Root file"],
    ["MARKETPLACE_IMPROVEMENTS_ROADMAP.md", "DOCUMENTATION/guides/MARKETPLACE_IMPROVEMENTS_ROADMAP.md", "DOCUMENTATION", "guides", 1, "Marketplace improvements roadmap", "Move", "MEDIUM", "Root file"],
    ["MARKETPLACE_IMPROVEMENTS_v2.md", "DOCUMENTATION/guides/MARKETPLACE_IMPROVEMENTS_v2.md", "DOCUMENTATION", "guides", 1, "Marketplace improvements v2", "Move", "LOW", "Root file"],
    ["MARKETPLACE_IMPROVEMENTS_v3.md", "DOCUMENTATION/guides/MARKETPLACE_IMPROVEMENTS_v3.md", "DOCUMENTATION", "guides", 1, "Marketplace improvements v3", "Move", "LOW", "Root file"],
    ["MARKETPLACE_IMPROVEMENTS_v4.md", "DOCUMENTATION/guides/MARKETPLACE_IMPROVEMENTS_v4.md", "DOCUMENTATION", "guides", 1, "Marketplace improvements v4", "Move", "LOW", "Root file"],
    ["MARKETPLACE_SCRIPTS_README.md", "DOCUMENTATION/guides/MARKETPLACE_SCRIPTS_README.md", "DOCUMENTATION", "guides", 1, "Marketplace scripts README", "Move", "MEDIUM", "Root file"],
    ["MARKETPLACE_SUMMARY.md", "DOCUMENTATION/guides/MARKETPLACE_SUMMARY.md", "DOCUMENTATION", "guides", 1, "Marketplace summary", "Move", "MEDIUM", "Root file"],
    ["MASTER_INDEX.md", "DOCUMENTATION/guides/MASTER_INDEX.md", "DOCUMENTATION", "guides", 1, "Master index", "Move", "MEDIUM", "Root file"],
    ["MERGE_REPORT.md", "DOCUMENTATION/reports/MERGE_REPORT.md", "DOCUMENTATION", "reports", 1, "Merge report", "Move", "LOW", "Root file"],
    ["MISSED_PRODUCTS_ANALYSIS.md", "DOCUMENTATION/reports/MISSED_PRODUCTS_ANALYSIS.md", "DOCUMENTATION", "reports", 1, "Missed products analysis", "Move", "MEDIUM", "Root file"],
    ["MONETIZATION_PLAN.md", "DOCUMENTATION/guides/MONETIZATION_PLAN.md", "DOCUMENTATION", "guides", 1, "Monetization plan", "Move", "MEDIUM", "Root file"],
    ["QUICK_START.md", "DOCUMENTATION/guides/QUICK_START.md", "DOCUMENTATION", "guides", 1, "Quick start guide", "Move", "MEDIUM", "Root file"],
    ["README.md", "DOCUMENTATION/guides/README.md", "DOCUMENTATION", "guides", 1, "Main README", "Move", "HIGH", "Root file"],
    ["REORGANIZATION_PREVIEW.md", "DOCUMENTATION/reports/REORGANIZATION_PREVIEW.md", "DOCUMENTATION", "reports", 1, "Reorganization preview", "Move", "MEDIUM", "Root file"],
    ["SEO_OPTIMIZATION_COMPLETE_GUIDE.md", "DOCUMENTATION/guides/SEO_OPTIMIZATION_COMPLETE_GUIDE.md", "DOCUMENTATION", "guides", 1, "SEO optimization complete guide", "Move", "MEDIUM", "Root file"],
    ["VERIFICATION_REPORT.md", "DOCUMENTATION/reports/VERIFICATION_REPORT.md", "DOCUMENTATION", "reports", 1, "Verification report", "Move", "LOW", "Root file"],
    ["YOUR_SCRIPTS_REPORT.md", "DOCUMENTATION/reports/YOUR_SCRIPTS_REPORT.md", "DOCUMENTATION", "reports", 1, "Your scripts report", "Move", "LOW", "Root file"],
    
    # =================================================================
    # SECTION 9: ROOT-LEVEL CSV DATA FILES (21 files)
    # =================================================================
    ["COMPREHENSIVE_CONTENT_SCAN.csv", "DOCUMENTATION/reports/COMPREHENSIVE_CONTENT_SCAN.csv", "DOCUMENTATION", "reports", 1, "Comprehensive content scan", "Move", "LOW", "Root file"],
    ["COMPREHENSIVE_SCAN_RESULTS.csv", "DOCUMENTATION/reports/COMPREHENSIVE_SCAN_RESULTS.csv", "DOCUMENTATION", "reports", 1, "Comprehensive scan results", "Move", "LOW", "Root file"],
    ["COPIED_FILES_INDEX.csv", "DOCUMENTATION/reports/COPIED_FILES_INDEX.csv", "DOCUMENTATION", "reports", 1, "Copied files index", "Move", "LOW", "Root file"],
    ["DISCOVERED_CONTENT.csv", "DOCUMENTATION/reports/DISCOVERED_CONTENT.csv", "DOCUMENTATION", "reports", 1, "Discovered content", "Move", "LOW", "Root file"],
    ["MISSED_SCRIPTS.csv", "DOCUMENTATION/reports/MISSED_SCRIPTS.csv", "DOCUMENTATION", "reports", 1, "Missed scripts", "Move", "LOW", "Root file"],
    ["PRODUCT_CATALOG.csv", "DOCUMENTATION/reports/PRODUCT_CATALOG.csv", "DOCUMENTATION", "reports", 1, "Product catalog", "Move", "MEDIUM", "Root file"],
    ["REORGANIZATION_PREVIEW.csv", "DOCUMENTATION/reports/REORGANIZATION_PREVIEW.csv", "DOCUMENTATION", "reports", 1, "Reorganization preview", "Move", "MEDIUM", "Root file"],
    ["SCRIPT_ANALYSIS_REPORT.csv", "DOCUMENTATION/reports/SCRIPT_ANALYSIS_REPORT.csv", "DOCUMENTATION", "reports", 1, "Script analysis report", "Move", "LOW", "Root file"],
    ["TOP_MARKETABLE_SCRIPTS.csv", "DOCUMENTATION/reports/TOP_MARKETABLE_SCRIPTS.csv", "DOCUMENTATION", "reports", 1, "Top marketable scripts", "Move", "MEDIUM", "Root file"],
    ["YOUR_PYTHON_SCRIPTS.csv", "DOCUMENTATION/reports/YOUR_PYTHON_SCRIPTS.csv", "DOCUMENTATION", "reports", 1, "Your Python scripts", "Move", "MEDIUM", "Root file"],
    ["all-directories-inventory.csv", "DOCUMENTATION/reports/all-directories-inventory.csv", "DOCUMENTATION", "reports", 1, "All directories inventory", "Move", "LOW", "Root file"],
    ["all-files-inventory.csv", "DOCUMENTATION/reports/all-files-inventory.csv", "DOCUMENTATION", "reports", 1, "All files inventory", "Move", "LOW", "Root file"],
    ["jupyter-notebooks-inventory.csv", "DOCUMENTATION/reports/jupyter-notebooks-inventory.csv", "DOCUMENTATION", "reports", 1, "Jupyter notebooks inventory", "Move", "LOW", "Root file"],
    ["marketplace_inventory.csv", "DOCUMENTATION/reports/marketplace_inventory.csv", "DOCUMENTATION", "reports", 1, "Marketplace inventory", "Move", "MEDIUM", "Root file"],
    ["marketplace_inventory_CLEANED.csv", "DOCUMENTATION/reports/marketplace_inventory_CLEANED.csv", "DOCUMENTATION", "reports", 1, "Marketplace inventory cleaned", "Move", "LOW", "Root file"],
    ["marketplace_inventory_REMOVED.csv", "DOCUMENTATION/reports/marketplace_inventory_REMOVED.csv", "DOCUMENTATION", "reports", 1, "Marketplace inventory removed", "Move", "LOW", "Root file"],
    ["projects.csv", "DOCUMENTATION/reports/projects.csv", "DOCUMENTATION", "reports", 1, "Projects list", "Move", "LOW", "Root file"],
    ["pyfiles.csv", "DOCUMENTATION/reports/pyfiles.csv", "DOCUMENTATION", "reports", 1, "Python files list", "Move", "LOW", "Root file"],
    ["pyfiles_merged.csv", "DOCUMENTATION/reports/pyfiles_merged.csv", "DOCUMENTATION", "reports", 1, "Python files merged", "Move", "LOW", "Root file"],
    ["python-portfolio-inventory.csv", "DOCUMENTATION/reports/python-portfolio-inventory.csv", "DOCUMENTATION", "reports", 1, "Python portfolio inventory", "Move", "MEDIUM", "Root file"],
    ["python-source-files.csv", "DOCUMENTATION/reports/python-source-files.csv", "DOCUMENTATION", "reports", 1, "Python source files", "Move", "LOW", "Root file"],
    
    # =================================================================
    # SECTION 10: ROOT-LEVEL HTML FILES (3 files)
    # =================================================================
    ["COMPREHENSIVE_MARKETPLACE_GUIDE.html", "DOCUMENTATION/guides/COMPREHENSIVE_MARKETPLACE_GUIDE.html", "DOCUMENTATION", "guides", 1, "Comprehensive marketplace guide", "Move", "LOW", "Root file"],
    ["COMPREHENSIVE_MARKETPLACE_GUIDE_v2.html", "DOCUMENTATION/guides/COMPREHENSIVE_MARKETPLACE_GUIDE_v2.html", "DOCUMENTATION", "guides", 1, "Comprehensive marketplace guide v2", "Move", "LOW", "Root file"],
    ["MARKETPLACE_DEVELOPER_HANDBOOK.html", "DOCUMENTATION/guides/MARKETPLACE_DEVELOPER_HANDBOOK.html", "DOCUMENTATION", "guides", 1, "Marketplace developer handbook", "Move", "MEDIUM", "Root file"],
    
    # =================================================================
    # SECTION 11: ROOT-LEVEL MISC FILES (4 files)
    # =================================================================
    [".DS_Store", "DELETE", "N/A", "N/A", 1, "macOS system file", "Delete", "LOW", "Root file"],
    [".gitignore", "TOOLS_UTILITIES/config/.gitignore", "TOOLS_UTILITIES", "config", 1, "Git ignore file", "Move", "LOW", "Root file"],
    ["items.txt", "DOCUMENTATION/guides/items.txt", "DOCUMENTATION", "guides", 1, "Items brainstorm list", "Move", "MEDIUM", "Root file"],
    ["run_build.sh", "TOOLS_UTILITIES/scripts/run_build.sh", "TOOLS_UTILITIES", "scripts", 1, "Run build script", "Move", "LOW", "Root file"],
]


def create_complete_csv():
    """Create the complete reorganization CSV."""
    
    print("="*70)
    print("📋 CREATING COMPLETE REORGANIZATION CSV")
    print("="*70)
    
    # Write CSV
    with open(CSV_OUTPUT, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        
        # Header
        writer.writerow([
            "OLD_LOCATION",
            "NEW_LOCATION",
            "MAIN_CATEGORY",
            "SUBCATEGORY",
            "FILE_COUNT",
            "DESCRIPTION",
            "ACTION_REQUIRED",
            "PRIORITY",
            "NOTES"
        ])
        
        # Data rows
        for row in MAPPING_DATA:
            writer.writerow(row)
    
    print(f"\n✅ CSV created: {CSV_OUTPUT}")
    print(f"📊 Total rows: {len(MAPPING_DATA)}")
    
    # Print summary by section
    print(f"\n📊 Summary by Section:")
    sections = {
        "Original 8 Categories": 8,
        "Marketplace Systems (5)": 5,
        "SEO Listings": 1,
        "Documentation": 1,
        "New Content (9 categories)": 9,
        "Missing Directories (15)": 15,
        "Root Python Scripts (29)": 29,
        "Root Markdown Docs (31)": 31,
        "Root CSV Files (21)": 21,
        "Root HTML Files (3)": 3,
        "Root Misc Files (4)": 4,
    }
    
    for section, count in sections.items():
        print(f"   {section}: {count} items")
    
    # Print summary by priority
    print(f"\n📊 Summary by Priority:")
    priority_counts = {}
    for row in MAPPING_DATA:
        priority = row[7]
        priority_counts[priority] = priority_counts.get(priority, 0) + 1
    
    for priority in ["HIGH", "MEDIUM", "LOW"]:
        count = priority_counts.get(priority, 0)
        print(f"   {priority}: {count} items")
    
    # Print summary by action
    print(f"\n📊 Summary by Action:")
    action_counts = {}
    for row in MAPPING_DATA:
        action = row[6]
        action_counts[action] = action_counts.get(action, 0) + 1
    
    for action, count in sorted(action_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"   {action}: {count} items")
    
    # Calculate totals
    total_files = sum(int(row[4]) if isinstance(row[4], str) and row[4].isdigit() else (row[4] if isinstance(row[4], int) else 0) for row in MAPPING_DATA)
    print(f"\n💾 Total files to reorganize: {total_files:,}")
    
    print(f"\n📁 Opening CSV...")
    
    # Open the CSV
    import subprocess
    subprocess.run(["open", str(CSV_OUTPUT)])
    
    print("="*70)


if __name__ == "__main__":
    create_complete_csv()
