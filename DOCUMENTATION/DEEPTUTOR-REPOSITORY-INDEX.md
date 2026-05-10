# DeepTutor repository — deep-dive index and usage map

**Root:** `/Users/steven/Downloads/Compressed/DeepTutor-main`  
**Output location (this file):** `/Users/steven/PYTHON_MARKETPLACE_MASTER/DOCUMENTATION/DEEPTUTOR-REPOSITORY-INDEX.md`  
**Hub navigation:** `~/AvaTar-ArTs/projects/PYTHON_MARKETPLACE_MASTER/DOCUMENTATION/DEEPTUTOR-REPOSITORY-INDEX.md`  
**Purpose:** Index every path you listed — what it contains, how it is **used** at runtime or in docs/tooling, and where **functions/commands** enter the system.

---

## Table of contents

1. [Repository root files](#1-repository-root-files)
2. [`assets/`](#2-assets)
3. [`deeptutor/` (Python package)](#3-deeptutor-python-package)
4. [`deeptutor_cli/`](#4-deeptutor_cli)
5. [`My-Deep/`](#5-my-deep)
6. [`requirements/` and `requirements.txt`](#6-requirements-and-requirementstxt)
7. [`scripts/`](#7-scripts)
8. [`tests/`](#8-tests)
9. [`web/`](#9-web)
10. [Docker & Compose](#10-docker--compose)
11. [Dotfiles & CI hygiene](#11-dotfiles--ci-hygiene)
12. [Cross-reference: “who calls whom”](#12-cross-reference-who-calls-whom)

---

## 1. Repository root files

| File | Role | How it is used |
|------|------|----------------|
| **`LICENSE`** | Apache License 2.0 full text | Legal distribution terms for the project. |
| **`README.md`** | Primary user documentation | Points at `assets/logo-ver2.png`, localized READMEs under `assets/README/`, and many screenshots under `assets/figs/`. |
| **`AGENTS.md`** | Agent/human architecture guide | Describes orchestrator, tools, capabilities, key paths — onboarding for coding agents. |
| **`SKILL.md`** | CLI-oriented skill doc | Consumed conceptually by AI clients; documents `deeptutor` commands, `start_tour.py`, install extras. |
| **`CONTRIBUTING.md`** | Contribution workflow | Branching, standards, PR expectations for contributors. |
| **`Communication.md`** | Community entry | WeChat/Feishu QR via external GitHub-hosted image. |
| **`CITATION.cff`** | Citation metadata | Academic attribution; references arXiv:2604.26962 and author list. |
| **`pyproject.toml`** | Package definition & tool config | `deeptutor` / `deeptutor_cli` packages, extras `[cli|server|tutorbot|matrix|math-animator|dev|all]`, Ruff/Black/pytest/mypy/bandit. |
| **`requirements.txt`** | Docker/CI pip anchor | Includes **`-r requirements/tutorbot.txt`** → full server + TutorBot stack. |
| **`DeepTutor.code-workspace`** | VS Code / Cursor workspace | Single-folder workspace `{ "path": "." }` — minimal multi-root stub. |

---

## 2. `assets/`

### 2.1 Index

| Path | Contents | Used by |
|------|-----------|---------|
| **`logo-ver2.png`** | Product logo | Root `README.md`, localized `assets/README/README_*.md` (relative paths). |
| **`README/`** | Ten localized README markdown files (`README_CN.md`, `README_JA.md`, …) | Linked from main `README.md` for i18n documentation (not the Next.js app i18n — separate system). |
| **`figs/`** | PNG/SVG diagrams and UI screenshots | Embedded in `README.md` and mirrored in localized READMEs: architecture, chat, co-writer, book, knowledge, memory, TutorBot, CLI, multi-user. |
| **`releases/`** | Version-marked markdown snippets (e.g. `ver1-0-3.md`, beta notes) | Historical / changelog-style artifacts supporting release narrative. |
| **`roster/`** | `stargazers.svg`, `forkers.svg` | README social proof; generated via `scripts/generate_roster.py`. |

### 2.2 Runtime coupling

- **Not imported by Python app code** for core logic — these are **documentation and marketing artifacts**.
- **Pre-commit** excludes certain binary-heavy patterns under `assets/roster` for whitespace hooks (see `.pre-commit-config.yaml`).

### 2.3 Regeneration

- **`generate_roster.py`** refetches GitHub API data and writes SVGs into **`assets/roster/`** (script uses relaxed SSL context for macOS compatibility — note if hardening).

---

## 3. `deeptutor/` (Python package)

### 3.1 Entry points

| Mechanism | Location | Behavior |
|-----------|----------|----------|
| **`python -m deeptutor`** | `deeptutor/__main__.py` | Delegates to `deeptutor_cli.main:main()` — same as `deeptutor` console script. |
| **FastAPI app** | `deeptutor.api.main:app` | Uvicorn target (`deeptutor serve`, Docker `uvicorn deeptutor.api.main:app`). |
| **Facade (programmatic)** | `deeptutor.app` (`DeepTutorApp`) | Used by CLI `run` / turn execution paths. |

### 3.2 Top-level package directories (index)

| Directory | Responsibility |
|-----------|------------------|
| **`api/`** | FastAPI app, routers (`chat`, `knowledge`, `unified_ws`, …), utilities (progress, task logs). |
| **`runtime/`** | `ChatOrchestrator`, registries, bootstrap builtin capabilities/tools, `RunMode`. |
| **`core/`** | `UnifiedContext`, `StreamBus`, tool/capability protocols, stream event types, config helpers. |
| **`capabilities/`** | Built-in capability implementations (`chat`, `deep_solve`, `deep_question`, `deep_research`, `math_animator`, `visualize`, internal helpers). |
| **`tools/`** | Built-in tools (`rag`, `web_search`, `code_execution`, …), vision/GeoGebra, question utilities. |
| **`agents/`** | Staged agent pipelines for chat, solve, research, math animator, notebook, question, vision_solver, etc. |
| **`services/`** | LLM, embedding, RAG, config, session stores, search, memory, notebook, skills, TutorBot manager, auth, paths, storage, setup, PocketBase client, model selection, prompts. |
| **`tutorbot/`** | Agent loop, channels (Telegram, Slack, Matrix, …), providers, skills bundles, cron, session adapters. |
| **`knowledge/`** | Knowledge base manager, indexing, progress, naming, add_documents. |
| **`multi_user/`** | Identity, grants, scoped access, router for multi-user API. |
| **`book/`**, **`co_writer/`** | Book engine and co-writer storage/editor agents. |
| **`logging/`** | Configuration, loguru bridge, stats, adapters (e.g. LlamaIndex). |
| **`events/`** | Global event bus for internal coordination. |
| **`config/`** | Schema, defaults, accessors for packaged defaults. |
| **`utils/`** | JSON parsing, document extract/validate, network circuit breaker, config manager. |
| **`app/`** | Application façade used from CLI. |

### 3.3 Prompts and YAML (not a separate top-level dir)

- Agent prompts live under **`deeptutor/agents/`** (YAML trees). Maintained with **`scripts/audit_prompts.py`** and **`scripts/sync_prompts_from_en.py`**.

---

## 4. `deeptutor_cli/`

Typer application: console script **`deeptutor`** → `deeptutor_cli.main:main`.

### 4.1 Command tree (typer sub-apps)

| Module | `register(app)` | Typical commands / purpose |
|--------|-----------------|----------------------------|
| **`main.py`** | Core app | `run`, `start`, `serve`; mounts all sub-typers below. |
| **`chat.py`** | `chat` | Interactive REPL / chat modes. |
| **`kb.py`** | `kb` | Knowledge base CRUD / listing. |
| **`memory.py`** | `memory` | Memory inspection / management. |
| **`plugin.py`** | `plugin` | Plugin listing. |
| **`config_cmd.py`** | `config` | Config introspection. |
| **`session_cmd.py`** | `session` | Shared session management. |
| **`notebook.py`** | `notebook` | Notebook / imported markdown records. |
| **`provider_cmd.py`** | `provider` | OAuth / provider login flows. |
| **`book.py`** | `book` | BookEngine CLI. |
| **`bot.py`** | `bot` | TutorBot instances. |
| **`common.py`** | — | Shared helpers: `build_turn_request`, `run_turn_and_render`, `maybe_run`. |

### 4.2 Key commands (behavioral)

- **`deeptutor run <capability> <message>`** — Builds `UnifiedContext` via `build_turn_request`, runs `DeepTutorApp` turn pipeline, renders Rich or JSON (`--format`).
- **`deeptutor start`** — `subprocess` → `scripts/start_web.py` (backend + frontend launcher).
- **`deeptutor serve`** — `uvicorn.run("deeptutor.api.main:app", …)`; on Windows sets `ProactorEventLoopPolicy` for subprocess compatibility.

---

## 5. `My-Deep/`

**State in this checkout:** Empty directory (only `.` / `..`).  
**Use:** Not part of upstream functional layout; safe to treat as **local placeholder** or remove to avoid confusion. Your AvaTar proprietary work lives under **`~/PYTHON_MARKETPLACE_MASTER/My-Deep-Proprietary`** (hub: `~/AvaTar-ArTs/projects/my-deep-proprietary`), not this folder.

---

## 6. `requirements/` and `requirements.txt`

### 6.1 Chain

```
requirements.txt  →  -r requirements/tutorbot.txt
tutorbot.txt      →  -r server.txt
server.txt        →  -r cli.txt
cli.txt           →  pinned core + CLI stack (+ comments to mirror pyproject)
```

Additional standalone fragments:

| File | Mirrors `pyproject` extra |
|------|---------------------------|
| **`matrix.txt`** | `[project.optional-dependencies].matrix` |
| **`math-animator.txt`** | `[project.optional-dependencies].math-animator` |
| **`dev.txt`** | `[project.optional-dependencies].dev` |

### 6.2 Why files exist

Docker and CI stages sometimes install from **`requirements/*.txt`** before full setuptools metadata is wired — comments in each file demand **keeping in sync** with `pyproject.toml`.

---

## 7. `scripts/`

| Script | Primary function |
|--------|------------------|
| **`_cli_kit.py`** | Shared CLI UX: banners, colors, `configure_text_streams`, logging helpers — imported by `start_web.py`, `start_tour.py`, etc. |
| **`start_web.py`** | Launches backend + frontend from launch settings; tracks PIDs in `data/user/settings/start_web_state.json`; readiness polling via HTTP. |
| **`stop_web.py`** | Thin wrapper: imports `stop_recorded_processes` from `start_web.py`. |
| **`start_tour.py`** | Interactive setup wizard: writes `.env` from `.env.example`, configures providers, interface settings, locale detection. |
| **`check_install.py`** | Dependency / environment diagnostic for support. |
| **`update.py`** | Conservative git fetch / fast-forward updater with confirmation. |
| **`migrate_user_data.py`** | Moves legacy paths into `data/user` layout. |
| **`migrate_kb.py`** | Imports external KBs into DeepTutor storage + `kb_config.json`; optional test query and item extraction. |
| **`pb_setup.py`** | Idempotent PocketBase collection bootstrap (requires admin env vars). |
| **`generate_roster.py`** | Fetches GitHub stats/avatars; writes **`assets/roster/*.svg`**. |
| **`audit_prompts.py`** | YAML prompt key parity across `deeptutor/agents` locale trees; optional `--fail` for CI. |
| **`sync_prompts_from_en.py`** | Structural sync from English prompts to zh/cn with TODO placeholders (does not auto-translate). |
| **`test_llm_api.py`** | Async smoke test against configured LLM endpoint (`httpx`). |
| **`test_embedding.py`** | Async smoke test against embedding endpoint. |

---

## 8. `tests/`

### 8.1 Topology

Top-level buckets mirror product seams:

- **`api/`** — HTTP routers, auth, WebSocket unified runtime.
- **`services/`** — LLM, embedding, RAG, config, session, memory, tutorbot, search, notebook, etc.
- **`agents/`**, **`capabilities/`**, **`tools/`**, **`knowledge/`**, **`book/`**, **`cli/`**, **`core/`**, **`logging/`**, **`multi_user/`**, **`scripts/`**, **`utils/`**.

### 8.2 Shared fixtures

- **`conftest.py`** — Pytest fixtures: `StreamBus`, `minimal_context`, `rich_context`, capability test doubles, etc.

### 8.3 Usage

- Run via **`pytest`** (see `[tool.pytest.ini_options]` in `pyproject.toml`).
- CI: `.github/workflows/tests.yml` gates merges on paths touching `deeptutor/**`, `deeptutor_cli/**`, `tests/**`, requirements, `pyproject.toml`.

---

## 9. `web/`

Next.js application (`package.json` name **`opentutor-web`**).

### 9.1 High-level layout

| Path | Role |
|------|------|
| **`app/`** | App Router: `(workspace)`, `(admin)`, `(auth)`, `(utility)`, `api/` routes, `layout.tsx`, `globals.css`. |
| **`components/`** | React components. |
| **`context/`** | React context providers. |
| **`hooks/`** | Client hooks. |
| **`lib/`** | Shared TS utilities. |
| **`i18n/`**, **`locales/`** | Internationalization for the product UI (distinct from `assets/README/*.md`). |
| **`features/`** | Feature-oriented modules. |
| **`public/`** | Static assets served by Next. |
| **`scripts/`** | Node scripts (i18n parity, route budgets, node tests). |
| **`tests/`** | Frontend/tests (incl. Playwright per `playwright.config.ts`). |
| **`next.config.js`**, **`tailwind.config.js`**, **`middleware.ts`** | Framework wiring. |

### 9.2 Relation to `assets/`

- Marketing screenshots live under repo **`assets/figs`** for GitHub README.
- Product UI assets primarily under **`web/public`** and TS Bundler paths — do not assume README images ship inside the Next bundle unless imported.

---

## 10. Docker & Compose

| File | Role |
|------|------|
| **`Dockerfile`** | Multi-stage: Next standalone build + Python deps + supervisord (backend uvicorn + frontend `server.js`); runtime `sed` injects API base; entrypoint initializes dirs. |
| **`docker-compose.yml`** | Production-oriented: PocketBase sidecar + `deeptutor` service; env file; volume mounts for `data/user`, `memory`, `knowledge_bases`; documents `NEXT_PUBLIC_API_BASE_EXTERNAL`. |
| **`docker-compose.dev.yml`** | Override: `development` image target, RO mounts for `deeptutor`, `deeptutor_cli`, `scripts`, selective `web/` subtrees. |
| **`docker-compose.ghcr.yml`** | Pull **`ghcr.io/hkuds/deeptutor`** instead of local build; no PocketBase service in the snippet you use — slimmer deploy path. |

---

## 11. Dotfiles & CI hygiene

| File | Role |
|------|------|
| **`.dockerignore`** | Shrinks build context: excludes `.git`, most `*.md`, `data/`, `node_modules`, `.next`, etc.; keeps `.env.example` as exception pattern. |
| **`.env.example`** | Full annotated template: ports, LLM, embedding URLs, search, auth, PocketBase, storage — primary reference for operators. |
| **`.env.example_CN`** | Chinese-language counterpart for the same variable set. |
| **`.gitattributes`** | Forces LF on Docker, compose, shell, YAML, JSON, etc. — cross-platform consistency. |
| **`.gitignore`** | Ignores `data/`, `node_modules`, `.next`, env files (except `.env.example`), caches, etc. |
| **`.pre-commit-config.yaml`** | Hooks: whitespace, YAML/JSON merge checks, Ruff + format (soft fail option), Prettier for `web/`, detect-secrets with baseline, Bandit, mypy (scoped excludes). |
| **`.secrets.baseline`** | Baseline for `detect-secrets` — expected false positives pinned. |

---

## 12. Cross-reference: “who calls whom”

```
User / CI
  ├─ deeptutor CLI ──► deeptutor_cli.main ──► DeepTutorApp / orchestrator
  ├─ python -m deeptutor ──► same as CLI
  ├─ uvicorn deeptutor.api.main:app ──► FastAPI routers ──► services ──► agents/tools
  ├─ scripts/start_web.py ──► subprocess uvicorn + next dev/build
  ├─ scripts/start_tour.py ──► writes .env + settings JSON
  ├─ Docker entrypoint ──► supervisord ──► start-backend.sh + start-frontend.sh
  └─ pytest ──► tests/* ──► imports deeptutor internals

README consumers
  └─ GitHub renders markdown ──► assets/logo-ver2.png, assets/figs/*, assets/README/*
```

---

## Document control

| Field | Value |
|-------|--------|
| Generated | 2026-05-09 |
| Scope | Paths explicitly requested by user + functional usage map |
| Maintainer | Refresh when upstream adds dirs (e.g. plugins) or renames scripts |

---

*End of repository index.*
