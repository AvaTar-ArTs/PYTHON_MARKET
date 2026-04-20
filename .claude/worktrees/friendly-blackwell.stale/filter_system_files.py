#!/usr/bin/env python3
"""
Filter marketplace inventory to remove system files, dependencies, and cloned repos.
Keep only user-created, marketable Python scripts and CSV files.
"""

import csv
import os
import re
from pathlib import Path

INPUT_CSV = "/Users/steven/python-marketplace-inventory/marketplace_inventory.csv"
OUTPUT_CSV = "/Users/steven/python-marketplace-inventory/marketplace_inventory_CLEANED.csv"
REMOVED_CSV = "/Users/steven/python-marketplace-inventory/marketplace_inventory_REMOVED.csv"

# ============================================================
# SYSTEM FILE PATTERNS TO EXCLUDE
# ============================================================

# Directory patterns that indicate system/dependency files
EXCLUDE_DIR_PATTERNS = [
    # Python virtual environments
    ".venv",
    ".venv_dev",
    "site-packages",
    "dist-packages",
    
    # Node.js
    "node_modules",
    
    # Build/cache directories
    ".cache",
    "build",
    "dist",
    ".eggs",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".tox",
    ".nox",
    
    # Git internals
    ".git/hooks",
    ".git/objects",
    
    # System directories
    "Library/",
    ".vscode/extensions",
    ".local/share/uv",
    ".cursor/extensions",
    ".npm",
    ".nvm",
    ".cargo",
    ".rustup",
    "google-cloud-sdk",
    
    # Test fixtures in packages
    "tests/data",
    "test/data",
    "tests/fixtures",
    "test/fixtures",
]

# Filename patterns that indicate system/boilerplate files
EXCLUDE_FILENAME_PATTERNS = [
    # Python boilerplate
    "^__init__\\.py$",
    "^__main__\\.py$",
    "^setup\\.py$",  # Usually just package config
    "^conftest\\.py$",  # Pytest config
    
    # Generic utility names (usually not marketable alone)
    # "^utils\\.py$",  # Commented out - some utils are valuable
    # "^helpers\\.py$",
    
    # Version/config files
    "^version\\.py$",
    "^_version\\.py$",
    "^config\\.py$",
    "^settings\\.py$",
    
    # Migration files (Django/SQLAlchemy)
    r"^\\d+_.*_migration\\.py$",
    
    # Auto-generated files
    "^pb2\\.py$",  # Protobuf
    "^pb2_grpc\\.py$",  # gRPC
    "^_pb2\\.py$",
    "^_pb2_grpc\\.py$",
]

# Directories that are CLONED open-source repos (not user's original work)
CLONED_REPO_PATTERNS = [
    # These are forks/clones of popular repos
    "/axolotl-main/",  # Open-source LLM training framework
    "/aider/",  # Aider AI coding assistant
    "/n8n/",  # n8n workflow automation
    "/supabase-py/",  # Supabase Python client
    "/whisper.cpp/",  # OpenAI Whisper C++
    "/maigret/",  # OSINT username search
    "/deepgram-python-sdk/",  # Deepgram SDK
    "/gorilla/",  # Gorilla function calling
    "/Comicfy.ai/",  # AI comic generator
    "/self-hosted-ai-starter-kit/",
    "/telegram-bot-api/",
    "/gumroad-auto-post/",
    "/llm-course/",
    "/Dir2md-main/",
    "/mkdocs-material/",
    "/gdown/",
]

# Keep these directories (user's original work)
KEEP_DIR_PATTERNS = [
    "/pythons/",
    "/MasterxEo/",
    "/MarketMaster/",
    "/ice-tracker/",
    "/scripts/",
    "/Development/active/",
    "/my_crew/",
    "/Epstein/",
    "/iterm2/",
    "/AutoTag",
    "/autotagger",
    "/file-tracker/",
    "/claudemarketplaces.com/",
    "/icloud/",
    "/Downloads/Compressed/",  # Archived user projects
    "/Documents/",
    "/Sora/",
    "/mcPHooker/",
    "/nocTurneMeLoDieS/",
    "/agent_forge/",
    "/ai_merge_auto/",
    "/codex-upgrades/",
    "/Fixes/",
    "/fuzzy-finder/",
    "/git-ai/",
    "/grok/",
    "/kimi/",
    "/my-simple/",
    "/tester/",
    "/tools/",
    "/userscripts/",
    "/uv-demo/",
    "/zombot-simple-gallery/",
    "/agent-transcripts/",
    "/AI_Chats/",
    "/upWork/",
    "/github/02_media_processing/",  # User's own repo
    "/github/03_automation_platforms/",  # User's own repo
    "/github/img/",  # User's own repo
]


def is_system_file(filepath: str) -> bool:
    """Check if a file is a system/dependency file."""
    filepath_normalized = filepath.replace("\\", "/")
    
    # Check directory patterns
    for pattern in EXCLUDE_DIR_PATTERNS:
        if pattern in filepath_normalized:
            return True
    
    # Check if it's in a cloned repo (not user's work)
    for pattern in CLONED_REPO_PATTERNS:
        if pattern in filepath_normalized:
            # But check if it's also in a keep directory
            is_keep = any(k in filepath_normalized for k in KEEP_DIR_PATTERNS)
            if not is_keep:
                return True
    
    # Check filename patterns
    filename = os.path.basename(filepath)
    for pattern in EXCLUDE_FILENAME_PATTERNS:
        if re.search(pattern, filename, re.IGNORECASE):
            return True
    
    return False


def is_user_original_work(filepath: str) -> bool:
    """Check if file is likely user's original work."""
    filepath_normalized = filepath.replace("\\", "/")
    
    # Must be in a keep directory
    return any(k in filepath_normalized for k in KEEP_DIR_PATTERNS)


def filter_inventory():
    """Filter the inventory CSV to remove system files."""
    
    kept_rows = []
    removed_rows = []
    fieldnames = None
    
    print("📊 Reading inventory CSV...")
    
    with open(INPUT_CSV, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        
        # Add new columns
        if 'filter_reason' not in fieldnames:
            fieldnames.append('filter_reason')
        if 'is_user_original' not in fieldnames:
            fieldnames.append('is_user_original')
        
        for row in reader:
            filepath = row['full_path']
            is_system = is_system_file(filepath)
            is_original = is_user_original_work(filepath)
            
            row['is_user_original'] = 'yes' if is_original else 'no'
            
            if is_system or not is_original:
                row['filter_reason'] = 'system_file_or_not_original'
                removed_rows.append(row)
            else:
                row['filter_reason'] = ''
                kept_rows.append(row)
    
    print(f"✅ Processing complete:")
    print(f"   Total files: {len(kept_rows) + len(removed_rows):,}")
    print(f"   Kept (user originals): {len(kept_rows):,}")
    print(f"   Removed (system/cloned): {len(removed_rows):,}")
    print(f"   Reduction: {len(removed_rows)/(len(kept_rows)+len(removed_rows))*100:.1f}%")
    
    # Write kept files
    print(f"\n💾 Writing cleaned inventory to: {OUTPUT_CSV}")
    with open(OUTPUT_CSV, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(kept_rows)
    
    # Write removed files (for reference)
    print(f"💾 Writing removed list to: {REMOVED_CSV}")
    with open(REMOVED_CSV, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(removed_rows)
    
    # Generate statistics
    generate_statistics(kept_rows, removed_rows)
    
    return kept_rows, removed_rows


def generate_statistics(kept, removed):
    """Generate summary statistics."""
    
    print("\n" + "="*60)
    print("📈 FILTERED INVENTORY STATISTICS")
    print("="*60)
    
    # Category breakdown
    categories = {}
    for row in kept:
        cat = row.get('category', 'unknown')
        if cat not in categories:
            categories[cat] = 0
        categories[cat] += 1
    
    print("\n📂 Category Breakdown (KEPT files):")
    for cat, count in sorted(categories.items(), key=lambda x: x[1], reverse=True):
        print(f"   {cat:30s} {count:,} files")
    
    # Directory breakdown
    directories = {}
    for row in kept:
        path = row['full_path']
        # Extract main directory
        parts = path.replace("/Users/steven/", "").split("/")
        if len(parts) > 1:
            main_dir = parts[0]
            if main_dir not in directories:
                directories[main_dir] = 0
            directories[main_dir] += 1
    
    print("\n📁 Top Source Directories:")
    for dir_name, count in sorted(directories.items(), key=lambda x: x[1], reverse=True)[:15]:
        print(f"   {dir_name:30s} {count:,} files")
    
    # Marketplace ready
    marketplace_ready = sum(1 for row in kept if row.get('marketplace_ready', '').lower() == 'yes')
    print(f"\n✅ Marketplace Ready: {marketplace_ready:,} files ({marketplace_ready/len(kept)*100:.1f}%)")
    
    # File type breakdown
    py_count = sum(1 for row in kept if row['file_name'].endswith('.py'))
    csv_count = sum(1 for row in kept if row['file_name'].endswith('.csv'))
    print(f"\n📄 File Types:")
    print(f"   Python (.py): {py_count:,}")
    print(f"   CSV (.csv):   {csv_count:,}")
    
    print("\n" + "="*60)


if __name__ == "__main__":
    kept, removed = filter_inventory()
    print(f"\n✅ Done! Cleaned inventory saved.")
    print(f"   View: {OUTPUT_CSV}")
    print(f"   Summary: {OUTPUT_CSV.replace('.csv', '_SUMMARY.md')}")
