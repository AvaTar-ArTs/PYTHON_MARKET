#!/usr/bin/env bash
# Source from bash:  source .../2Learn/mimic-scripts/set-root.sh
# From zsh:          source .../2Learn/mimic-scripts/set-root.zsh
if [[ -z "${BASH_SOURCE[0]-}" ]]; then
  echo "2Learn set-root.sh: BASH_SOURCE unset (often zsh). Use mimic-scripts/set-root.zsh or: export LEARN_ROOT=<path-to-2Learn>" >&2
  return 2 2>/dev/null || exit 2
fi
_STANDALONE_LEARN="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export LEARN_ROOT="${LEARN_ROOT:-${_STANDALONE_LEARN}}"

if [[ ! -f "${LEARN_ROOT}/README.md" ]] || [[ ! -d "${LEARN_ROOT}/mimic-scripts" ]]; then
  echo "2Learn: LEARN_ROOT=${LEARN_ROOT} missing README.md or mimic-scripts/ (wrong root?)" >&2
  return 2 2>/dev/null || exit 2
fi
