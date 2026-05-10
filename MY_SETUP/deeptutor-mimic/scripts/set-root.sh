#!/usr/bin/env bash
# shellcheck disable=SC2034
# Source me:  source /path/to/scripts/set-root.sh
_DEFAULT_ROOT="${HOME}/PYTHON_MARKETPLACE_MASTER/My-Deep-Proprietary"
export DEEPTUTOR_ROOT="${DEEPTUTOR_ROOT:-${_DEFAULT_ROOT}}"

if [[ ! -f "${DEEPTUTOR_ROOT}/pyproject.toml" ]]; then
  echo "deeptutor-mimic: DEEPTUTOR_ROOT=${DEEPTUTOR_ROOT} missing pyproject.toml" >&2
  echo "Set DEEPTUTOR_ROOT to your full DeepTutor checkout (e.g. My-Deep-Proprietary)." >&2
  return 2 2>/dev/null || exit 2
fi
