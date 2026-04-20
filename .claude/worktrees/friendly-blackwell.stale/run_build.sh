#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
exec uv run python build_portfolio_inventory.py "$@"
