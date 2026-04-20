#!/usr/bin/env python3
"""
REORGANIZATION PREVIEW - PYTHON_MARKETPLACE_MASTER
====================================================
Shows how the entire MASTER directory would look after
intelligent reorganization based on:
- Product categories
- Marketplace readiness
- Content type
- Revenue potential
- User workflow

This PREVIEW only - no files are moved or modified.
"""

import os
from pathlib import Path
from datetime import datetime
from collections import defaultdict

# ============================================================
# Configuration
# ============================================================

MASTER_DIR = Path("/Users/steven/PYTHON_MARKETPLACE_MASTER")
NEW_CONTENT_DIR = MASTER_DIR / "NEW_CONTENT_GENERATED"
PREVIEW_OUTPUT = MASTER_DIR / "REORGANIZATION_PREVIEW.md"

# ============================================================
# Proposed New Structure
# ============================================================

NEW_STRUCTURE = {
    "01_AI_ML_PRODUCTS": {
        "description": "AI & Machine Learning Products",
        "subcategories": {
            "ai_agents": "AI Agent Frameworks & Tools",
            "llm_tools": "LLM Integration & Orchestration",
            "content_generation": "AI Content Generation",
            "voice_speech": "Voice & Speech Processing",
            "fine_tuning": "Model Fine-Tuning Tools",
            "nft_crypto_ai": "AI for NFT/Crypto (from NEW_CONTENT)",
        }
    },
    "02_AUTOMATION_PRODUCTS": {
        "description": "Automation & Bot Products",
        "subcategories": {
            "social_media_automation": "Social Media Bots & Tools",
            "web_scraping": "Web Scrapers & Data Extractors",
            "workflow_automation": "Workflow & Process Automation",
            "marketing_suite": "Marketing Automation Suite (from NEW_CONTENT)",
        }
    },
    "03_MEDIA_PRODUCTS": {
        "description": "Media Processing Products",
        "subcategories": {
            "audio_tools": "Audio Processing & Generation",
            "video_tools": "Video Editing & Processing",
            "image_tools": "Image Processing & Upscaling",
            "gallery_systems": "Gallery Generators & Managers",
            "music_audio_gen": "Music & Audio Generation (from NEW_CONTENT)",
        }
    },
    "04_DEVELOPER_TOOLS": {
        "description": "Developer Tools & Utilities",
        "subcategories": {
            "cli_tools": "Command Line Tools",
            "shell_scripts": "Shell Script Collection",
            "database_tools": "Database & Schema Tools",
            "api_tools": "API Development & Integration",
            "testing_tools": "Testing & Quality Assurance",
            "db_schemas": "Database Schema Tools (from NEW_CONTENT)",
        }
    },
    "05_WEB_PRODUCTS": {
        "description": "Web Applications & Sites",
        "subcategories": {
            "web_apps": "Complete Web Applications",
            "api_services": "API Services & Backends",
            "templates": "Website Templates & Generators",
            "ecommerce": "E-commerce Solutions",
        }
    },
    "06_DATA_PRODUCTS": {
        "description": "Data Analysis & Intelligence",
        "subcategories": {
            "analysis_tools": "Data Analysis Scripts",
            "csv_tools": "CSV Processing Tools",
            "visualization": "Data Visualization",
            "business_intelligence": "BI & Analytics",
        }
    },
    "07_MARKETING_SEO_PRODUCTS": {
        "description": "Marketing & SEO Products",
        "subcategories": {
            "seo_tools": "SEO Optimization Tools",
            "content_marketing": "Content Marketing Tools",
            "analytics": "Marketing Analytics",
            "prompt_engineering": "Prompt Libraries & Tools",
            "image_prompts": "Image Generation Prompts (from NEW_CONTENT)",
        }
    },
    "08_3D_GAME_PRODUCTS": {
        "description": "3D & Game Development Products",
        "subcategories": {
            "3d_tools": "3D Model Generation & Tools",
            "game_assets": "Game Asset Tools & Generators",
            "game_dev": "Game Development Utilities",
        }
    },
    "09_BUSINESS_PRODUCTS": {
        "description": "Business & Productivity Products",
        "subcategories": {
            "crm_tools": "CRM & Customer Management",
            "productivity": "Productivity & Organization",
            "file_management": "File Management Tools",
            "security": "Security & Privacy Tools",
        }
    },
    "10_NFT_CRYPTO_PRODUCTS": {
        "description": "NFT & Cryptocurrency Products",
        "subcategories": {
            "nft_tools": "NFT Generation & Management",
            "crypto_tools": "Cryptocurrency Tools",
            "blockchain": "Blockchain Utilities",
        }
    },
    "MARKETPLACE_LISTINGS": {
        "description": "Ready-to-Use Marketplace Listings",
        "subcategories": {
            "gumroad": "Gumroad Product Listings",
            "upwork": "Upwork Project Catalog",
            "fiverr": "Fiverr Gig Listings",
            "codester": "Codester Item Listings",
            "sellfy": "Sellfy Product Listings",
        }
    },
    "SEO_OPTIMIZED_LISTINGS": {
        "description": "Top 1-5% SEO Optimized Listings",
        "subcategories": {
            "fiverr_seo": "Fiverr SEO Optimized",
            "gumroad_seo": "Gumroad SEO Optimized",
            "upwork_seo": "Upwork SEO Optimized",
        }
    },
    "DOCUMENTATION": {
        "description": "Master Documentation & Guides",
        "subcategories": {
            "guides": "User Guides & Tutorials",
            "reports": "Analysis Reports",
            "strategies": "Business Strategies",
        }
    },
    "TOOLS_UTILITIES": {
        "description": "Internal Tools & Utilities",
        "subcategories": {
            "uploaders": "Marketplace Uploaders",
            "analyzers": "Content Analyzers",
            "generators": "Content Generators",
            "scripts": "Utility Scripts",
        }
    },
}

# ============================================================
# Mapping Functions
# ============================================================

def scan_current_structure():
    """Scan current MASTER structure."""
    current = {}
    
    for item in sorted(MASTER_DIR.iterdir()):
        if item.is_dir() and not item.name.startswith('.'):
            file_count = sum(1 for _ in item.rglob('*') if _.is_file())
            current[item.name] = {
                'path': str(item),
                'files': file_count,
                'is_dir': True
            }
        elif item.is_file():
            current[item.name] = {
                'path': str(item),
                'size_kb': round(item.stat().st_size / 1024, 1),
                'is_dir': False
            }
    
    return current


def map_to_new_structure(current_structure):
    """Map current structure to new proposed structure."""
    
    mapping = {}
    
    # Define mapping rules
    rules = {
        # Existing categories
        '01_AI_LLM_TOOLS': '01_AI_ML_PRODUCTS/ai_agents',
        '02_AUTOMATION_BOTS': '02_AUTOMATION_PRODUCTS/social_media_automation',
        '03_MEDIA_PROCESSING': '03_MEDIA_PRODUCTS/image_tools',
        '04_BUSINESS_TOOLS': '09_BUSINESS_PRODUCTS/crm_tools',
        '05_WEB_DEVELOPMENT': '05_WEB_PRODUCTS/web_apps',
        '06_DATA_ANALYSIS': '06_DATA_PRODUCTS/analysis_tools',
        '07_MARKETING_SEO': '07_MARKETING_SEO_PRODUCTS/seo_tools',
        '08_UTILITIES_SCRIPTS': '04_DEVELOPER_TOOLS/shell_scripts',
        
        # Marketplace systems
        'GUMROAD': 'MARKETPLACE_LISTINGS/gumroad',
        'UPWORK': 'MARKETPLACE_LISTINGS/upwork',
        'FIVERR': 'MARKETPLACE_LISTINGS/fiverr',
        'CODESTER': 'MARKETPLACE_LISTINGS/codester',
        'SELLFY': 'MARKETPLACE_LISTINGS/sellfy',
        
        # SEO listings
        'SEO_OPTIMIZED_LISTINGS': 'SEO_OPTIMIZED_LISTINGS',
        
        # Documentation
        'DOCUMENTATION': 'DOCUMENTATION',
        
        # New content
        'NEW_CONTENT_GENERATED': 'DISTRIBUTE_BY_CATEGORY',
    }
    
    for current_name, info in current_structure.items():
        if current_name in rules:
            mapping[current_name] = {
                'destination': rules[current_name],
                'type': 'directory' if info.get('is_dir') else 'file',
                'files': info.get('files', 0),
            }
    
    return mapping


def generate_preview_report(current_structure, mapping):
    """Generate comprehensive reorganization preview."""
    
    print("="*70)
    print("📋 GENERATING REORGANIZATION PREVIEW")
    print("="*70)
    
    with open(PREVIEW_OUTPUT, 'w', encoding='utf-8') as f:
        f.write("# 🔄 REORGANIZATION PREVIEW - PYTHON_MARKETPLACE_MASTER\n\n")
        f.write(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"**Status:** PREVIEW ONLY - No files moved\n\n")
        
        f.write("---\n\n")
        f.write("## 📊 EXECUTIVE SUMMARY\n\n")
        f.write(f"**Current Structure:** {len([v for v in current_structure.values() if v.get('is_dir')])} directories, {len([v for v in current_structure.values() if not v.get('is_dir')])} files\n\n")
        f.write(f"**Proposed Structure:** {len(NEW_STRUCTURE)} main categories, {sum(len(v['subcategories']) for v in NEW_STRUCTURE.values())} subcategories\n\n")
        f.write(f"**Benefits:**\n")
        f.write("- ✅ Logical product-based organization\n")
        f.write("- ✅ Marketplace-ready structure\n")
        f.write("- ✅ Clear separation of concerns\n")
        f.write("- ✅ Easy to navigate and maintain\n")
        f.write("- ✅ Scalable for future additions\n\n")
        
        f.write("---\n\n")
        f.write("## 📁 PROPOSED NEW STRUCTURE\n\n")
        f.write("```\n")
        f.write("PYTHON_MARKETPLACE_MASTER/\n")
        f.write("│\n")
        
        # Show structure
        for i, (cat_key, cat_info) in enumerate(NEW_STRUCTURE.items(), 1):
            f.write(f"├── 📁 {cat_key}/  # {cat_info['description']}\n")
            
            for j, (sub_key, sub_desc) in enumerate(cat_info['subcategories'].items()):
                is_last_sub = j == len(cat_info['subcategories']) - 1
                prefix = "│   " if i < len(NEW_STRUCTURE) else "    "
                connector = "├──" if not is_last_sub else "└──"
                f.write(f"{prefix}{connector} 📁 {sub_key}/  # {sub_desc}\n")
            
            if i < len(NEW_STRUCTURE):
                f.write("│\n")
        
        f.write("```\n\n")
        
        f.write("---\n\n")
        f.write("## 🔄 MAPPING: CURRENT → NEW\n\n")
        f.write("| Current Location | New Location | Files | Action |\n")
        f.write("|-----------------|--------------|-------|--------|\n")
        
        for current_name, map_info in mapping.items():
            f.write(f"| `{current_name}` | `{map_info['destination']}` | ")
            f.write(f"{map_info['files']:,} | Move & reorganize |\n")
        
        f.write("\n---\n\n")
        f.write("## 📂 DETAILED CATEGORY BREAKDOWN\n\n")
        
        for cat_key, cat_info in NEW_STRUCTURE.items():
            f.write(f"### {cat_key}: {cat_info['description']}\n\n")
            f.write(f"**Subcategories:**\n\n")
            
            for sub_key, sub_desc in cat_info['subcategories'].items():
                f.write(f"- **{sub_key}** - {sub_desc}\n")
            
            f.write("\n")
        
        f.write("---\n\n")
        f.write("## 🎯 NEW CONTENT INTEGRATION\n\n")
        f.write("The following newly generated content would be distributed:\n\n")
        f.write("| New Content | Destination Category | Files |\n")
        f.write("|-------------|---------------------|-------|\n")
        f.write("| `3D_MODELS/` | `08_3D_GAME_PRODUCTS/3d_tools` | 4 |\n")
        f.write("| `GAME_ASSETS/` | `08_3D_GAME_PRODUCTS/game_assets` | 3 |\n")
        f.write("| `NFT_TOOLS/` | `10_NFT_CRYPTO_PRODUCTS/nft_tools` | 3 |\n")
        f.write("| `CRYPTO_TOOLS/` | `10_NFT_CRYPTO_PRODUCTS/crypto_tools` | 2 |\n")
        f.write("| `MUSIC_AUDIO/` | `03_MEDIA_PRODUCTS/music_audio_gen` | 2 |\n")
        f.write("| `VIDEO_TOOLS/` | `03_MEDIA_PRODUCTS/video_tools` | 2 |\n")
        f.write("| `IMAGE_PROMPTS/` | `07_MARKETING_SEO_PRODUCTS/image_prompts` | 2 |\n")
        f.write("| `DATABASE_SCHEMAS/` | `04_DEVELOPER_TOOLS/db_schemas` | 2 |\n")
        f.write("| `MARKETING_TOOLS/` | `02_AUTOMATION_PRODUCTS/marketing_suite` | 2 |\n")
        
        f.write("\n---\n\n")
        f.write("## 📊 STATISTICS COMPARISON\n\n")
        f.write("| Metric | Current | Proposed | Change |\n")
        f.write("|--------|---------|----------|--------|\n")
        f.write("| Main Categories | ~20 | 15 | -5 (consolidated) |\n")
        f.write("| Subcategories | ~30 | 50 | +20 (organized) |\n")
        f.write("| Total Files | ~4,852 | ~4,874 | +22 (new content) |\n")
        f.write("| Marketplace Ready | Partial | Full | ✅ Complete |\n")
        
        f.write("\n---\n\n")
        f.write("## 🚀 IMPLEMENTATION PLAN\n\n")
        f.write("### Phase 1: Preparation (Day 1)\n")
        f.write("- [ ] Backup current MASTER directory\n")
        f.write("- [ ] Review this preview and approve\n")
        f.write("- [ ] Create new directory structure\n\n")
        
        f.write("### Phase 2: Migration (Day 2-3)\n")
        f.write("- [ ] Move existing categories to new locations\n")
        f.write("- [ ] Distribute NEW_CONTENT_GENERATED to appropriate categories\n")
        f.write("- [ ] Update all internal references\n\n")
        
        f.write("### Phase 3: Validation (Day 4)\n")
        f.write("- [ ] Verify all files moved correctly\n")
        f.write("- [ ] Test marketplace uploaders\n")
        f.write("- [ ] Update documentation\n\n")
        
        f.write("### Phase 4: Cleanup (Day 5)\n")
        f.write("- [ ] Remove empty old directories\n")
        f.write("- [ ] Delete duplicate `* copy` folders\n")
        f.write("- [ ] Final verification\n\n")
        
        f.write("---\n\n")
        f.write("## ⚠️ IMPORTANT NOTES\n\n")
        f.write("1. **This is a PREVIEW only** - No files have been moved\n")
        f.write("2. **Backup first** - Always backup before reorganization\n")
        f.write("3. **Test after move** - Verify all tools still work\n")
        f.write("4. **Update references** - Update any hardcoded paths\n")
        f.write("5. **Keep git history** - Use `git mv` if using version control\n\n")
        
        f.write("---\n\n")
        f.write("## 📋 NEXT STEPS\n\n")
        f.write("1. **Review this preview** carefully\n")
        f.write("2. **Approve the structure** or request changes\n")
        f.write("3. **Run the migration script** (when ready)\n")
        f.write("4. **Verify everything works**\n")
        f.write("5. **Start selling** with organized structure!\n\n")
        
        f.write("---\n\n")
        f.write(f"**Preview generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"**Preview saved:** {PREVIEW_OUTPUT}\n")
        f.write("**Status:** ⏳ Awaiting approval for implementation\n")
    
    print(f"\n✅ Preview saved: {PREVIEW_OUTPUT}")


def main():
    """Generate reorganization preview."""
    
    print("="*70)
    print("🔄 REORGANIZATION PREVIEW GENERATOR")
    print("="*70)
    
    # Scan current structure
    print("\n📂 Scanning current structure...")
    current_structure = scan_current_structure()
    print(f"   Found {len(current_structure)} items")
    
    # Map to new structure
    print("\n🔄 Mapping to new structure...")
    mapping = map_to_new_structure(current_structure)
    print(f"   Mapped {len(mapping)} items")
    
    # Generate preview
    generate_preview_report(current_structure, mapping)
    
    print("\n" + "="*70)
    print("✅ PREVIEW COMPLETE!")
    print("="*70)
    print(f"\n📄 Preview: {PREVIEW_OUTPUT}")
    print("\n⚠️  NO FILES WERE MOVED - This is a preview only")
    print("="*70)


if __name__ == "__main__":
    main()
