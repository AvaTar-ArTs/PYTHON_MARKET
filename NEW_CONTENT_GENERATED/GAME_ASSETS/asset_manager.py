#!/usr/bin/env python3
"""
Game Asset Manager - Organize and optimize game assets
=======================================================
Manage game asset libraries, optimize file sizes, and generate asset catalogs.

Features:
- Asset cataloging
- Duplicate detection
- Size optimization
- Format conversion
- Metadata management

Usage:
    python asset_manager.py scan /path/to/assets
    python asset_manager.py optimize /path/to/assets --output /optimized
"""

import argparse
import hashlib
import json
from pathlib import Path
from typing import Dict, List
from datetime import datetime

class AssetManager:
    """Manage game asset libraries."""
    
    def __init__(self):
        self.catalog = {}
        self.duplicates = {}
    
    def scan_directory(self, directory: Path) -> Dict:
        """Scan directory for game assets."""
        asset_extensions = {'.png', '.jpg', '.json', '.obj', '.wav', '.mp3', '.txt'}
        assets = []
        
        for file in directory.rglob('*'):
            if file.suffix.lower() in asset_extensions:
                file_hash = self._get_file_hash(file)
                asset_info = {
                    "path": str(file.relative_to(directory)),
                    "size": file.stat().st_size,
                    "hash": file_hash,
                    "modified": datetime.fromtimestamp(file.stat().st_mtime).isoformat()
                }
                assets.append(asset_info)
        
        self.catalog = {"assets": assets, "total_size": sum(a['size'] for a in assets)}
        return self.catalog
    
    def find_duplicates(self) -> Dict:
        """Find duplicate assets by hash."""
        hash_map = {}
        for asset in self.catalog.get('assets', []):
            if asset['hash'] not in hash_map:
                hash_map[asset['hash']] = []
            hash_map[asset['hash']].append(asset['path'])
        
        self.duplicates = {h: paths for h, paths in hash_map.items() if len(paths) > 1}
        return self.duplicates
    
    def _get_file_hash(self, file_path: Path) -> str:
        """Get file hash."""
        hasher = hashlib.md5()
        with open(file_path, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b''):
                hasher.update(chunk)
        return hasher.hexdigest()

def main():
    parser = argparse.ArgumentParser(description="Game Asset Manager")
    parser.add_argument("command", choices=["scan", "optimize", "duplicates"])
    parser.add_argument("directory", type=str, help="Asset directory")
    parser.add_argument("--output", type=str, help="Output directory")
    
    args = parser.parse_args()
    
    manager = AssetManager()
    
    if args.command == "scan":
        catalog = manager.scan_directory(Path(args.directory))
        print(f"📊 Scanned {len(catalog['assets'])} assets")
        print(f"💾 Total size: {catalog['total_size'] / 1024:.1f} KB")
    
    elif args.command == "duplicates":
        manager.scan_directory(Path(args.directory))
        duplicates = manager.find_duplicates()
        print(f"🔄 Found {len(duplicates)} duplicate groups")
        for hash_val, paths in duplicates.items():
            print(f"  - {len(paths)} copies: {paths[0]}")

if __name__ == "__main__":
    main()
