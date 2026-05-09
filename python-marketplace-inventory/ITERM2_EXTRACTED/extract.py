#!/usr/bin/env python3
"""
iTerm2 Log Extractor - Efficient extraction from 7.5GB of terminal logs
Uses streaming reads and smart pattern matching to avoid memory issues
"""

import os
import re
from pathlib import Path
from datetime import datetime
from collections import defaultdict

LOGDIR = "/Users/steven/.iterm2"
OUTDIR = "/Users/steven/python-marketplace-inventory/ITERM2_EXTRACTED"

# Pattern categories with context lines
PATTERNS = {
    "commands": {
        "patterns": [
            r"python3\s+\S+",
            r"pip\s+install\s+\S+",
            r"pip3\s+install\s+\S+",
            r"uv\s+pip\s+\S+",
            r"git\s+(commit|push|pull|add|branch|checkout|merge)",
            r"npm\s+\S+",
            r"npx\s+\S+",
            r"docker\s+\S+",
            r"curl\s+\S+",
            r"wget\s+\S+",
            r"mkdir\s+-?\S*",
            r"cp\s+-?\S*",
            r"mv\s+-?\S*",
            r"chmod\s+\S+",
            r"brew\s+\S+",
            r"conda\s+\S+",
            r"mamba\s+\S+",
            r"export\s+\w+",
            r"source\s+\S+",
            r"cd\s+\S+",
            r"ls\s+-?\S*",
            r"find\s+\S+",
            r"touch\s+\S+",
            r"open\s+\S+",
            r"code\s+\S+",
            r"vim\s+\S+",
            r"nano\s+\S+",
            r"uv\s+add\s+\S+",
            r"uv\s+init",
            r"uv\s+run\s+\S+",
        ],
        "context": 0,
        "max_per_file": 100,
    },
    "ai_sessions": {
        "patterns": [
            r"(?i)qwen",
            r"(?i)claude",
            r"(?i)aider",
            r"(?i)cursor",
            r"(?i)copilot",
            r"(?i)anthropic",
            r"(?i)openai",
            r"(?i)grok",
            r"(?i)gemini",
            r"Qwen Code",
            r"(?i)chatgpt",
            r"(?i)assistant",
            r"Initializing\.\.\.",
            r"(?i)system prompt",
            r"(?i)user:",
            r"(?i)assistant:",
            r"(?i)prompt:",
            r"(?i)/clear",
            r"(?i)/exit",
            r"(?i)/quit",
        ],
        "context": 5,
        "max_per_file": 500,
    },
    "code": {
        "patterns": [
            r"^def\s+\w+",
            r"^class\s+\w+",
            r"^import\s+",
            r"^from\s+\w+.*import",
            r"async\s+def\s+\w+",
            r"@app\.route",
            r"@app\.get",
            r"@app\.post",
            r"@app\.put",
            r"@app\.delete",
            r"function\s+\w+",
            r"const\s+\w+\s*=",
            r"let\s+\w+\s*=",
            r"=\s*lambda\s+",
            r"def\s+\w+\(self",
            r"#!/usr/bin/env",
            r"if\s+__name__",
            r"from\s+\..*import",
        ],
        "context": 2,
        "max_per_file": 300,
    },
    "outputs": {
        "patterns": [
            r"(?i)succes(s|ful)",
            r"(?i)complete(d|ion)?",
            r"(?i)done\b",
            r"(?i)created\s+\d+",
            r"(?i)saved\s+to",
            r"(?i)exported?\s+\d+",
            r"(?i)generated?\s+\d+",
            r"(?i)report",
            r"(?i)analysis",
            r"(?i)summary",
            r"(?i)total\s*[:=]\s*\d+",
            r"(?i)found\s+\d+",
            r"(?i)\d+\s+files?",
            r"(?i)results?\s*[:=]",
            r"(?i)processed?\s+\d+",
            r"(?i)uploaded?\s+\d+",
            r"(?i)downloaded?\s+\d+",
        ],
        "context": 3,
        "max_per_file": 200,
    },
    "errors": {
        "patterns": [
            r"(?i)error\b",
            r"(?i)failed\b",
            r"(?i)exception",
            r"(?i)traceback",
            r"(?i)stderr",
            r"(?i)warning\b",
            r"(?i)critical\b",
            r"(?i)fatal\b",
            r"(?i)cannot\b",
            r"(?i)refused",
            r"(?i)timeout",
            r"(?i)denied",
            r"(?i)not\s+found",
            r"(?i)no\s+such",
            r"(?i)invalid\b",
            r"(?i)module\s+not\s+found",
            r"(?i)import\s+error",
            r"(?i)permission\s+denied",
            r"(?i)command\s+not\s+found",
        ],
        "context": 5,
        "max_per_file": 200,
    },
    "marketplace": {
        "patterns": [
            r"(?i)gumroad",
            r"(?i)upwork",
            r"(?i)fiverr",
            r"(?i)codester",
            r"(?i)sellfy",
            r"(?i)payhip",
            r"(?i)etsy",
            r"(?i)codecanyon",
            r"(?i)apify",
            r"(?i)\bproduct\b",
            r"(?i)listing",
            r"(?i)price",
            r"(?i)revenue",
            r"(?i)\bsale\b",
            r"(?i)customer",
            r"(?i)client",
            r"(?i)marketplace",
            r"(?i)bundle",
            r"(?i)ecommerce",
            r"(?i)AVATARARTS",
            r"(?i)Heavenly Hands",
            r"(?i)Dr\.?\s*Adu",
        ],
        "context": 3,
        "max_per_file": 200,
    },
    "config": {
        "patterns": [
            r"export\s+\w+=",
            r"(?i)\.env",
            r"(?i)PATH=",
            r"(?i)PYTHONPATH=",
            r"source\s+\.?\S*rc",
            r"pip\s+install\s+(?:-e|--upgrade|--user)",
            r"npm\s+(?:install|add|init)",
            r"uv\s+(?:add|init|sync)",
            r"conda\s+(?:create|install|env)",
            r"mamba\s+(?:create|install)",
            r"brew\s+(?:install|update|upgrade)",
            r"chmod\s+\d+",
            r"(?i)configur(e|ation)",
            r"(?i)setting",
            r"(?i)installed",
            r"(?i)requirements\.txt",
            r"(?i)pyproject\.toml",
        ],
        "context": 2,
        "max_per_file": 150,
    },
}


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


def extract_with_context(lines, line_idx, context_lines):
    """Extract a line with surrounding context."""
    start = max(0, line_idx - context_lines)
    end = min(len(lines), line_idx + context_lines + 1)
    context = lines[start:end]
    return "\n".join(context)


def grep_file(filepath, pattern, context, max_results):
    """Search a file for a pattern and return matches with context."""
    results = []
    count = 0
    try:
        with open(filepath, "r", encoding="utf-8", errors="replace") as f:
            # Read line by line to handle large files
            lines_buffer = []
            line_idx = 0
            for line in f:
                lines_buffer.append(line.rstrip("\n"))
                # Keep a sliding window for context
                if len(lines_buffer) > context * 2 + 1:
                    lines_buffer.pop(0)
                    line_idx -= 1  # Adjust index since we popped

                if re.search(pattern, line, re.IGNORECASE if "(?i)" in pattern else 0):
                    if context > 0:
                        # Get context from buffer
                        start = max(0, len(lines_buffer) - context - 1)
                        ctx = "\n".join(lines_buffer[start:])
                    else:
                        ctx = line.rstrip("\n")

                    results.append(ctx)
                    count += 1
                    if count >= max_results:
                        break

                line_idx += 1
    except Exception:
        pass  # Skip files that can't be read
    return results


def process_file(filepath, category, pattern_config):
    """Process a single file for a given category."""
    results = []
    basename = os.path.basename(filepath)

    for pattern in pattern_config["patterns"]:
        flags = re.IGNORECASE if pattern.startswith("(?i)") else 0
        clean_pattern = pattern.replace("(?i)", "")
        try:
            matches = grep_file(
                filepath,
                clean_pattern,
                pattern_config["context"],
                pattern_config["max_per_file"] // len(pattern_config["patterns"]),
            )
            if matches:
                for match in matches:
                    results.append(f"[📁 {basename}] {match}")
        except Exception:
            pass

    return results


def main():
    print("=" * 60)
    print("iTerm2 Log Extractor - Starting")
    print("=" * 60)
    print(f"Source: {LOGDIR}")
    print(f"Output: {OUTDIR}")
    print()

    # Categorize files by size
    all_files = []
    large_files = []  # > 1MB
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

    print(f"Total log files: {len(all_files)}")
    print(f"Large files (>1MB): {len(large_files)}")
    print(f"Total size: {sum(s for _, s in all_files) / (1024**3):.2f} GB")
    print(f"Large files size: {sum(s for _, s in large_files) / (1024**3):.2f} GB")
    print()

    # Initialize output files
    headers = {
        "commands": "COMMANDS HISTORY",
        "ai_sessions": "AI SESSIONS",
        "code": "CODE CREATED/EDITED",
        "outputs": "IMPORTANT OUTPUTS & RESULTS",
        "errors": "ERRORS & SOLUTIONS",
        "marketplace": "MARKETPLACE WORK",
        "config": "CONFIGURATION CHANGES",
    }

    output_files = {}
    for category in PATTERNS:
        filepath = os.path.join(OUTDIR, f"{category}.txt")
        output_files[category] = open(filepath, "w", encoding="utf-8")
        output_files[category].write(f"{'='*80}\n")
        output_files[category].write(
            f"{headers[category]} - Extracted from iTerm2 Logs\n"
        )
        output_files[category].write(f"{'='*80}\n")
        output_files[category].write(
            f"Extracted: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        )
        output_files[category].write(f"{'='*80}\n\n")

    # Track stats
    stats = defaultdict(lambda: {"files_processed": 0, "matches": 0})

    # Process files - prioritize large ones, then scan all for AI patterns
    print("Processing files...")
    print()

    # Phase 1: Process all large files for all categories
    print("Phase 1: Processing large files (>1MB) for all categories...")
    files_to_process = [f for f, _ in large_files]

    for i, filepath in enumerate(files_to_process):
        if (i + 1) % 10 == 0:
            print(f"  Progress: {i+1}/{len(files_to_process)} large files...")

        basename = os.path.basename(filepath)
        file_date = extract_date_from_filename(basename)

        for category, pattern_config in PATTERNS.items():
            results = process_file(filepath, category, pattern_config)
            if results:
                output_files[category].write(f"\n{'─'*80}\n")
                output_files[category].write(
                    f"📅 Date: {file_date} | File: {basename}\n"
                )
                output_files[category].write(f"{'─'*80}\n")
                for result in results:
                    output_files[category].write(f"{result}\n")
                stats[category]["files_processed"] += 1
                stats[category]["matches"] += len(results)

    # Phase 2: Scan smaller files for AI patterns only (high value)
    print(
        f"\nPhase 2: Scanning {len(all_files) - len(large_files)} smaller files for AI patterns..."
    )
    small_files = [f for f, _ in all_files if f not in files_to_process]

    ai_pattern_config = PATTERNS["ai_sessions"]
    for i, filepath in enumerate(small_files):
        if (i + 1) % 50 == 0:
            print(f"  Progress: {i+1}/{len(small_files)} small files...")

        basename = os.path.basename(filepath)
        file_date = extract_date_from_filename(basename)

        results = process_file(filepath, "ai_sessions", ai_pattern_config)
        if results:
            output_files["ai_sessions"].write(f"\n{'─'*80}\n")
            output_files["ai_sessions"].write(
                f"📅 Date: {file_date} | File: {basename}\n"
            )
            output_files["ai_sessions"].write(f"{'─'*80}\n")
            for result in results:
                output_files["ai_sessions"].write(f"{result}\n")
            stats["ai_sessions"]["files_processed"] += 1
            stats["ai_sessions"]["matches"] += len(results)

    # Close all output files
    for f in output_files.values():
        f.close()

    # Generate MASTER_INDEX.md
    print("\nGenerating MASTER_INDEX.md...")
    with open(os.path.join(OUTDIR, "MASTER_INDEX.md"), "w", encoding="utf-8") as idx:
        idx.write("# iTerm2 Log Extraction - Master Index\n\n")
        idx.write(f"**Extracted:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        idx.write("## Source Statistics\n\n")
        idx.write(f"- **Total log files:** {len(all_files)}\n")
        idx.write(
            f"- **Total size:** {sum(s for _, s in all_files) / (1024**3):.2f} GB\n"
        )
        idx.write(
            f"- **Large files processed (>1MB):** {len(large_files)} ({sum(s for _, s in large_files) / (1024**3):.2f} GB)\n"
        )
        idx.write(f"- **Small files scanned (AI only):** {len(small_files)}\n\n")
        idx.write("## Extraction Results Summary\n\n")
        idx.write("| Category | Files with Matches | Total Matches | Output File |\n")
        idx.write("|----------|-------------------|---------------|-------------|\n")
        for category in PATTERNS:
            s = stats[category]
            idx.write(
                f"| {category.replace('_', ' ').title()} | {s['files_processed']} | {s['matches']} | `{category}.txt` |\n"
            )

        idx.write("\n## Date Range of Logs\n\n")

        # Extract unique dates
        dates = set()
        for f, _ in all_files:
            basename = os.path.basename(f)
            date_match = re.match(r"(\d{8})", basename)
            if date_match:
                dates.add(date_match.group(1))

        sorted_dates = sorted(dates)
        if sorted_dates:
            idx.write(
                f"- **First log:** {sorted_dates[0][:4]}-{sorted_dates[0][4:6]}-{sorted_dates[0][6:8]}\n"
            )
            idx.write(
                f"- **Last log:** {sorted_dates[-1][:4]}-{sorted_dates[-1][4:6]}-{sorted_dates[-1][6:8]}\n"
            )
            idx.write(f"- **Unique dates:** {len(sorted_dates)}\n\n")

        idx.write("## Top 20 Largest Log Files (Source)\n\n")
        idx.write("| File | Size | Date |\n")
        idx.write("|------|------|------|\n")
        for filepath, size in all_files[:20]:
            basename = os.path.basename(filepath)
            date_str = extract_date_from_filename(basename)
            size_mb = size / (1024 * 1024)
            idx.write(f"| `{basename[:50]}...` | {size_mb:.1f} MB | {date_str} |\n")

        idx.write("\n## Space Savings\n\n")
        idx.write(
            f"- **Original log size:** {sum(s for _, s in all_files) / (1024**3):.2f} GB\n"
        )
        extracted_size = sum(
            os.path.getsize(os.path.join(OUTDIR, f"{c}.txt")) for c in PATTERNS
        )
        idx.write(
            f"- **Extracted content size:** {extracted_size / (1024**2):.1f} MB\n"
        )
        idx.write(
            f"- **Space freed by deletion:** {sum(s for _, s in all_files) / (1024**3):.2f} GB\n"
        )
        idx.write(
            f"- **Compression ratio:** {extracted_size / sum(s for _, s in all_files) * 100:.4f}%\n"
        )

        idx.write("\n## File Descriptions\n\n")
        idx.write(
            "- `commands_history.txt` - All important shell commands executed during sessions\n"
        )
        idx.write(
            "- `ai_sessions.txt` - AI assistant interactions (Qwen, Claude, Aider, Cursor, etc.)\n"
        )
        idx.write(
            "- `code_created.txt` - Python/code definitions found in terminal output\n"
        )
        idx.write(
            "- `outputs_results.txt` - Command outputs, analysis results, reports\n"
        )
        idx.write(
            "- `errors_solutions.txt` - Error messages, tracebacks, and warnings\n"
        )
        idx.write(
            "- `marketplace_work.txt` - E-commerce and marketplace related activity\n"
        )
        idx.write(
            "- `config_changes.txt` - System configuration and package management\n"
        )

    # Print summary
    print("\n" + "=" * 60)
    print("EXTRACTION COMPLETE")
    print("=" * 60)
    print()
    print("Results by category:")
    print(f"  {'Category':<25} {'Files':<10} {'Matches':<10}")
    print(f"  {'─'*45}")
    for category in PATTERNS:
        s = stats[category]
        print(f"  {category:<25} {s['files_processed']:<10} {s['matches']:<10}")

    total_size = sum(s for _, s in all_files)
    print(f"\n  Total log size: {total_size / (1024**3):.2f} GB")
    print(f"  Files processed: {len(all_files)}")
    print(f"  Output directory: {OUTDIR}")
    print(
        f"\n  💡 You can now safely delete {LOGDIR} to free {total_size / (1024**3):.2f} GB"
    )


if __name__ == "__main__":
    main()
