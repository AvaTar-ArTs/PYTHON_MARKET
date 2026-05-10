#!/usr/bin/env zsh
# Source from zsh:  source .../2Learn/mimic-scripts/set-root.zsh
# From bash:        source .../2Learn/mimic-scripts/set-root.sh
emulate -L zsh
local _here=${(%):-%x}
local _standalone_learn="$(cd "$(dirname "$_here")/.." && pwd)"
export LEARN_ROOT="${LEARN_ROOT:-${_standalone_learn}}"

if [[ ! -f "${LEARN_ROOT}/README.md" ]] || [[ ! -d "${LEARN_ROOT}/mimic-scripts" ]]; then
  print -u2 "2Learn: LEARN_ROOT=${LEARN_ROOT} missing README.md or mimic-scripts/ (wrong root?)"
  return 2
fi
