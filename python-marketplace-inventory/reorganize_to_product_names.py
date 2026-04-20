#!/usr/bin/env python3
"""
REORGANIZE PRODUCTS - PRODUCT NAME AS FOLDER
==============================================
Moves each product from PROPRIETARY_PRODUCTS/slug/ to p-market/Product Name/
So the structure becomes:

p-market/
├── NeuralForge AI Suite/
│   ├── src/
│   ├── docs/
│   └── ...
├── AutoPilot Social Engine/
│   ├── src/
│   ├── docs/
│   └── ...
"""

import os
import shutil
from pathlib import Path

# ============================================================
# Configuration
# ============================================================

P_MARKET = Path("/Users/steven/p-market")
PRODUCTS_DIR = P_MARKET / "PROPRIETARY_PRODUCTS"

# Product slug to display name mapping
PRODUCT_NAMES = {
    "neuralforge-ai-suite": "NeuralForge AI Suite",
    "autopilot-social-engine": "AutoPilot Social Engine",
    "mediaforge-pro": "MediaForge Pro",
    "devtoolkit-ultimate": "DevToolkit Ultimate",
    "webforge-studio": "WebForge Studio",
    "datainsight-analytics": "DataInsight Analytics",
    "seomaster-pro": "SEOMaster Pro",
    "3d-and-game-asset-forge": "3D & Game Asset Forge",
    "bizops-command-center": "BizOps Command Center",
    "cryptovault-nft-suite": "CryptoVault NFT Suite",
}

def reorganize_products():
    """Move products to Product Name folders."""
    
    print("="*70)
    print("🔄 REORGANIZING PRODUCTS - PRODUCT NAME AS FOLDER")
    print("="*70)
    
    moved = 0
    errors = 0
    
    for slug, display_name in PRODUCT_NAMES.items():
        source = PRODUCTS_DIR / slug
        dest = P_MARKET / display_name
        
        print(f"\n📦 Moving: {slug}")
        print(f"   From: {source}")
        print(f"   To:   {dest}")
        
        if not source.exists():
            print(f"   ⚠️  Source not found, skipping")
            errors += 1
            continue
        
        if dest.exists():
            print(f"   ⚠️  Destination exists, removing old")
            shutil.rmtree(dest)
        
        # Move the folder
        shutil.move(str(source), str(dest))
        print(f"   ✅ Moved successfully")
        moved += 1
    
    # Remove empty PROPRIETARY_PRODUCTS folder
    if PRODUCTS_DIR.exists() and not any(PRODUCTS_DIR.iterdir()):
        PRODUCTS_DIR.rmdir()
        print(f"\n🗑️  Removed empty PROPRIETARY_PRODUCTS/ folder")
    
    print("\n" + "="*70)
    print("✅ REORGANIZATION COMPLETE!")
    print("="*70)
    print(f"\n📦 Moved: {moved} products")
    print(f"❌ Errors: {errors}")
    print(f"\n📁 New structure:")
    
    # Show new structure
    for item in sorted(P_MARKET.iterdir()):
        if item.is_dir() and item.name in PRODUCT_NAMES.values():
            file_count = sum(1 for _ in item.rglob('*') if _.is_file())
            print(f"   📂 {item.name}/ ({file_count} files)")
    
    print("="*70)

if __name__ == "__main__":
    reorganize_products()
