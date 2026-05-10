# DeepTutor repository — layout, Mermaid flows, how-tos, examples

**Canonical copy:** [`~/Guides/DeepTutor-REPO_LAYOUT_FLOWS_AND_HOWTO.md`](file:///Users/steven/Guides/DeepTutor-REPO_LAYOUT_FLOWS_AND_HOWTO.md) — **full** narrative (env logic, Docker, HTTP map, turn lifecycle, tests taxonomy, extension playbook). Edit there first; this file is a short optional mirror beside `logo-ver2.png`, `README/`, `figs/`, `releases/`, `roster/`.

**Companion docs (repo root):** [`README.md`](../README.md), [`How-To.md`](../How-To.md), [`AGENTS.md`](../AGENTS.md), [`SKILL.md`](../SKILL.md), [`.env.example`](../.env.example).

For architecture depth (routers, orchestrator, capabilities), see [`DeepTutor-ARCHITECTURE_MAP_MERMAID_AND_EXPLORATION.md`](file:///Users/steven/PYTHON_MARKETPLACE_MASTER/Guides/DeepTutor-ARCHITECTURE_MAP_MERMAID_AND_EXPLORATION.md).

---

## Table of contents

1. [Topology — what lives where](#1-topology--what-lives-where)
2. [Root files (config, compliance, shipping)](#2-root-files-config-compliance-shipping)
3. [Dependency layers (extras)](#3-dependency-layers-extras)
4. [Runtime flows](#4-runtime-flows)
5. [Directory deep dive](#5-directory-deep-dive)
6. [How-tos (copy-paste)](#6-how-tos-copy-paste)
7. [Examples](#7-examples)

---

## 1. Topology — what lives where

```mermaid
flowchart TB
  subgraph root ["Repository root"]
    PP["pyproject.toml\nrequirements.txt"]
    ENV[".env.example\n.env.example_CN"]
    DC["docker-compose*.yml\nDockerfile\n.dockerignore"]
    META["AGENTS.md\nSKILL.md\nHow-To.md\nCONTRIBUTING.md…"]
  end

  subgraph py ["Python packages"]
    DT["deeptutor/"]
    CLI["deeptutor_cli/"]
  end

  subgraph ops ["Operations"]
    REQ["requirements/"]
    SCR["scripts/"]
    TST["tests/"]
  end

  subgraph ui ["Frontend"]
    WEB["web/\nNext.js"]
  end

  subgraph media ["Assets"]
    AS["assets/\n(logos, README/, figs/, releases/, roster/, optional mirror doc)"]
  end

  root --> py
  root --> ops
  root --> ui
  root --> media
  PP --> DT
  PP --> CLI
```

---

## 2. Root files (config, compliance, shipping)

| Path | Role |
|------|------|
| **`pyproject.toml`** | Package `deeptutor`, console script `deeptutor`, optional extras `[cli]`, `[server]`, `[tutorbot]`, `[matrix]`, `[math-animator]`, `[dev]`, `[all]`. |
| **`requirements.txt`** | Minimal/base pip pin; detailed slices under **`requirements/`**. |
| **`requirements/`** | Flat `.txt` lists aligned with extras (Docker/CI without resolving extras). |
| **`.env.example`** | Full env template (ports, LLM, embedding, search, auth, PocketBase). |
| **`.env.example_CN`** | Chinese-comment variant of env template. |
| **`Dockerfile`** | Container build for combined backend + frontend workflow. |
| **`docker-compose.yml`** | Build-from-source stack. |
| **`docker-compose.ghcr.yml`** | Pull prebuilt image from GHCR. |
| **`docker-compose.dev.yml`** | Developer-oriented compose overrides. |
| **`.dockerignore`** | Shrinks build context sent to Docker. |
| **`.gitignore`** | VCS ignores (venv, caches, local env). |
| **`.gitattributes`** | Line-ending and binary handling. |
| **`.pre-commit-config.yaml`** | Hooks (lint/format/security) for contributors. |
| **`.secrets.baseline`** | Detect-secrets baseline to reduce false positives. |
| **`AGENTS.md`** | Agent-native architecture: tools, capabilities, key Python paths. |
| **`SKILL.md`** | Operator/agent CLI recipe card. |
| **`How-To.md`** | Short phased local setup (venv, tour, manual, Docker). |
| **`CONTRIBUTING.md`**, **`Communication.md`**, **`CITATION.cff`**, **`LICENSE`** | Community, citation, license. |
| **`DeepTutor.code-workspace`** | VS Code / Cursor multi-root workspace helper. |

---

## 3. Dependency layers (extras)

```mermaid
flowchart BT
  BASE["Base deps\n(pyproject core)"]
  CLI["extra: cli\nLLM SDKs + RAG + parsers"]
  SRV["extra: server\nFastAPI + uvicorn + WS"]
  TB["extra: tutorbot\nchannels + MCP + cron…"]
  MX["extra: matrix\nmatrix-nio / libolm"]
  MA["extra: math-animator\nManim"]
  DV["extra: dev\npytest, pre-commit, bandit…"]

  BASE --> CLI
  CLI --> SRV
  SRV --> TB
  TB --> MX
  SRV --> DV
  TB --> MA
```

**Reading the diagram:** Install **only what you need**. Most local web users: **`pip install -e ".[server]"`**. Bots/channels: add **`[tutorbot]`**. Everything including dev tools: **`[all]`** (heavy).

---

## 4. Runtime flows

### 4.1 Single spine (conceptual)

```mermaid
flowchart LR
  EP["Entry:\nCLI / HTTP / WS"]
  APP["DeepTutorApp\nfacade"]
  OR["ChatOrchestrator"]
  CAP["Capability\n(chat, deep_solve, …)"]
  TOL["Tools\n(rag, web_search, …)"]

  EP --> APP --> OR --> CAP --> TOL
```

### 4.2 Local web boot (happy path)

```mermaid
sequenceDiagram
  participant Dev as Developer
  participant Venv as Python venv
  participant SW as scripts/start_web.py
  participant BE as FastAPI / uvicorn
  participant FE as Next.js dev

  Dev->>Venv: activate + pip install -e ".[server]"
  Dev->>FE: cd web && npm install
  Dev->>SW: python scripts/start_web.py
  SW->>BE: start backend (default 8001)
  SW->>FE: start frontend (default 3782)
  FE-->>Dev: open http://localhost:3782
```

### 4.3 Docker (GHCR image path)

```mermaid
flowchart LR
  ENV[".env filled"]
  CMP["docker compose\n-f docker-compose.ghcr.yml"]
  UP["up -d"]
  BR["Browser\n:3782"]

  ENV --> CMP --> UP --> BR
```

---

## 5. Directory deep dive

### `assets/`

| Subpath | Purpose |
|---------|---------|
| **`README/`** | Localized README fragments for GitHub/docs. |
| **`figs/`** | Figures for docs/marketing. |
| **`releases/`** | Release collateral. |
| **`roster/`** | Roster-related assets (see `scripts/generate_roster.py`). |
| **`logo-ver2.png`** | Brand logo. |
| **`REPO_LAYOUT_FLOWS_AND_HOWTO.md`** | Mirror of [`~/Guides/DeepTutor-REPO_LAYOUT_FLOWS_AND_HOWTO.md`](file:///Users/steven/Guides/DeepTutor-REPO_LAYOUT_FLOWS_AND_HOWTO.md). |

### `deeptutor/`

Core **Python application**: API routers, `app/` façade, `runtime/` orchestrator & registries, `core/` contracts (`UnifiedContext`, streaming), `capabilities/`, `tools/`, `services/`, `knowledge/`, optional `tutorbot/`, etc. Detailed router map: **`AGENTS.md`** + architecture atlas.

### `deeptutor_cli/`

Typer-based **`deeptutor`** command: `run`, `chat`, `kb`, `serve`, `start`, TutorBot/memory/session subcommands — see **`SKILL.md`**.

### `requirements/`

Pinned requirement lists mirroring **`pyproject.toml`** extras for reproducible Docker/CI installs.

### `scripts/`

Operator and maintainer scripts (high value):

| Script | Typical use |
|--------|-------------|
| **`start_tour.py`** | First-time guided setup (deps + `.env`). |
| **`start_web.py`** | Launch backend + frontend together. |
| **`stop_web.py`** | Stop processes started by start_web. |
| **`update.py`** | Safe git fast-forward update helper. |
| **`check_install.py`** | Environment sanity checks. |
| **`pb_setup.py`** | PocketBase sidecar helpers (when used). |
| **`migrate_*.py`** | Data/KB migrations. |
| **`test_llm_api.py`**, **`test_embedding.py`** | Smoke-test providers. |

### `tests/`

`pytest` suites mirroring packages (`tests/api`, `tests/capabilities`, …). Run from repo root after **`pip install -e ".[dev]"`** or equivalent.

### `web/`

Next.js UI; **`npm install`** then **`npm run dev`** (often orchestrated by **`start_web.py`**). Uses env vars for API base URL (see **`.env.example`** / README).

---

## 6. How-tos (copy-paste)

Assume **`cd /Users/steven/Downloads/Compressed/DeepTutor-main`** (or your clone path).

### First-time Python + Node

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[server]"
cd web && npm install && cd ..
cp .env.example .env
# Edit .env: LLM_* and (for RAG) EMBEDDING_*
```

### Guided tour instead

```bash
python scripts/start_tour.py
```

### Run full web stack

```bash
python scripts/start_web.py
```

### Run backend + frontend manually

```bash
# Terminal A
python -m deeptutor.api.run_server

# Terminal B
cd web && npm run dev -- -p 3782
```

### Docker (official image)

```bash
cp .env.example .env
# fill secrets
docker compose -f docker-compose.ghcr.yml up -d
```

### Pre-commit (contributors)

```bash
pip install pre-commit
pre-commit install
```

---

## 7. Examples

### CLI — one-shot capability

```bash
deeptutor run chat "Explain what a vector space is in two sentences."
deeptutor run deep_solve "Solve x^2 - 5x + 6 = 0" --tool rag --kb mykb
```

### CLI — interactive

```bash
deeptutor chat
```

### Knowledge base (after RAG configured)

```bash
deeptutor kb list
deeptutor kb create demo-kb --doc ./samples/example.pdf
```

### Tests

```bash
pytest tests/ -q --tb=short
```

### Provider smoke tests

```bash
python scripts/test_llm_api.py
python scripts/test_embedding.py
```

---

## Maintenance

When **directories are renamed** or **scripts added**, update the **canonical** [`~/Guides/DeepTutor-REPO_LAYOUT_FLOWS_AND_HOWTO.md`](file:///Users/steven/Guides/DeepTutor-REPO_LAYOUT_FLOWS_AND_HOWTO.md), then mirror here if you keep this copy.

1. Topology diagram and scripts table.
2. **[`AGENTS.md`](../AGENTS.md)** key files table if public contracts move.
