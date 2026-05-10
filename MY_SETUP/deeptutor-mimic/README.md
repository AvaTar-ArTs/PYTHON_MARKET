# DeepTutor functional mimic — everything in `MY_SETUP`

This folder is the **single bundle** for reproducing DeepTutor’s **behavior, flows, and runtime contract** from your marketplace workspace. It contains:

| Piece | Location |
|-------|----------|
| **Canonical runnable tree** (Python + web + scripts) | `PYTHON_MARKETPLACE_MASTER/My-Deep-Proprietary` — set `DEEPTUTOR_ROOT` or use defaults in `scripts/set-root.sh`. |
| **Agent-native contract** (tools, capabilities, entrypoints) | `bundled/AGENTS.md` (mirror of repo `AGENTS.md`). |
| **Agent-operable CLI/API skill** | `bundled/SKILL.md`. |
| **Environment template** | `bundled/env.example` (mirror of repo `.env.example`). |
| **Packaging / Docker mirrors** | `bundled/pyproject.toml`, `bundled/docker-compose.yml`, `bundled/Dockerfile`. |
| **Logic & architecture prose** | `flows/FLOWS_LOGIC.md`, `COMPONENT_INVENTORY.md`. |
| **Operational steps** | `RUNBOOK.md`, `ENV_KEYS.md`. |
| **Bootstrap** | `scripts/*.sh`. |

**Important:** The **`deeptutor/` Python package is not duplicated here** (that would triple-maintain the same code). Functional mimicry requires **one** editable checkout; this bundle documents it, mirrors stable specs, and runs commands against `DEEPTUTOR_ROOT`.

---

## Quick start

```bash
cd ~/PYTHON_MARKETPLACE_MASTER/MY_SETUP/deeptutor-mimic
source scripts/set-root.sh      # exports DEEPTUTOR_ROOT
./scripts/install-editable.sh   # pip install -e ".[server]" from root
cp bundled/env.example "$DEEPTUTOR_ROOT/.env"   # then edit secrets
python "$DEEPTUTOR_ROOT/scripts/start_tour.py"  # optional first-time wizard
./scripts/start-full-stack.sh   # or: deeptutor serve / start_web per RUNBOOK
```

Deep architecture diagrams and exploration notes remain in **`Guides/DeepTutor-ARCHITECTURE_MAP_MERMAID_AND_EXPLORATION.md`** (cross-linked from `flows/FLOWS_LOGIC.md`).

Full file listing of this mimic folder: **[INDEX.md](./INDEX.md)**.
