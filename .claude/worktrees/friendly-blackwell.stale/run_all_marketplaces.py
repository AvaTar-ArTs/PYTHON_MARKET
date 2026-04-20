#!/usr/bin/env python3
"""
MARKETPLACE EMPIRE - MASTER RUNNER
===================================
Run all marketplace uploaders at once.

Usage:
  python3 run_all_marketplaces.py
  python3 run_all_marketplaces.py --gumroad-only
  python3 run_all_marketplace.py --upwork-only
  python3 run_all_marketplace.py --fiverr-only
  python3 run_all_marketplace.py --codester-only
  python3 run_all_marketplace.py --stats
"""

import os
import sys
import subprocess
from pathlib import Path
from datetime import datetime

EMPIRE_BASE = Path("/Users/steven/PYTHON_MARKETPLACE_EMPIRE")

UPLOADERS = {
    "gumroad": {
        "script": "gumroad_uploader.py",
        "name": "Gumroad",
        "emoji": "🟢",
        "batch_size": 15,
    },
    "upwork": {
        "script": "upwork_uploader.py",
        "name": "Upwork",
        "emoji": "🔵",
        "batch_size": 10,
    },
    "fiverr": {
        "script": "fiverr_uploader.py",
        "name": "Fiverr",
        "emoji": "🟣",
        "batch_size": 10,
    },
    "codester": {
        "script": "codester_uploader.py",
        "name": "Codester",
        "emoji": "🟠",
        "batch_size": 15,
    },
}


def run_uploader(name: str, script: str, batch_size: int):
    """Run a single uploader script."""
    print(f"\n{'='*70}")
    print(f"🚀 Running {name} Uploader")
    print(f"{'='*70}")
    
    script_path = EMPIRE_BASE / script
    
    if not script_path.exists():
        print(f"❌ Script not found: {script_path}")
        return False
    
    cmd = [sys.executable, str(script_path), "--run-all", "--batch-size", str(batch_size)]
    
    try:
        result = subprocess.run(cmd, cwd=EMPIRE_BASE)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Error running {name}: {e}")
        return False


def show_stats():
    """Show stats from all uploaders."""
    print("\n" + "="*70)
    print("📊 MARKETPLACE EMPIRE STATISTICS")
    print("="*70)
    
    for key, config in UPLOADERS.items():
        print(f"\n{config['emoji']} {config['name']}:")
        script_path = EMPIRE_BASE / config['script']
        
        if script_path.exists():
            cmd = [sys.executable, str(script_path), "--stats"]
            subprocess.run(cmd, cwd=EMPIRE_BASE)
        else:
            print(f"   ❌ Script not found")


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Marketplace Empire Master Runner")
    parser.add_argument("--gumroad-only", action="store_true", help="Run only Gumroad")
    parser.add_argument("--upwork-only", action="store_true", help="Run only Upwork")
    parser.add_argument("--fiverr-only", action="store_true", help="Run only Fiverr")
    parser.add_argument("--codester-only", action="store_true", help="Run only Codester")
    parser.add_argument("--stats", action="store_true", help="Show all stats")
    
    args = parser.parse_args()
    
    start_time = datetime.now()
    
    print("="*70)
    print("🚀 PYTHON MARKETPLACE EMPIRE - MASTER RUNNER")
    print("="*70)
    print(f"Started: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Determine which uploaders to run
    if args.stats:
        show_stats()
        return
    
    to_run = []
    
    if args.gumroad_only:
        to_run.append("gumroad")
    elif args.upwork_only:
        to_run.append("upwork")
    elif args.fiverr_only:
        to_run.append("fiverr")
    elif args.codester_only:
        to_run.append("codester")
    else:
        to_run = list(UPLOADERS.keys())
    
    # Run uploaders
    results = {}
    for key in to_run:
        config = UPLOADERS[key]
        success = run_uploader(config['name'], config['script'], config['batch_size'])
        results[key] = success
    
    # Summary
    end_time = datetime.now()
    duration = end_time - start_time
    
    print("\n" + "="*70)
    print("✅ MASTER RUNNER COMPLETE")
    print("="*70)
    print(f"\n⏱️  Duration: {duration.total_seconds():.1f} seconds")
    print(f"\n📊 Results:")
    
    for key, success in results.items():
        config = UPLOADERS[key]
        status = "✅ Success" if success else "❌ Failed"
        print(f"   {config['emoji']} {config['name']}: {status}")
    
    print(f"\n📁 Output Directories:")
    for key in to_run:
        config = UPLOADERS[key]
        output_dir = EMPIRE_BASE / f"{key.upper()}_LISTINGS"
        print(f"   {config['emoji']} {config['name']}: {output_dir}")
    
    print("\n" + "="*70)


if __name__ == "__main__":
    main()
