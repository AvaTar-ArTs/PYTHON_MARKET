#!/bin/bash
# Search iTerm2 logs for valuable content
# =========================================

ITERM2_DIR="/Users/steven/.iterm2"
OUTPUT_DIR="/Users/steven/python-marketplace-inventory"
REPORT="$OUTPUT_DIR/ITERM2_VALUABLE_CONTENT.md"

echo "======================================================================"
echo "🔍 SEARCHING iTerm2 LOGS FOR VALUABLE CONTENT"
echo "======================================================================"

# Create report header
cat > "$REPORT" << 'EOF'
# 🔍 iTerm2 Logs - Valuable Content Search

**Date:** 2026-04-11
**Directory:** `/Users/steven/.iterm2/`
**Total Files:** 458 log files
**Total Size:** 7.5 GB

---

## Executive Summary

This report identifies valuable content in iTerm2 terminal session logs
before cleanup.

---

EOF

# Start the report
echo "" >> "$REPORT"
echo "## 🔍 Search Results" >> "$REPORT"
echo "" >> "$REPORT"

echo ""
echo "📋 Search 1: Python scripts being created/run..."
echo "---" | tee -a "$REPORT"
echo "### Python Script Sessions" >> "$REPORT"
echo "" >> "$REPORT"

PYTHON_LOGS=$(grep -l "python3.*\.py" "$ITERM2_DIR"/*.log 2>/dev/null | head -50)
PYTHON_COUNT=$(echo "$PYTHON_LOGS" | grep -c "\.log" 2>/dev/null || echo "0")
echo "**Files with Python commands:** $PYTHON_COUNT" >> "$REPORT"
echo "" >> "$REPORT"
echo "| File | Size | Date |" >> "$REPORT"
echo "|------|------|------|" >> "$REPORT"

for log in $PYTHON_LOGS; do
    if [ -f "$log" ]; then
        filename=$(basename "$log")
        size=$(ls -lh "$log" | awk '{print $5}')
        date=$(echo "$filename" | grep -oP '^\d{8}_\d{6}' | head -1)
        echo "| \`$filename\` | $size | $date |" >> "$REPORT"
        echo "  ✅ $filename ($size)"
    fi
done

echo "" >> "$REPORT"
echo "" >> "$REPORT"

echo ""
echo "📋 Search 2: AI coding sessions..."
echo "---" | tee -a "$REPORT"
echo "### AI Coding Sessions" >> "$REPORT"
echo "" >> "$REPORT"

AI_LOGS=$(grep -l "aider\|cursor\|claude\|qwen\|copilot" "$ITERM2_DIR"/*.log 2>/dev/null | head -50)
AI_COUNT=$(echo "$AI_LOGS" | grep -c "\.log" 2>/dev/null || echo "0")
echo "**Files with AI coding sessions:** $AI_COUNT" >> "$REPORT"
echo "" >> "$REPORT"
echo "| File | Size | Date |" >> "$REPORT"
echo "|------|------|------|" >> "$REPORT"

for log in $AI_LOGS; do
    if [ -f "$log" ]; then
        filename=$(basename "$log")
        size=$(ls -lh "$log" | awk '{print $5}')
        date=$(echo "$filename" | grep -oP '^\d{8}_\d{6}' | head -1)
        echo "| \`$filename\` | $size | $date |" >> "$REPORT"
        echo "  ✅ $filename ($size)"
    fi
done

echo "" >> "$REPORT"
echo "" >> "$REPORT"

echo ""
echo "📋 Search 3: Git operations..."
echo "---" | tee -a "$REPORT"
echo "### Git Operations" >> "$REPORT"
echo "" >> "$REPORT"

GIT_LOGS=$(grep -l "git commit\|git push\|git merge\|git branch" "$ITERM2_DIR"/*.log 2>/dev/null | head -30)
GIT_COUNT=$(echo "$GIT_LOGS" | grep -c "\.log" 2>/dev/null || echo "0")
echo "**Files with Git operations:** $GIT_COUNT" >> "$REPORT"
echo "" >> "$REPORT"
echo "| File | Size | Date |" >> "$REPORT"
echo "|------|------|------|" >> "$REPORT"

for log in $GIT_LOGS; do
    if [ -f "$log" ]; then
        filename=$(basename "$log")
        size=$(ls -lh "$log" | awk '{print $5}')
        date=$(echo "$filename" | grep -oP '^\d{8}_\d{6}' | head -1)
        echo "| \`$filename\` | $size | $date |" >> "$REPORT"
        echo "  ✅ $filename ($size)"
    fi
done

echo "" >> "$REPORT"
echo "" >> "$REPORT"

echo ""
echo "📋 Search 4: Marketplace work..."
echo "---" | tee -a "$REPORT"
echo "### Marketplace Work" >> "$REPORT"
echo "" >> "$REPORT"

MARKET_LOGS=$(grep -l "gumroad\|upwork\|fiverr\|marketplace\|codester" "$ITERM2_DIR"/*.log 2>/dev/null | head -30)
MARKET_COUNT=$(echo "$MARKET_LOGS" | grep -c "\.log" 2>/dev/null || echo "0")
echo "**Files with marketplace work:** $MARKET_COUNT" >> "$REPORT"
echo "" >> "$REPORT"
echo "| File | Size | Date |" >> "$REPORT"
echo "|------|------|------|" >> "$REPORT"

for log in $MARKET_LOGS; do
    if [ -f "$log" ]; then
        filename=$(basename "$log")
        size=$(ls -lh "$log" | awk '{print $5}')
        date=$(echo "$filename" | grep -oP '^\d{8}_\d{6}' | head -1)
        echo "| \`$filename\` | $size | $date |" >> "$REPORT"
        echo "  ✅ $filename ($size)"
    fi
done

echo "" >> "$REPORT"
echo "" >> "$REPORT"

echo ""
echo "📋 Search 5: Reports and analysis..."
echo "---" | tee -a "$REPORT"
echo "### Reports and Analysis" >> "$REPORT"
echo "" >> "$REPORT"

REPORT_LOGS=$(grep -l "report\|analysis\|results\|summary" "$ITERM2_DIR"/*.log 2>/dev/null | head -30)
REPORT_COUNT=$(echo "$REPORT_LOGS" | grep -c "\.log" 2>/dev/null || echo "0")
echo "**Files with reports/analysis:** $REPORT_COUNT" >> "$REPORT"
echo "" >> "$REPORT"
echo "| File | Size | Date |" >> "$REPORT"
echo "|------|------|------|" >> "$REPORT"

for log in $REPORT_LOGS; do
    if [ -f "$log" ]; then
        filename=$(basename "$log")
        size=$(ls -lh "$log" | awk '{print $5}')
        date=$(echo "$filename" | grep -oP '^\d{8}_\d{6}' | head -1)
        echo "| \`$filename\` | $size | $date |" >> "$REPORT"
        echo "  ✅ $filename ($size)"
    fi
done

echo "" >> "$REPORT"
echo "" >> "$REPORT"

# Summary
echo "" >> "$REPORT"
echo "---" >> "$REPORT"
echo "" >> "$REPORT"
echo "## 📊 Summary" >> "$REPORT"
echo "" >> "$REPORT"
echo "| Category | Files | Value |" >> "$REPORT"
echo "|----------|-------|-------|" >> "$REPORT"
echo "| Python Sessions | $PYTHON_COUNT | MEDIUM |" >> "$REPORT"
echo "| AI Coding | $AI_COUNT | HIGH |" >> "$REPORT"
echo "| Git Operations | $GIT_COUNT | LOW |" >> "$REPORT"
echo "| Marketplace Work | $MARKET_COUNT | HIGH |" >> "$REPORT"
echo "| Reports/Analysis | $REPORT_COUNT | MEDIUM |" >> "$REPORT"

echo "" >> "$REPORT"
echo "" >> "$REPORT"
echo "## 🎯 Recommendations" >> "$REPORT"
echo "" >> "$REPORT"
echo "### KEEP These Files (Valuable Content)" >> "$REPORT"
echo "" >> "$REPORT"
echo "- AI coding sessions with important work" >> "$REPORT"
echo "- Marketplace work sessions" >> "$REPORT"
echo "- Sessions with important analysis results" >> "$REPORT"
echo "" >> "$REPORT"
echo "### DELETE These Files (Low Value)" >> "$REPORT"
echo "" >> "$REPORT"
echo "- Empty sessions (just startup messages)" >> "$REPORT"
echo "- Short sessions with no valuable content" >> "$REPORT"
echo "- Duplicate session logs" >> "$REPORT"
echo "" >> "$REPORT"
echo "## 💾 Safe Cleanup Commands" >> "$REPORT"
echo "" >> "$REPORT"
echo '```bash' >> "$REPORT"
echo '# Delete logs smaller than 1MB (likely empty/low value)' >> "$REPORT"
echo 'find /Users/steven/.iterm2 -name "*.log" -size -1M -delete' >> "$REPORT"
echo "" >> "$REPORT"
echo '# Delete logs older than 30 days' >> "$REPORT"
echo 'find /Users/steven/.iterm2 -name "*.log" -mtime +30 -delete' >> "$REPORT"
echo '```' >> "$REPORT"

echo ""
echo "======================================================================"
echo "✅ SEARCH COMPLETE!"
echo "======================================================================"
echo ""
echo "📄 Report saved: $REPORT"
echo ""
echo "Summary:"
echo "  Python sessions: $PYTHON_COUNT files"
echo "  AI coding: $AI_COUNT files"
echo "  Git operations: $GIT_COUNT files"
echo "  Marketplace work: $MARKET_COUNT files"
echo "  Reports/analysis: $REPORT_COUNT files"
