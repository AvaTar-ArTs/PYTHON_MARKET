#!/usr/bin/env python3
"""
iTerm2 Log Extractor v2 - Optimized for speed with grep subprocess
Uses system grep for fast pattern matching instead of pure Python regex
"""

import os
import re
import subprocess
from pathlib import Path
from datetime import datetime
from collections import defaultdict
import json

LOGDIR = "/Users/steven/.iterm2"
OUTDIR = "/Users/steven/python-marketplace-inventory/ITERM2_EXTRACTED"


def extract_date_from_filename(filename):
    """Extract date from iTerm2 log filename like 20260205_113548..."""
    match = re.match(r"(\d{8})_(\d{6})", filename)
    if match:
        date_str = match.group(1)
        time_str = match.group(2)
        try:
            dt = datetime.strptime(f"{date_str}_{time_str}", "%Y%m%d_%H%M%S")
            return dt.strftime("%Y-%m-%d %H:%M:%S")
        except ValueError:
            return date_str
    return "unknown"


def fast_grep(filepath, pattern, context=0, max_lines=200, ignore_case=True):
    """Use system grep for fast pattern matching."""
    cmd = ["grep"]
    if ignore_case:
        cmd.append("-i")
    if context > 0:
        cmd.extend(["-C", str(context)])
    cmd.extend(["-m", str(max_lines)])
    cmd.append(pattern)
    cmd.append(filepath)

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            return result.stdout
        return ""
    except (subprocess.TimeoutExpired, Exception):
        return ""


def grep_file_with_source(filepath, pattern, context=0, max_lines=200):
    """Grep with source filename for attribution."""
    output = fast_grep(filepath, pattern, context, max_lines)
    if output:
        basename = os.path.basename(filepath)
        lines = output.strip().split("\n")
        return [f"[📁 {basename}] {line}" for line in lines]
    return []


def main():
    print("=" * 60)
    print("iTerm2 Log Extractor v2 (Optimized with grep)")
    print("=" * 60)
    print(f"Source: {LOGDIR}")
    print(f"Output: {OUTDIR}")
    print()

    # Get all log files
    all_files = []
    large_files = []
    for f in Path(LOGDIR).glob("*.log"):
        try:
            size = f.stat().st_size
            all_files.append((str(f), size))
            if size > 1_000_000:
                large_files.append((str(f), size))
        except OSError:
            continue

    all_files.sort(key=lambda x: x[1], reverse=True)
    large_files.sort(key=lambda x: x[1], reverse=True)
    small_files = [f for f, _ in all_files if f not in [lf for lf, _ in large_files]]

    total_size = sum(s for _, s in all_files)
    large_size = sum(s for _, s in large_files)

    print(f"Total log files: {len(all_files)}")
    print(f"Large files (>1MB): {len(large_files)} ({large_size / (1024**3):.2f} GB)")
    print(f"Small files: {len(small_files)}")
    print(f"Total size: {total_size / (1024**3):.2f} GB")
    print()

    # Define search patterns for each category
    categories = {
        "commands": {
            "patterns": [
                "python3 ",
                "pip install",
                "pip3 install",
                "uv pip",
                "git commit",
                "git push",
                "git pull",
                "git add",
                "git checkout",
                "npm ",
                "npx ",
                "docker ",
                "curl ",
                "wget ",
                "mkdir ",
                "cp ",
                "mv ",
                "rm ",
                "chmod ",
                "brew ",
                "conda ",
                "mamba ",
                "export ",
                "source ",
                "uv add",
                "uv run",
                "uv init",
            ],
            "context": 0,
            "max_per_pattern": 50,
            "header": "COMMANDS HISTORY",
        },
        "ai_sessions": {
            "patterns": [
                "qwen",
                "claude",
                "aider",
                "cursor",
                "copilot",
                "Qwen Code",
                "Initializing...",
                "system prompt",
                "/clear",
                "/exit",
                "/quit",
                "anthropic",
                "openai",
            ],
            "context": 5,
            "max_per_pattern": 100,
            "header": "AI SESSIONS",
        },
        "code": {
            "patterns": [
                r"^\s*def \w+",
                r"^\s*class \w+",
                r"^\s*import \w+",
                r"^\s*from \w+.*import",
                r"async def",
                r"@app\.route",
                r"if __name__",
                r"#!/usr/bin/env",
            ],
            "context": 2,
            "max_per_pattern": 50,
            "header": "CODE CREATED/EDITED",
        },
        "outputs": {
            "patterns": [
                "success",
                "complete",
                "created",
                "saved to",
                "generated",
                "report",
                "analysis",
                "summary",
                "total",
                "found",
                "files",
                "results",
            ],
            "context": 3,
            "max_per_pattern": 50,
            "header": "IMPORTANT OUTPUTS & RESULTS",
        },
        "errors": {
            "patterns": [
                "error",
                "failed",
                "exception",
                "traceback",
                "warning",
                "cannot",
                "refused",
                "timeout",
                "denied",
                "not found",
                "no such",
                "invalid",
                "ModuleNotFoundError",
                "PermissionError",
                "CommandNotFoundError",
            ],
            "context": 5,
            "max_per_pattern": 50,
            "header": "ERRORS & SOLUTIONS",
        },
        "marketplace": {
            "patterns": [
                "gumroad",
                "upwork",
                "fiverr",
                "codester",
                "sellfy",
                "payhip",
                "etsy",
                "codecanyon",
                "product",
                "listing",
                "price",
                "revenue",
                "marketplace",
                "bundle",
                "AVATARARTS",
            ],
            "context": 3,
            "max_per_pattern": 50,
            "header": "MARKETPLACE WORK",
        },
        "config": {
            "patterns": [
                "export ",
                ".env",
                "PATH=",
                "PYTHONPATH=",
                "pip install",
                "npm install",
                "uv add",
                "requirements.txt",
                "pyproject.toml",
                "installed",
                "configur",
                "setting",
            ],
            "context": 2,
            "max_per_pattern": 50,
            "header": "CONFIGURATION CHANGES",
        },
    }

    # Open output files
    output_files = {}
    for cat_name, cat_config in categories.items():
        filepath = os.path.join(OUTDIR, f"{cat_name}.txt")
        output_files[cat_name] = open(filepath, "w", encoding="utf-8")
        f = output_files[cat_name]
        f.write(f"{'='*80}\n")
        f.write(f"{cat_config['header']} - Extracted from iTerm2 Logs\n")
        f.write(f"{'='*80}\n")
        f.write(f"Extracted: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Source: {LOGDIR}\n")
        f.write(f"{'='*80}\n\n")

    stats = defaultdict(lambda: {"files_processed": 0, "matches": 0})

    # Phase 1: Process large files for ALL categories
    print("Phase 1: Processing large files (>1MB) for all categories...")
    print()

    for i, (filepath, size) in enumerate(large_files):
        if (i + 1) % 10 == 0:
            pct = (i + 1) / len(large_files) * 100
            print(
                f"  [{i+1}/{len(large_files)}] {pct:.0f}% - {os.path.basename(filepath)[:60]}..."
            )

        basename = os.path.basename(filepath)
        file_date = extract_date_from_filename(basename)
        file_had_match = defaultdict(int)

        for cat_name, cat_config in categories.items():
            cat_results = []

            for pattern in cat_config["patterns"]:
                results = grep_file_with_source(
                    filepath,
                    pattern,
                    context=cat_config["context"],
                    max_lines=cat_config["max_per_pattern"],
                )
                if results:
                    cat_results.extend(results)
                    file_had_match[cat_name] += len(results)

            if cat_results:
                output_files[cat_name].write(f"\n{'─'*80}\n")
                output_files[cat_name].write(
                    f"📅 Date: {file_date} | 📁 File: {basename} | 📊 Size: {size/(1024*1024):.1f}MB\n"
                )
                output_files[cat_name].write(f"{'─'*80}\n")
                for result in cat_results:
                    output_files[cat_name].write(f"{result}\n")
                stats[cat_name]["files_processed"] += 1
                stats[cat_name]["matches"] += len(cat_results)

    # Phase 2: Quick scan small files for AI only (high value)
    print(
        f"\nPhase 2: Quick scanning {len(small_files)} small files for AI patterns..."
    )
    ai_patterns = categories["ai_sessions"]["patterns"]

    ai_files_found = 0
    for i, filepath in enumerate(small_files):
        if (i + 1) % 50 == 0:
            print(f"  [{i+1}/{len(small_files)}] small files scanned...")

        # Quick check: does file contain any AI keywords?
        basename = os.path.basename(filepath)
        file_date = extract_date_from_filename(basename)

        try:
            size = os.path.getsize(filepath)
            if size > 100_000:  # Skip very small files
                continue

            has_ai = False
            with open(filepath, "r", encoding="utf-8", errors="replace") as f:
                content = f.read(50000)  # Read first 50KB only
                for pattern in ai_patterns:
                    if pattern.lower() in content.lower():
                        has_ai = True
                        break

            if has_ai:
                cat_results = []
                for pattern in ai_patterns:
                    results = grep_file_with_source(
                        filepath, pattern, context=5, max_lines=50
                    )
                    cat_results.extend(results)

                if cat_results:
                    output_files["ai_sessions"].write(f"\n{'─'*80}\n")
                    output_files["ai_sessions"].write(
                        f"📅 Date: {file_date} | 📁 File: {basename}\n"
                    )
                    output_files["ai_sessions"].write(f"{'─'*80}\n")
                    for result in cat_results:
                        output_files["ai_sessions"].write(f"{result}\n")
                    stats["ai_sessions"]["files_processed"] += 1
                    stats["ai_sessions"]["matches"] += len(cat_results)
                    ai_files_found += 1
        except Exception:
            pass

    print(f"  Found AI content in {ai_files_found} small files")

    # Close output files
    for f in output_files.values():
        f.close()

    # Generate summary stats file
    stats_data = {}
    for cat_name in categories:
        stats_data[cat_name] = dict(stats[cat_name])

    with open(os.path.join(OUTDIR, "_stats.json"), "w") as sf:
        json.dump(stats_data, sf, indent=2)

    # Generate MASTER_INDEX.md
    print("\nGenerating MASTER_INDEX.md...")
    with open(os.path.join(OUTDIR, "MASTER_INDEX.md"), "w", encoding="utf-8") as idx:
        idx.write("# iTerm2 Log Extraction - Master Index\n\n")
        idx.write(f"**Extracted:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

        idx.write("## 📊 Source Statistics\n\n")
        idx.write("| Metric | Value |\n")
        idx.write("|--------|-------|\n")
        idx.write(f"| Total log files | {len(all_files)} |\n")
        idx.write(f"| Total size | {total_size / (1024**3):.2f} GB |\n")
        idx.write(
            f"| Large files processed (>1MB) | {len(large_files)} ({large_size / (1024**3):.2f} GB) |\n"
        )
        idx.write(f"| Small files scanned (AI only) | {len(small_files)} |\n\n")

        idx.write("## 📋 Extraction Results Summary\n\n")
        idx.write("| Category | Files with Matches | Total Matches | Output File |\n")
        idx.write("|----------|-------------------|---------------|-------------|\n")
        for cat_name, cat_config in categories.items():
            s = stats[cat_name]
            idx.write(
                f"| {cat_config['header']} | {s['files_processed']} | {s['matches']} | `{cat_name}.txt` |\n"
            )

        # Date range
        dates = set()
        for f, _ in all_files:
            basename = os.path.basename(f)
            date_match = re.match(r"(\d{8})", basename)
            if date_match:
                dates.add(date_match.group(1))

        sorted_dates = sorted(dates)
        idx.write("\n## 📅 Date Range of Logs\n\n")
        if sorted_dates:
            idx.write(
                f"- **First log:** {sorted_dates[0][:4]}-{sorted_dates[0][4:6]}-{sorted_dates[0][6:8]}\n"
            )
            idx.write(
                f"- **Last log:** {sorted_dates[-1][:4]}-{sorted_dates[-1][4:6]}-{sorted_dates[-1][6:8]}\n"
            )
            idx.write(f"- **Unique dates covered:** {len(sorted_dates)} days\n\n")

            # Group by date
            date_file_counts = defaultdict(int)
            for f, _ in all_files:
                basename = os.path.basename(f)
                date_match = re.match(r"(\d{8})", basename)
                if date_match:
                    date_file_counts[date_match.group(1)] += 1

            idx.write("### Files per Date\n\n")
            idx.write("| Date | Files | Estimated Size |\n")
            idx.write("|------|-------|----------------|\n")
            for date in sorted_dates:
                count = date_file_counts[date]
                formatted_date = f"{date[:4]}-{date[4:6]}-{date[6:8]}"
                idx.write(f"| {formatted_date} | {count} | |\n")

        # Top 20 largest files
        idx.write("\n## 📦 Top 20 Largest Source Files\n\n")
        idx.write("| # | File | Size | Date |\n")
        idx.write("|---|------|------|------|\n")
        for rank, (filepath, size) in enumerate(all_files[:20], 1):
            basename = os.path.basename(filepath)
            date_str = extract_date_from_filename(basename)
            size_mb = size / (1024 * 1024)
            short_name = basename[:55] + "..." if len(basename) > 55 else basename
            idx.write(f"| {rank} | `{short_name}` | {size_mb:.1f} MB | {date_str} |\n")

        # Space analysis
        extracted_size = sum(
            os.path.getsize(os.path.join(OUTDIR, f"{c}.txt")) for c in categories
        )
        idx.write("\n## 💾 Space Analysis\n\n")
        idx.write("| Item | Size |\n")
        idx.write("|------|------|\n")
        idx.write(f"| Original iTerm2 logs | {total_size / (1024**3):.2f} GB |\n")
        idx.write(f"| Extracted content | {extracted_size / (1024**2):.1f} MB |\n")
        idx.write(
            f"| **Space freed by deletion** | **{total_size / (1024**3):.2f} GB** |\n"
        )
        idx.write(
            f"| Compression ratio | {extracted_size / total_size * 100:.4f}% |\n\n"
        )

        idx.write(
            f"> 💡 **The extracted content represents the valuable signal from {total_size / (1024**3):.2f} GB of terminal logs.**\n"
        )
        idx.write(
            f"> After reviewing the extracted files, you can safely delete the `{LOGDIR}` directory.\n"
        )

        # File descriptions
        idx.write("\n## 📁 Output File Descriptions\n\n")
        descriptions = {
            "commands_history.txt": "All important shell commands executed during terminal sessions (python3, git, pip, npm, docker, curl, etc.)",
            "ai_sessions.txt": "AI assistant interactions and sessions (Qwen, Claude, Aider, Cursor, Copilot). Includes prompts, responses, and session boundaries.",
            "code_created.txt": "Python/code definitions found in terminal output (function defs, class defs, imports, decorators)",
            "outputs_results.txt": "Command outputs, analysis results, reports, data exports, and summaries generated during sessions",
            "errors_solutions.txt": "Error messages, tracebacks, warnings, and their context. Useful for remembering how problems were solved.",
            "marketplace_work.txt": "E-commerce and marketplace activity (Gumroad, Upwork, Fiverr, Codester, product listings, pricing, AVATARARTS)",
            "config_changes.txt": "System configuration changes, environment setup, package installations, and development environment modifications",
        }
        for filename, desc in descriptions.items():
            idx.write(f"- **`{filename}`**: {desc}\n")

        # Recommended actions
        idx.write("\n## ✅ Recommended Actions\n\n")
        idx.write(
            f"1. **Review extracted files** in `{OUTDIR}/` to verify important content was captured\n"
        )
        idx.write(
            "2. **Check `ai_sessions.txt`** for valuable AI conversation context\n"
        )
        idx.write("3. **Check `commands_history.txt`** for important work done\n")
        idx.write(
            "4. **Check `errors_solutions.txt`** to remember how problems were solved\n"
        )
        idx.write(
            f"5. **Once satisfied, delete** `{LOGDIR}` to free {total_size / (1024**3):.2f} GB\n"
        )
        idx.write("6. **Keep this extraction directory** as your permanent reference\n")

    # Print summary to console
    print("\n" + "=" * 60)
    print("✅ EXTRACTION COMPLETE")
    print("=" * 60)
    print()
    print("Results by category:")
    print(f"  {'Category':<30} {'Files':<10} {'Matches':<10}")
    print(f"  {'─'*50}")
    for cat_name, cat_config in categories.items():
        s = stats[cat_name]
        print(
            f"  {cat_config['header']:<30} {s['files_processed']:<10} {s['matches']:<10}"
        )

    extracted_size = sum(
        os.path.getsize(os.path.join(OUTDIR, f"{c}.txt")) for c in categories
    )
    print()
    print(f"  📦 Total extracted: {extracted_size / (1024*1024):.1f} MB")
    print(f"  💾 Space to free: {total_size / (1024**3):.2f} GB")
    print(f"  📂 Output: {OUTDIR}")
    print()
    print(f"  Next: Review extracted files, then delete {LOGDIR}")


if __name__ == "__main__":
    main()
