# File index — complete mimic layout

| Path | Purpose |
|------|---------|
| `README.md` | Entry: what lives here vs `DEEPTUTOR_ROOT`. |
| `SOURCE_OF_TRUTH.md` | Canonical code path + refresh workflow. |
| `COMPONENT_INVENTORY.md` | Every major directory participating in runtime. |
| `ENV_KEYS.md` | `.env` keys aligned with `env_store.py`. |
| `RUNBOOK.md` | Commands: install, CLI smoke, full stack, Docker. |
| `flows/FLOWS_LOGIC.md` | Turn spine, registries, drift check, extras — logic clone. |
| `bundled/AGENTS.md` | Mirror: architecture + key files (agent contract). |
| `bundled/SKILL.md` | Mirror: agent-operable CLI/API commands. |
| `bundled/env.example` | Mirror: `.env.example` template. |
| `bundled/pyproject.toml` | Mirror: extras matrix & deps. |
| `bundled/docker-compose.yml` | Mirror: compose stack. |
| `bundled/Dockerfile` | Mirror: container build. |
| `bundled/README.md` | Explains bundled mirrors + sync script. |
| `scripts/set-root.sh` | Export `DEEPTUTOR_ROOT` (default `My-Deep-Proprietary`). |
| `scripts/install-editable.sh` | `pip install -e ".[$DEEP_EXTRAS]"` (default `server`). |
| `scripts/start-full-stack.sh` | Runs `$DEEPTUTOR_ROOT/scripts/start_web.py`. |
| `scripts/sync-bundled-from-root.sh` | Refreshes `bundled/` from checkout. |

**Not duplicated here:** the whole `deeptutor/` package tree — use **`MY_DEEP_PROPRIETARY`** (see `FUNDAMENTALS.md` §1).
