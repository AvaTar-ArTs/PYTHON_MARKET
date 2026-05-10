#!/usr/bin/env python3
"""
LIST ROOT-LEVEL FILES IN PYTHON_MARKETPLACE_MASTER
====================================================
Lists all 87 root-level files with size, type, and recommended action.
"""

from pathlib import Path
from datetime import datetime

MASTER_DIR = Path("/Users/steven/PYTHON_MARKETPLACE_MASTER")
OUTPUT_FILE = MASTER_DIR / "ROOT_LEVEL_FILES.csv"


def list_root_files():
    """List all root-level files."""

    print("=" * 70)
    print("📋 LISTING ROOT-LEVEL FILES")
    print("=" * 70)

    root_files = []

    for item in sorted(MASTER_DIR.iterdir()):
        if item.is_file():
            stat = item.stat()
            size_kb = round(stat.st_size / 1024, 1)
            ext = item.suffix.lower()
            modified = datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M")

            # Determine recommended action
            if ext in [".py", ".sh"]:
                action = "Move to TOOLS_UTILITIES/scripts"
            elif ext in [".md", ".txt"]:
                action = "Move to DOCUMENTATION/guides"
            elif ext in [".csv", ".json"]:
                action = "Move to DOCUMENTATION/reports"
            elif ext in [".html", ".htm"]:
                action = "Move to DOCUMENTATION/guides"
            elif ext in [".db", ".sqlite"]:
                action = "Move to DOCUMENTATION/reports"
            elif item.name.startswith("."):
                action = "Review - system/config file"
            else:
                action = "Review - misc file"

            root_files.append(
                {
                    "name": item.name,
                    "size_kb": size_kb,
                    "extension": ext or "no_extension",
                    "modified": modified,
                    "action": action,
                }
            )

    # Print summary
    print(f"\n📊 Total root-level files: {len(root_files)}")
    print(f"💾 Total size: {sum(f['size_kb'] for f in root_files) / 1024:.1f} MB")

    # Print by type
    print("\n📄 Files by Type:")
    by_type = {}
    for f in root_files:
        ext = f["extension"]
        by_type[ext] = by_type.get(ext, 0) + 1

    for ext, count in sorted(by_type.items(), key=lambda x: x[1], reverse=True):
        print(f"   {ext:20s} {count} files")

    # Print table
    print(f"\n{'='*70}")
    print(f"{'File Name':<50} {'Size':>8} {'Type':>10}")
    print(f"{'='*70}")

    for f in root_files:
        name = f["name"][:48] + ".." if len(f["name"]) > 50 else f["name"]
        print(f"{name:<50} {f['size_kb']:>7.1f}KB {f['extension']:>10}")

    # Save to CSV
    with open(OUTPUT_FILE, "w") as csv_f:
        csv_f.write("File Name,Size (KB),Extension,Last Modified,Recommended Action\n")
        for f in root_files:
            csv_f.write(
                f'"{f["name"]}",{f["size_kb"]},"{f["extension"]}","{f["modified"]}","{f["action"]}"\n'
            )

    print(f"\n✅ CSV saved: {OUTPUT_FILE}")
    print("\n📁 Opening CSV...")

    import subprocess

    subprocess.run(["open", str(OUTPUT_FILE)])

    print("=" * 70)


if __name__ == "__main__":
    list_root_files()
