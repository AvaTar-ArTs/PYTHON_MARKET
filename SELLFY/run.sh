#!/bin/bash
# SELLFY Marketplace Automation Runner
# =====================================

echo "=================================================="
echo "🔴 SELLFY Marketplace Automation"
echo "=================================================="
echo ""

# Check if script exists
if [ ! -f "sellfy_uploader.py" ]; then
    echo "❌ Uploader script not found!"
    exit 1
fi

# Run based on argument
case "$1" in
    run)
        echo "🚀 Running full automation..."
        python3 sellfy_uploader.py --run-all --batch-size 15
        ;;
    stats)
        echo "📊 Database Statistics:"
        python3 sellfy_uploader.py --stats
        ;;
    export)
        echo "📤 Exporting to CSV..."
        python3 sellfy_uploader.py --export-csv
        ;;
    help|*)
        echo "Usage:"
        echo "  ./run.sh run      - Run full automation"
        echo "  ./run.sh stats    - Show database stats"
        echo "  ./run.sh export   - Export to CSV"
        echo "  ./run.sh help     - Show this help"
        ;;
esac

echo ""
echo "=================================================="
