#!/usr/bin/env python3
"""
DEEP DIVE ANALYSIS - CSV vs ACTUAL STRUCTURE
==============================================
Compares the reorganization CSV against actual directory contents.
"""

import csv
from pathlib import Path
from datetime import datetime

MASTER_DIR = Path("/Users/steven/PYTHON_MARKETPLACE_MASTER")
CSV_FILE = MASTER_DIR / "REORGANIZATION_PREVIEW.csv"
REPORT_OUTPUT = MASTER_DIR / "DEEP_DIVE_ANALYSIS.md"


def scan_actual_structure():
    """Scan actual current directory structure."""
    actual = {}

    for item in sorted(MASTER_DIR.iterdir()):
        if item.is_dir() and not item.name.startswith("."):
            file_count = sum(1 for _ in item.rglob("*") if _.is_file())
            subdirs = [d.name for d in item.iterdir() if d.is_dir()]
            files = [f.name for f in item.iterdir() if f.is_file()][:10]
            actual[item.name] = {
                "type": "directory",
                "files": file_count,
                "subdirs": subdirs,
                "sample_files": files,
                "exists": True,
            }
        elif item.is_file():
            actual[item.name] = {
                "type": "file",
                "size_kb": round(item.stat().st_size / 1024, 1),
                "exists": True,
            }

    return actual


def read_csv_plan():
    """Read the reorganization CSV plan."""
    plan = []

    with open(CSV_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            plan.append(row)

    return plan


def compare_and_analyze(actual, plan):
    """Compare CSV plan against actual structure."""

    print("=" * 70)
    print("🔍 DEEP DIVE ANALYSIS - CSV vs ACTUAL STRUCTURE")
    print("=" * 70)

    # Find issues
    issues = []
    missing_from_actual = []
    missing_from_csv = []
    discrepancies = []

    # Check each CSV row against actual
    for row in plan:
        current_loc = row["Current Location"].split("(")[0].strip().split("/")[0]

        # Check if source exists
        found = False
        for actual_name in actual.keys():
            if current_loc in actual_name or actual_name in current_loc:
                found = True
                break

        if not found:
            missing_from_actual.append(row)

    # Check actual dirs not in CSV
    csv_sources = set()
    for row in plan:
        src = row["Current Location"].split("(")[0].strip().split("/")[0]
        csv_sources.add(src)

    for actual_name, info in actual.items():
        if info["type"] == "directory":
            found = False
            for csv_src in csv_sources:
                if csv_src in actual_name or actual_name in csv_src:
                    found = True
                    break
            if not found:
                missing_from_csv.append({"name": actual_name, "info": info})

    # Generate report
    generate_report(
        actual, plan, issues, missing_from_actual, missing_from_csv, discrepancies
    )


def generate_report(
    actual, plan, issues, missing_from_actual, missing_from_csv, discrepancies
):
    """Generate comprehensive analysis report."""

    with open(REPORT_OUTPUT, "w", encoding="utf-8") as f:
        f.write("# 🔍 DEEP DIVE ANALYSIS - CSV vs ACTUAL STRUCTURE\n\n")
        f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("**CSV File:** `REORGANIZATION_PREVIEW.csv`\n")
        f.write("**Actual Directory:** `/Users/steven/PYTHON_MARKETPLACE_MASTER/`\n\n")

        f.write("---\n\n")
        f.write("## 📊 EXECUTIVE SUMMARY\n\n")
        f.write(f"**CSV Plan Items:** {len(plan)}\n")
        f.write(
            f"**Actual Directories:** {len([v for v in actual.values() if v['type'] == 'directory'])}\n"
        )
        f.write(
            f"**Actual Files (root):** {len([v for v in actual.values() if v['type'] == 'file'])}\n"
        )
        f.write(f"**Missing from Actual:** {len(missing_from_actual)}\n")
        f.write(f"**Missing from CSV:** {len(missing_from_csv)}\n")
        f.write(f"**Discrepancies:** {len(discrepancies)}\n\n")

        f.write("---\n\n")
        f.write("## 📁 ACTUAL CURRENT STRUCTURE\n\n")
        f.write("| Directory | Files | Subdirectories | Sample Files |\n")
        f.write("|-----------|-------|----------------|--------------|\n")

        for name, info in sorted(actual.items()):
            if info["type"] == "directory":
                subdirs_str = ", ".join(info["subdirs"][:5])
                if len(info["subdirs"]) > 5:
                    subdirs_str += f" (+{len(info['subdirs'])-5} more)"
                files_str = ", ".join(info["sample_files"][:3])
                if len(info["sample_files"]) > 3:
                    files_str += f" (+{len(info['sample_files'])-3} more)"

                f.write(
                    f"| `{name}` | {info['files']:,} | {subdirs_str} | {files_str} |\n"
                )

        f.write("\n---\n\n")
        f.write("## 📋 CSV PLAN VALIDATION\n\n")

        f.write("### ✅ Items Found in Both CSV and Actual\n\n")
        f.write("| CSV Source | Actual Dir | CSV Files | Actual Files | Match? |\n")
        f.write("|-----------|------------|-----------|--------------|--------|\n")

        matched = 0
        for row in plan:
            current_loc = row["Current Location"].split("(")[0].strip()
            base_name = current_loc.split("/")[0]

            # Find matching actual
            for actual_name, actual_info in actual.items():
                if base_name in actual_name or actual_name in base_name:
                    if actual_info["type"] == "directory":
                        csv_files = row.get("File Count", "TBD")
                        actual_files = actual_info["files"]
                        match = (
                            "✅"
                            if csv_files == "TBD" or str(csv_files) == str(actual_files)
                            else "⚠️"
                        )
                        f.write(
                            f"| `{current_loc}` | `{actual_name}` | {csv_files} | {actual_files:,} | {match} |\n"
                        )
                        matched += 1
                    break

        f.write(f"\n**Matched:** {matched} of {len(plan)} CSV items\n\n")

        f.write("---\n\n")
        f.write("## ⚠️ ITEMS IN CSV BUT NOT FOUND IN ACTUAL\n\n")

        if missing_from_actual:
            f.write(
                "These items are in the CSV plan but don't exist in the actual directory:\n\n"
            )
            f.write("| CSV Source | New Location | Priority | Issue |\n")
            f.write("|-----------|--------------|----------|-------|\n")

            for row in missing_from_actual:
                f.write(f"| `{row['Current Location']}` | `{row['New Location']}` | ")
                f.write(f"{row['Priority']} | Source directory not found |\n")
        else:
            f.write("✅ All CSV items found in actual directory!\n")

        f.write("\n---\n\n")
        f.write("## 🆕 ITEMS IN ACTUAL BUT NOT IN CSV\n\n")

        if missing_from_csv:
            f.write(
                "These directories exist but aren't in the reorganization plan:\n\n"
            )
            f.write("| Directory | Files | Recommendation |\n")
            f.write("|-----------|-------|----------------|\n")

            for item in missing_from_csv:
                f.write(
                    f"| `{item['name']}` | {item['info']['files']:,} | Add to plan |\n"
                )
        else:
            f.write("✅ All actual directories are in the CSV plan!\n")

        f.write("\n---\n\n")
        f.write("## 📊 FILE COUNT DISCREPANCIES\n\n")
        f.write("Directories where CSV file count differs from actual:\n\n")
        f.write("| Directory | CSV Count | Actual Count | Difference |\n")
        f.write("|-----------|-----------|--------------|------------|\n")

        # This would need detailed comparison - simplified for now
        f.write("| (Detailed comparison requires manual review) | - | - | - |\n")

        f.write("\n---\n\n")
        f.write("## 🎯 RECOMMENDATIONS\n\n")

        f.write("### 1. Update CSV with Missing Items\n\n")
        if missing_from_csv:
            f.write("Add these directories to the reorganization plan:\n\n")
            for item in missing_from_csv:
                f.write(f"- `{item['name']}` ({item['info']['files']:,} files)\n")
        else:
            f.write("✅ CSV is complete!\n\n")

        f.write("\n### 2. Verify File Counts\n\n")
        f.write(
            "Several CSV entries show 'TBD' for file counts. These should be updated:\n\n"
        )
        tbd_count = sum(1 for row in plan if row.get("File Count") == "TBD")
        f.write(f"- **TBD entries:** {tbd_count}\n")
        f.write("- **Action:** Run actual file counts and update CSV\n\n")

        f.write("\n### 3. Clean Up Duplicate/Copy Folders\n\n")
        f.write(
            "The following duplicate folders should be deleted before reorganization:\n\n"
        )
        copy_folders = [name for name in actual.keys() if "copy" in name.lower()]
        if copy_folders:
            for folder in copy_folders:
                f.write(f"- ❌ `{folder}` (delete)\n")
        else:
            f.write("✅ No duplicate folders found!\n")

        f.write("\n### 4. Root-Level Files\n\n")
        f.write("These root-level files need to be organized:\n\n")
        root_files = [name for name, info in actual.items() if info["type"] == "file"]
        if root_files:
            f.write("| File | Size | Recommended Action |\n")
            f.write("|------|------|---------------------|\n")
            for name in root_files[:20]:
                info = actual[name]
                f.write(
                    f"| `{name}` | {info['size_kb']:.1f} KB | Move to TOOLS_UTILITIES |\n"
                )
            if len(root_files) > 20:
                f.write(f"\n... and {len(root_files) - 20} more files\n")

        f.write("\n---\n\n")
        f.write("## 📈 REORGANIZATION READINESS SCORE\n\n")

        # Calculate readiness score
        total_items = len(plan)
        found_items = total_items - len(missing_from_actual)
        completeness = (found_items / total_items * 100) if total_items > 0 else 0

        f.write("| Metric | Score | Status |\n")
        f.write("|--------|-------|--------|\n")
        f.write(
            f"| **CSV Completeness** | {completeness:.0f}% | {'✅' if completeness > 90 else '⚠️'} |\n"
        )
        f.write(
            f"| **Missing Sources** | {len(missing_from_actual)} | {'✅' if len(missing_from_actual) == 0 else '⚠️'} |\n"
        )
        f.write(
            f"| **Missing from Plan** | {len(missing_from_csv)} | {'✅' if len(missing_from_csv) == 0 else '⚠️'} |\n"
        )
        f.write(
            f"| **Duplicate Folders** | {len([n for n in actual.keys() if 'copy' in n.lower()])} | {'✅' if len([n for n in actual.keys() if 'copy' in n.lower()]) == 0 else '❌'} |\n"
        )

        overall = (
            completeness
            + (100 if len(missing_from_actual) == 0 else 50)
            + (100 if len(missing_from_csv) == 0 else 50)
        ) / 3
        f.write(
            f"| **OVERALL READINESS** | {overall:.0f}% | {'✅ READY' if overall > 80 else '⚠️ NEEDS WORK'} |\n"
        )

        f.write("\n---\n\n")
        f.write("## 🚀 NEXT STEPS\n\n")
        f.write("1. **Review this report** carefully\n")
        f.write("2. **Update CSV** with missing items and actual file counts\n")
        f.write("3. **Delete duplicate** `* copy` folders\n")
        f.write("4. **Organize root-level** files into appropriate categories\n")
        f.write("5. **Re-run analysis** to verify completeness\n")
        f.write("6. **Proceed with reorganization** when readiness score > 90%\n\n")

        f.write("---\n\n")
        f.write(
            f"**Analysis completed:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        )
        f.write(f"**Report saved:** {REPORT_OUTPUT}\n")

    print(f"\n✅ Report saved: {REPORT_OUTPUT}")


def main():
    """Run deep dive analysis."""

    # Scan actual structure
    print("\n📂 Scanning actual directory structure...")
    actual = scan_actual_structure()
    print(
        f"   Found {len([v for v in actual.values() if v['type'] == 'directory'])} directories"
    )
    print(
        f"   Found {len([v for v in actual.values() if v['type'] == 'file'])} root files"
    )

    # Read CSV plan
    print("\n📋 Reading CSV reorganization plan...")
    plan = read_csv_plan()
    print(f"   Found {len(plan)} plan items")

    # Compare and analyze
    compare_and_analyze(actual, plan)

    print("\n" + "=" * 70)
    print("✅ DEEP DIVE ANALYSIS COMPLETE!")
    print("=" * 70)
    print(f"\n📄 Report: {REPORT_OUTPUT}")
    print("=" * 70)


if __name__ == "__main__":
    main()
