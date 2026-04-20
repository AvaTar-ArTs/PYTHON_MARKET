#!/bin/bash
# iTerm2 Log Extraction Script
# Efficiently extracts valuable content from 7.5GB of logs

LOGDIR="/Users/steven/.iterm2"
OUTDIR="/Users/steven/python-marketplace-inventory/ITERM2_EXTRACTED"
DATE=$(date +%Y%m%d_%H%M%S)

echo "========================================="
echo "iTerm2 Log Extraction Starting"
echo "========================================="
echo "Date: $(date)"
echo ""

# Initialize output files with headers
cat > "$OUTDIR/commands_history.txt" << 'HEADER'
================================================================================
COMMANDS HISTORY - Extracted from iTerm2 Logs
================================================================================
Format: [SOURCE_FILE] line_number: content
Extracted: TIMESTAMP
================================================================================

HEADER

cat > "$OUTDIR/ai_sessions.txt" << 'HEADER'
================================================================================
AI SESSIONS - Extracted from iTerm2 Logs
================================================================================
Includes: Qwen, Claude, Aider, Cursor, Copilot sessions
Extracted: TIMESTAMP
================================================================================

HEADER

cat > "$OUTDIR/code_created.txt" << 'HEADER'
================================================================================
CODE CREATED/EDITED - Extracted from iTerm2 Logs
================================================================================
Includes: Python imports, function/class definitions, code blocks
Extracted: TIMESTAMP
================================================================================

HEADER

cat > "$OUTDIR/outputs_results.txt" << 'HEADER'
================================================================================
IMPORTANT OUTPUTS & RESULTS - Extracted from iTerm2 Logs
================================================================================
Includes: Analysis results, reports, data exports, summaries
Extracted: TIMESTAMP
================================================================================

HEADER

cat > "$OUTDIR/errors_solutions.txt" << 'HEADER'
================================================================================
ERRORS & SOLUTIONS - Extracted from iTerm2 Logs
================================================================================
Includes: Error messages, tracebacks, and their resolutions
Extracted: TIMESTAMP
================================================================================

HEADER

cat > "$OUTDIR/marketplace_work.txt" << 'HEADER'
================================================================================
MARKETPLACE WORK - Extracted from iTerm2 Logs
================================================================================
Includes: Gumroad, Upwork, Fiverr, Codester, product listings, pricing
Extracted: TIMESTAMP
================================================================================

HEADER

cat > "$OUTDIR/config_changes.txt" << 'HEADER'
================================================================================
CONFIGURATION CHANGES - Extracted from iTerm2 Logs
================================================================================
Includes: System setup, environment changes, package installs
Extracted: TIMESTAMP
================================================================================

HEADER

# Step 1: Find all log files larger than 1MB (most likely to have content)
echo "Step 1: Finding log files larger than 1MB..."
find "$LOGDIR" -type f -size +1M -name "*.log" > "$OUTDIR/_large_files.txt"
LARGE_COUNT=$(wc -l < "$OUTDIR/_large_files.txt")
echo "  Found $LARGE_COUNT large files"

# Step 2: Also find smaller files that might have AI/tool content
echo "Step 2: Scanning ALL files for AI tool keywords..."
find "$LOGDIR" -type f -name "*.log" > "$OUTDIR/_all_files.txt"
ALL_COUNT=$(wc -l < "$OUTDIR/_all_files.txt")
echo "  Total files to scan: $ALL_COUNT"

echo ""
echo "Step 3: Extracting content by category..."
echo ""

# ---- COMMANDS ----
echo "  [1/7] Extracting commands..."
for pattern in "python3 " "pip install" "pip3 install" "uv pip" "git " "npm " "npx " "docker " "curl " "wget " "mkdir " "cp " "mv " "rm " "chmod " "chown " "brew " "conda " "mamba " "source " "export "; do
    echo "    Searching: $pattern" >> "$OUTDIR/_progress.txt"
    grep -rln "$pattern" "$LOGDIR" --include="*.log" 2>/dev/null | while read -r file; do
        basename_file=$(basename "$file")
        grep -n "$pattern" "$file" 2>/dev/null | head -200 | while IFS= read -r line; do
            echo "[📁 $basename_file] $line"
        done
    done
done >> "$OUTDIR/commands_history.txt"

echo "    ✓ Commands extraction complete"

# ---- AI SESSIONS ----
echo "  [2/7] Extracting AI sessions..."
for pattern in "aider" "cursor" "claude" "qwen" "copilot" "anthropic" "openai" "grok" "gemini" "Qwen Code" "Claude" "AIDER" "CURSOR"; do
    echo "    Searching AI: $pattern" >> "$OUTDIR/_progress.txt"
    grep -rln -i "$pattern" "$LOGDIR" --include="*.log" 2>/dev/null | while read -r file; do
        basename_file=$(basename "$file")
        # Extract with context (10 lines before/after to capture full sessions)
        grep -in -C 10 "$pattern" "$file" 2>/dev/null | head -500 | while IFS= read -r line; do
            echo "[📁 $basename_file] $line"
        done
    done
done >> "$OUTDIR/ai_sessions.txt"

echo "    ✓ AI sessions extraction complete"

# ---- CODE ----
echo "  [3/7] Extracting code patterns..."
for pattern in "def " "class " "import " "from .* import" "function " "const " "let " "async def" "@app.route" "@app.get" "@app.post"; do
    echo "    Searching code: $pattern" >> "$OUTDIR/_progress.txt"
    grep -rln "$pattern" "$LOGDIR" --include="*.log" 2>/dev/null | while read -r file; do
        basename_file=$(basename "$file")
        grep -n "$pattern" "$file" 2>/dev/null | head -300 | while IFS= read -r line; do
            echo "[📁 $basename_file] $line"
        done
    done
done >> "$OUTDIR/code_created.txt"

echo "    ✓ Code extraction complete"

# ---- OUTPUTS ----
echo "  [4/7] Extracting important outputs..."
for pattern in "success" "complete" "done" "created" "saved" "exported" "generated" "report" "analysis" "summary" "total" "found" "files" "results"; do
    echo "    Searching outputs: $pattern" >> "$OUTDIR/_progress.txt"
    grep -rln -i "$pattern" "$LOGDIR" --include="*.log" 2>/dev/null | while read -r file; do
        basename_file=$(basename "$file")
        grep -in -C 3 "$pattern" "$file" 2>/dev/null | head -200 | while IFS= read -r line; do
            echo "[📁 $basename_file] $line"
        done
    done
done >> "$OUTDIR/outputs_results.txt"

echo "    ✓ Outputs extraction complete"

# ---- ERRORS ----
echo "  [5/7] Extracting errors and solutions..."
for pattern in "error" "failed" "exception" "traceback" "stderr" "warning" "critical" "fatal" "segfault" "panic" "cannot" "refused" "timeout" "denied" "not found" "no such" "invalid"; do
    echo "    Searching errors: $pattern" >> "$OUTDIR/_progress.txt"
    grep -rln -i "$pattern" "$LOGDIR" --include="*.log" 2>/dev/null | while read -r file; do
        basename_file=$(basename "$file")
        grep -in -C 5 "$pattern" "$file" 2>/dev/null | head -200 | while IFS= read -r line; do
            echo "[📁 $basename_file] $line"
        done
    done
done >> "$OUTDIR/errors_solutions.txt"

echo "    ✓ Errors extraction complete"

# ---- MARKETPLACE ----
echo "  [6/7] Extracting marketplace work..."
for pattern in "gumroad" "upwork" "fiverr" "codester" "sellfy" "payhip" "etsy" "codecanyon" "apify" "product" "listing" "price" "revenue" "sale" "customer" "client" "marketplace" "bundle" "ecommerce"; do
    echo "    Searching marketplace: $pattern" >> "$OUTDIR/_progress.txt"
    grep -rln -i "$pattern" "$LOGDIR" --include="*.log" 2>/dev/null | while read -r file; de