#!/usr/bin/env python3
"""
FLATTEN REDUNDANT NESTED FOLDERS
==================================
Fixes redundant nesting like:
  01_AI_ML_PRODUCTS/ai_agents/ai_agents/file.py
Should be:
  01_AI_ML_PRODUCTS/ai_agents/file.py

Moves files up one level when parent and child folder have the same name.
"""

import os
import shutil
from pathlib import Path

P_MARKET = Path("/Users/steven/p-market")

def flatten_redundant_folders():
    """Flatten folders where parent and child have the same name."""
    
    print("="*70)
    print("🔄 FLATTENING REDUNDANT NESTED FOLDERS")
    print("="*70)
    
    moved = 0
    removed = 0
    
    # Find all directories in p-market
    for category_dir in sorted(P_MARKET.iterdir()):
        if not category_dir.is_dir():
            continue
        
        # Skip product folders (they're already correct)
        product_names = [
            "NeuralForge AI Suite", "AutoPilot Social Engine", "MediaForge Pro",
            "DevToolkit Ultimate", "WebForge Studio", "DataInsight Analytics",
            "SEOMaster Pro", "3D & Game Asset Forge", "BizOps Command Center",
            "CryptoVault NFT Suite", "DOCUMENTATION", "MARKETPLACE_LISTINGS",
            "SEO_OPTIMIZED_LISTINGS", "TOOLS_UTILITIES", "PROPRIETARY_PRODUCTS"
        ]
        if category_dir.name in product_names:
            continue
        
        print(f"\n📂 Processing: {category_dir.name}")
        
        # Find subdirectories
        for sub_dir in sorted(category_dir.iterdir()):
            if not sub_dir.is_dir():
                continue
            
            # Check if subdirectory contains a folder with the same name
            redundant = sub_dir / sub_dir.name
            if redundant.exists() and redundant.is_dir():
                print(f"   🔍 Found redundant: {sub_dir.name}/{sub_dir.name}/")
                
                # Move all files from redundant to parent
                for item in redundant.iterdir():
                    dest = sub_dir / item.name
                    
                    # Handle conflicts
                    if dest.exists():
                        if item.is_file():
                            # Add suffix to avoid conflict
                            stem = item.stem
                            suffix = item.suffix
                            counter = 1
                            while dest.exists():
                                dest = sub_dir / f"{stem}_{counter}{suffix}"
                                counter += 1
                    
                    shutil.move(str(item), str(dest))
                    moved += 1
                
                # Remove empty redundant folder
                if not any(redundant.iterdir()):
                    redundant.rmdir()
                    removed += 1
                    print(f"   ✅ Removed redundant folder")
    
    print("\n" + "="*70)
    print("✅ FLATTENING COMPLETE!")
    print("="*70)
    print(f"\n📦 Files moved: {moved}")
    print(f"🗑️  Folders removed: {removed}")
    print("="*70)

if __name__ == "__main__":
    flatten_redundant_folders()
