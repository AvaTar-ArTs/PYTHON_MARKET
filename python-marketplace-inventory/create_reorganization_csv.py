#!/usr/bin/env python3
"""
REORGANIZATION PREVIEW - CSV FORMAT
=====================================
Creates a comprehensive CSV showing current vs proposed structure.
"""

import csv
from pathlib import Path
from datetime import datetime

MASTER_DIR = Path("/Users/steven/PYTHON_MARKETPLACE_MASTER")
CSV_OUTPUT = MASTER_DIR / "REORGANIZATION_PREVIEW.csv"

# Proposed structure with mappings
REORGANIZATION_DATA = [
    # Current Location, New Location, Category, Subcategory, Files, Description, Action, Priority
    ["01_AI_LLM_TOOLS", "01_AI_ML_PRODUCTS/ai_agents", "01_AI_ML_PRODUCTS", "ai_agents", 745, "AI Agent Frameworks & Tools", "Move & Reorganize", "HIGH"],
    ["01_AI_LLM_TOOLS (LLM content)", "01_AI_ML_PRODUCTS/llm_tools", "01_AI_ML_PRODUCTS", "llm_tools", "TBD", "LLM Integration & Orchestration", "Move & Reorganize", "HIGH"],
    ["01_AI_LLM_TOOLS (content gen)", "01_AI_ML_PRODUCTS/content_generation", "01_AI_ML_PRODUCTS", "content_generation", "TBD", "AI Content Generation", "Move & Reorganize", "HIGH"],
    ["01_AI_LLM_TOOLS (voice)", "01_AI_ML_PRODUCTS/voice_speech", "01_AI_ML_PRODUCTS", "voice_speech", "TBD", "Voice & Speech Processing", "Move & Reorganize", "HIGH"],
    ["01_AI_LLM_TOOLS (fine-tuning)", "01_AI_ML_PRODUCTS/fine_tuning", "01_AI_ML_PRODUCTS", "fine_tuning", "TBD", "Model Fine-Tuning Tools", "Move & Reorganize", "HIGH"],
    ["NEW_CONTENT/NFT_TOOLS (AI)", "01_AI_ML_PRODUCTS/nft_crypto_ai", "01_AI_ML_PRODUCTS", "nft_crypto_ai", "TBD", "AI for NFT/Crypto", "Move & Reorganize", "MEDIUM"],
    
    ["02_AUTOMATION_BOTS", "02_AUTOMATION_PRODUCTS/social_media_automation", "02_AUTOMATION_PRODUCTS", "social_media_automation", 295, "Social Media Bots & Tools", "Move & Reorganize", "HIGH"],
    ["02_AUTOMATION_BOTS (scrapers)", "02_AUTOMATION_PRODUCTS/web_scraping", "02_AUTOMATION_PRODUCTS", "web_scraping", "TBD", "Web Scrapers & Data Extractors", "Move & Reorganize", "HIGH"],
    ["02_AUTOMATION_BOTS (workflows)", "02_AUTOMATION_PRODUCTS/workflow_automation", "02_AUTOMATION_PRODUCTS", "workflow_automation", "TBD", "Workflow & Process Automation", "Move & Reorganize", "HIGH"],
    ["NEW_CONTENT/MARKETING_TOOLS", "02_AUTOMATION_PRODUCTS/marketing_suite", "02_AUTOMATION_PRODUCTS", "marketing_suite", 2, "Marketing Automation Suite", "Move & Reorganize", "HIGH"],
    
    ["03_MEDIA_PROCESSING (audio)", "03_MEDIA_PRODUCTS/audio_tools", "03_MEDIA_PRODUCTS", "audio_tools", "TBD", "Audio Processing & Generation", "Move & Reorganize", "HIGH"],
    ["03_MEDIA_PROCESSING (video)", "03_MEDIA_PRODUCTS/video_tools", "03_MEDIA_PRODUCTS", "video_tools", "TBD", "Video Editing & Processing", "Move & Reorganize", "HIGH"],
    ["03_MEDIA_PROCESSING (image)", "03_MEDIA_PRODUCTS/image_tools", "03_MEDIA_PRODUCTS", "image_tools", 302, "Image Processing & Upscaling", "Move & Reorganize", "HIGH"],
    ["03_MEDIA_PROCESSING (gallery)", "03_MEDIA_PRODUCTS/gallery_systems", "03_MEDIA_PRODUCTS", "gallery_systems", "TBD", "Gallery Generators & Managers", "Move & Reorganize", "HIGH"],
    ["NEW_CONTENT/MUSIC_AUDIO", "03_MEDIA_PRODUCTS/music_audio_gen", "03_MEDIA_PRODUCTS", "music_audio_gen", 2, "Music & Audio Generation", "Move & Reorganize", "MEDIUM"],
    
    ["08_UTILITIES_SCRIPTS (CLI)", "04_DEVELOPER_TOOLS/cli_tools", "04_DEVELOPER_TOOLS", "cli_tools", "TBD", "Command Line Tools", "Move & Reorganize", "MEDIUM"],
    ["08_UTILITIES_SCRIPTS (shell)", "04_DEVELOPER_TOOLS/shell_scripts", "04_DEVELOPER_TOOLS", "shell_scripts", 103, "Shell Script Collection", "Move & Reorganize", "MEDIUM"],
    ["08_UTILITIES_SCRIPTS (DB)", "04_DEVELOPER_TOOLS/database_tools", "04_DEVELOPER_TOOLS", "database_tools", "TBD", "Database & Schema Tools", "Move & Reorganize", "MEDIUM"],
    ["08_UTILITIES_SCRIPTS (API)", "04_DEVELOPER_TOOLS/api_tools", "04_DEVELOPER_TOOLS", "api_tools", "TBD", "API Development & Integration", "Move & Reorganize", "MEDIUM"],
    ["08_UTILITIES_SCRIPTS (testing)", "04_DEVELOPER_TOOLS/testing_tools", "04_DEVELOPER_TOOLS", "testing_tools", "TBD", "Testing & Quality Assurance", "Move & Reorganize", "MEDIUM"],
    ["NEW_CONTENT/DATABASE_SCHEMAS", "04_DEVELOPER_TOOLS/db_schemas", "04_DEVELOPER_TOOLS", "db_schemas", 2, "Database Schema Tools", "Move & Reorganize", "MEDIUM"],
    
    ["05_WEB_DEVELOPMENT", "05_WEB_PRODUCTS/web_apps", "05_WEB_PRODUCTS", "web_apps", 401, "Complete Web Applications", "Move & Reorganize", "HIGH"],
    ["05_WEB_DEVELOPMENT (APIs)", "05_WEB_PRODUCTS/api_services", "05_WEB_PRODUCTS", "api_services", "TBD", "API Services & Backends", "Move & Reorganize", "HIGH"],
    ["05_WEB_DEVELOPMENT (templates)", "05_WEB_PRODUCTS/templates", "05_WEB_PRODUCTS", "templates", "TBD", "Website Templates & Generators", "Move & Reorganize", "MEDIUM"],
    ["05_WEB_DEVELOPMENT (ecommerce)", "05_WEB_PRODUCTS/ecommerce", "05_WEB_PRODUCTS", "ecommerce", "TBD", "E-commerce Solutions", "Move & Reorganize", "MEDIUM"],
    
    ["06_DATA_ANALYSIS", "06_DATA_PRODUCTS/analysis_tools", "06_DATA_PRODUCTS", "analysis_tools", 159, "Data Analysis Scripts", "Move & Reorganize", "HIGH"],
    ["06_DATA_ANALYSIS (CSV)", "06_DATA_PRODUCTS/csv_tools", "06_DATA_PRODUCTS", "csv_tools", "TBD", "CSV Processing Tools", "Move & Reorganize", "HIGH"],
    ["06_DATA_ANALYSIS (viz)", "06_DATA_PRODUCTS/visualization", "06_DATA_PRODUCTS", "visualization", "TBD", "Data Visualization", "Move & Reorganize", "MEDIUM"],
    ["06_DATA_ANALYSIS (BI)", "06_DATA_PRODUCTS/business_intelligence", "06_DATA_PRODUCTS", "business_intelligence", "TBD", "BI & Analytics", "Move & Reorganize", "MEDIUM"],
    
    ["07_MARKETING_SEO", "07_MARKETING_SEO_PRODUCTS/seo_tools", "07_MARKETING_SEO_PRODUCTS", "seo_tools", 79, "SEO Optimization Tools", "Move & Reorganize", "HIGH"],
    ["07_MARKETING_SEO (content)", "07_MARKETING_SEO_PRODUCTS/content_marketing", "07_MARKETING_SEO_PRODUCTS", "content_marketing", "TBD", "Content Marketing Tools", "Move & Reorganize", "HIGH"],
    ["07_MARKETING_SEO (analytics)", "07_MARKETING_SEO_PRODUCTS/analytics", "07_MARKETING_SEO_PRODUCTS", "analytics", "TBD", "Marketing Analytics", "Move & Reorganize", "MEDIUM"],
    ["07_MARKETING_SEO (prompts)", "07_MARKETING_SEO_PRODUCTS/prompt_engineering", "07_MARKETING_SEO_PRODUCTS", "prompt_engineering", "TBD", "Prompt Libraries & Tools", "Move & Reorganize", "MEDIUM"],
    ["NEW_CONTENT/IMAGE_PROMPTS", "07_MARKETING_SEO_PRODUCTS/image_prompts", "07_MARKETING_SEO_PRODUCTS", "image_prompts", 2, "Image Generation Prompts", "Move & Reorganize", "MEDIUM"],
    
    ["NEW_CONTENT/3D_MODELS", "08_3D_GAME_PRODUCTS/3d_tools", "08_3D_GAME_PRODUCTS", "3d_tools", 4, "3D Model Generation & Tools", "Move & Reorganize", "MEDIUM"],
    ["NEW_CONTENT/GAME_ASSETS", "08_3D_GAME_PRODUCTS/game_assets", "08_3D_GAME_PRODUCTS", "game_assets", 3, "Game Asset Tools & Generators", "Move & Reorganize", "MEDIUM"],
    ["NEW_CONTENT/GAME_ASSETS (dev)", "08_3D_GAME_PRODUCTS/game_dev", "08_3D_GAME_PRODUCTS", "game_dev", "TBD", "Game Development Utilities", "Move & Reorganize", "LOW"],
    
    ["04_BUSINESS_TOOLS", "09_BUSINESS_PRODUCTS/crm_tools", "09_BUSINESS_PRODUCTS", "crm_tools", 60, "CRM & Customer Management", "Move & Reorganize", "HIGH"],
    ["04_BUSINESS_TOOLS (productivity)", "09_BUSINESS_PRODUCTS/productivity", "09_BUSINESS_PRODUCTS", "productivity", "TBD", "Productivity & Organization", "Move & Reorganize", "MEDIUM"],
    ["04_BUSINESS_TOOLS (files)", "09_BUSINESS_PRODUCTS/file_management", "09_BUSINESS_PRODUCTS", "file_management", "TBD", "File Management Tools", "Move & Reorganize", "MEDIUM"],
    ["04_BUSINESS_TOOLS (security)", "09_BUSINESS_PRODUCTS/security", "09_BUSINESS_PRODUCTS", "security", "TBD", "Security & Privacy Tools", "Move & Reorganize", "MEDIUM"],
    
    ["NEW_CONTENT/NFT_TOOLS", "10_NFT_CRYPTO_PRODUCTS/nft_tools", "10_NFT_CRYPTO_PRODUCTS", "nft_tools", 3, "NFT Generation & Management", "Move & Reorganize", "MEDIUM"],
    ["NEW_CONTENT/CRYPTO_TOOLS", "10_NFT_CRYPTO_PRODUCTS/crypto_tools", "10_NFT_CRYPTO_PRODUCTS", "crypto_tools", 2, "Cryptocurrency Tools", "Move & Reorganize", "MEDIUM"],
    ["NEW_CONTENT/NFT_TOOLS (blockchain)", "10_NFT_CRYPTO_PRODUCTS/blockchain", "10_NFT_CRYPTO_PRODUCTS", "blockchain", "TBD", "Blockchain Utilities", "Move & Reorganize", "LOW"],
    
    ["GUMROAD", "MARKETPLACE_LISTINGS/gumroad", "MARKETPLACE_LISTINGS", "gumroad", 5, "Gumroad Product Listings", "Move & Consolidate", "HIGH"],
    ["UPWORK", "MARKETPLACE_LISTINGS/upwork", "MARKETPLACE_LISTINGS", "upwork", 5, "Upwork Project Catalog", "Move & Consolidate", "HIGH"],
    ["FIVERR", "MARKETPLACE_LISTINGS/fiverr", "MARKETPLACE_LISTINGS", "fiverr", 5, "Fiverr Gig Listings", "Move & Consolidate", "HIGH"],
    ["CODESTER", "MARKETPLACE_LISTINGS/codester", "MARKETPLACE_LISTINGS", "codester", 5, "Codester Item Listings", "Move & Consolidate", "HIGH"],
    ["SELLFY", "MARKETPLACE_LISTINGS/sellfy", "MARKETPLACE_LISTINGS", "sellfy", 5, "Sellfy Product Listings", "Move & Consolidate", "HIGH"],
    
    ["SEO_OPTIMIZED_LISTINGS (Fiverr)", "SEO_OPTIMIZED_LISTINGS/fiverr_seo", "SEO_OPTIMIZED_LISTINGS", "fiverr_seo", "TBD", "Fiverr SEO Optimized", "Move & Consolidate", "HIGH"],
    ["SEO_OPTIMIZED_LISTINGS (Gumroad)", "SEO_OPTIMIZED_LISTINGS/gumroad_seo", "SEO_OPTIMIZED_LISTINGS", "gumroad_seo", "TBD", "Gumroad SEO Optimized", "Move & Consolidate", "HIGH"],
    ["SEO_OPTIMIZED_LISTINGS (Upwork)", "SEO_OPTIMIZED_LISTINGS/upwork_seo", "SEO_OPTIMIZED_LISTINGS", "upwork_seo", "TBD", "Upwork SEO Optimized", "Move & Consolidate", "HIGH"],
    
    ["DOCUMENTATION", "DOCUMENTATION/guides", "DOCUMENTATION", "guides", "TBD", "User Guides & Tutorials", "Move & Organize", "MEDIUM"],
    ["DOCUMENTATION (reports)", "DOCUMENTATION/reports", "DOCUMENTATION", "reports", 13, "Analysis Reports", "Move & Organize", "MEDIUM"],
    ["DOCUMENTATION (strategies)", "DOCUMENTATION/strategies", "DOCUMENTATION", "strategies", "TBD", "Business Strategies", "Move & Organize", "MEDIUM"],
    
    ["AUTOMATED_LISTING_UPLOADER.py", "TOOLS_UTILITIES/uploaders", "TOOLS_UTILITIES", "uploaders", 1, "Marketplace Uploaders", "Move & Organize", "MEDIUM"],
    ["advanced_seo_listings.py", "TOOLS_UTILITIES/generators", "TOOLS_UTILITIES", "generators", 1, "Content Generators", "Move & Organize", "MEDIUM"],
    ["analyze_empire_versions.py", "TOOLS_UTILITIES/analyzers", "TOOLS_UTILITIES", "analyzers", 1, "Content Analyzers", "Move & Organize", "LOW"],
    ["compare_master_vs_home.py", "TOOLS_UTILITIES/analyzers", "TOOLS_UTILITIES", "analyzers", 1, "Comparison Analyzers", "Move & Organize", "LOW"],
    ["verify_before_delete.py", "TOOLS_UTILITIES/scripts", "TOOLS_UTILITIES", "scripts", 1, "Utility Scripts", "Move & Organize", "LOW"],
    ["master_merge.py", "TOOLS_UTILITIES/scripts", "TOOLS_UTILITIES", "scripts", 1, "Merge Scripts", "Move & Organize", "LOW"],
]

def create_csv():
    """Create reorganization preview CSV."""
    
    print("="*70)
    print("📋 CREATING REORGANIZATION PREVIEW CSV")
    print("="*70)
    
    # Write CSV
    with open(CSV_OUTPUT, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        
        # Header
        writer.writerow([
            "Current Location",
            "New Location",
            "Main Category",
            "Subcategory",
            "File Count",
            "Description",
            "Action Required",
            "Priority"
        ])
        
        # Data rows
        for row in REORGANIZATION_DATA:
            writer.writerow(row)
    
    print(f"\n✅ CSV created: {CSV_OUTPUT}")
    print(f"📊 Total rows: {len(REORGANIZATION_DATA)}")
    
    # Print summary
    print(f"\n📊 Summary by Priority:")
    priority_counts = {}
    for row in REORGANIZATION_DATA:
        priority = row[7]
        priority_counts[priority] = priority_counts.get(priority, 0) + 1
    
    for priority in ["HIGH", "MEDIUM", "LOW"]:
        count = priority_counts.get(priority, 0)
        print(f"   {priority}: {count} items")
    
    print(f"\n📊 Summary by Category:")
    cat_counts = {}
    for row in REORGANIZATION_DATA:
        cat = row[2]
        cat_counts[cat] = cat_counts.get(cat, 0) + 1
    
    for cat, count in sorted(cat_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"   {cat}: {count} items")
    
    print(f"\n📁 Opening CSV...")
    
    # Open the CSV
    import subprocess
    subprocess.run(["open", str(CSV_OUTPUT)])
    
    print("="*70)

if __name__ == "__main__":
    create_csv()
