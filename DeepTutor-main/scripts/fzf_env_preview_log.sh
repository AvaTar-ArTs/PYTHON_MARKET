#!/usr/bin/env zsh
# Run from anywhere: logs current vs proposed fd/fzf-related comparisons for DeepTutor.
# Usage:
#   zsh scripts/fzf_env_preview_log.sh
#   LOGDIR=~/Desktop zsh scripts/fzf_env_preview_log.sh

set -eu
# Note: no pipefail — `fd | head` triggers SIGPIPE on fd; harmless for this report.

ROOT="${ROOT:-/Users/steven/PYTHON_MARKETPLACE_MASTER/DeepTutor-main}"
LOGDIR="${LOGDIR:-$HOME/iterm2}"
mkdir -p "$LOGDIR"
LOG="$LOGDIR/fzf-env-preview-$(date +%Y%m%d-%H%M%S).log"

cd "$ROOT" || { echo "Cannot cd to $ROOT"; exit 1; }

exec > >(tee "$LOG") 2>&1

echo "=========================================="
echo "fzf env preview log"
echo "generated: $(date -R)"
echo "cwd: $(pwd)"
echo "log file: $LOG"
echo "=========================================="
echo

have() { command -v "$1" >/dev/null 2>&1; }

echo "### toolchain"
have fd && fd --version || echo "fd: not found"
have fzf && fzf --version || echo "fzf: not found"
have bat && bat --version | head -1 || echo "bat: not found"
have eza && eza --version | head -1 || echo "eza: not found"
echo

echo "===== A) File picker — total file count ====="
echo "-- CURRENT (fd, max-depth 6, exclude .git) --"
fd --type f --hidden --follow --exclude .git --max-depth 6 2>/dev/null | wc -l | tr -d ' '
echo "-- PROPOSED (no depth cap, extra excludes) --"
fd --type f --hidden --follow \
  --exclude .git --exclude node_modules --exclude .venv \
  --exclude .next --exclude __pycache__ --exclude .pytest_cache \
  --exclude .mypy_cache --exclude dist --exclude build --exclude .DS_Store \
  2>/dev/null | wc -l | tr -d ' '
echo

echo "===== B) File picker — first 15 entries ====="
echo "-- CURRENT --"
fd --type f --hidden --follow --exclude .git --max-depth 6 2>/dev/null | head -15
echo "-- PROPOSED --"
fd --type f --hidden --follow \
  --exclude .git --exclude node_modules --exclude .venv \
  --exclude .next --exclude __pycache__ --exclude .pytest_cache \
  --exclude .mypy_cache --exclude dist --exclude build --exclude .DS_Store \
  2>/dev/null | head -15
echo

echo "===== C) Cd picker — dir counts ====="
printf "current dirs: "
fd --type d --hidden --follow --exclude .git --max-depth 6 2>/dev/null | wc -l | tr -d ' '
printf "proposed dirs: "
fd --type d --hidden --follow --max-depth 6 \
  --exclude .git --exclude node_modules --exclude .venv --exclude __pycache__ \
  2>/dev/null | wc -l | tr -d ' '
echo

echo "===== D) Noisiest prefix dirs (top 12) ====="
echo "-- CURRENT --"
fd --type f --hidden --follow --exclude .git --max-depth 6 2>/dev/null \
  | awk -F/ '{print $1"/"$2}' | sort | uniq -c | sort -rn | head -12
echo "-- PROPOSED --"
fd --type f --hidden --follow \
  --exclude .git --exclude node_modules --exclude .venv \
  --exclude .next --exclude __pycache__ --exclude .pytest_cache \
  --exclude .mypy_cache --exclude dist --exclude build --exclude .DS_Store \
  2>/dev/null \
  | awk -F/ '{print $1"/"$2}' | sort | uniq -c | sort -rn | head -12
echo

echo "===== E) Preview samples (no ANSI — readable in log files) ====="
if have bat && [[ -f pyproject.toml ]]; then
  echo "-- bat CURRENT-style (bat -n, first 12 lines) --"
  bat -n --color=never pyproject.toml 2>/dev/null | head -12
  echo "-- bat PROPOSED-style (line-range :500, first 12 lines) --"
  bat --style=numbers --color=never --line-range=:500 -- pyproject.toml 2>/dev/null | head -12
fi
echo

if have eza && [[ -d deeptutor ]]; then
  echo "-- eza CURRENT (deeptutor, first 12 lines) --"
  eza -la --color=never deeptutor 2>/dev/null | head -12
  echo "-- eza PROPOSED (group-dirs-first, first 15 lines) --"
  eza -la --color=never --group-directories-first deeptutor 2>/dev/null | head -15
fi
echo

echo "===== F) Your shell FZF_* exports (if interactive zsh sourced them) ====="
echo "(This script runs non-interactively — values below may be empty unless you export them.)"
echo "FZF_DEFAULT_COMMAND=${FZF_DEFAULT_COMMAND:-<unset in this script>}"
echo "See ~/.zshrc for live values."
echo

echo "=========================================="
echo "Done. Full transcript saved to:"
echo "$LOG"
echo "=========================================="
