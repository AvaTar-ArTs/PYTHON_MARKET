# DeepTutor runtime analysis (applied from tree review)

This document summarizes **how a standard DeepTutor repo root behaves**, derived from reading the codebase under a checkout such as:

`/Users/steven/Downloads/Compressed/DeepTutor-main`

Treat that path as **`DEEPTUTOR_ROOT`** below (your `deeptutor-mimic` or `My-Deep-Proprietary` root matches the same layout).

---

## 1. Install surface (`pyproject.toml`)

| Surface | Meaning |
|---------|---------|
| **Core** `[project]` | Base deps: pydantic, httpx, typer, aiosqlite, etc. |
| **`deeptutor`** script | Maps to `deeptutor_cli.main:main` — the Typer CLI. |
| **`.[cli]`** | RAG / LlamaIndex, document parsers, provider SDKs used by capabilities. |
| **`.[server]`** | `deeptutor[cli]` + FastAPI, uvicorn, websockets, auth, loguru, etc. |
| **`.[tutorbot]`** | Cron, heavier TutorBot stack on top of server. |

Local dev usually installs **`pip install -e ".[server]"`** (or the Setup Tour does the equivalent).

---

## 2. Two primary entry modes

### A. Web: launcher orchestrates backend + frontend

| Piece | Path / module | Role |
|-------|----------------|------|
| Launcher | `scripts/start_web.py` | Resolves **`PROJECT_ROOT`** = repo root (`Path(__file__).parent.parent`). Loads **`deeptutor.services.config.launch_settings.load_launch_settings`**: ports and UI language from **`.env`** (via `EnvStore`), with fallbacks to process env and defaults **8001** / **3782**. Spawns backend (uvicorn) and **`web/`** dev server (`npm run dev`), health-polls URLs, records PIDs under `data/user/settings/start_web_state.json`. |
| Backend process | `python -m deeptutor.api.run_server` → `deeptutor/api/run_server.py` | `chdir(project_root)`, `set_mode(RunMode.SERVER)`, **`get_backend_port(project_root)`**, then **`uvicorn.run("deeptutor.api.main:app", ...)`** with reload excludes for `data/`, `.venv`, `web/.next`, etc. |
| Frontend | `web/` (Next.js) | Separate Node process; talks to API over HTTP/WebSocket with CORS tuned for `FRONTEND_PORT` (default **3782**). |

### B. CLI: Typer app, capabilities as “agent-first” turns

| Piece | Path | Role |
|-------|------|------|
| Entry | `python -m deeptutor` → `deeptutor/__main__.py` → `deeptutor_cli.main:main` | |
| App | `deeptutor_cli/main.py` | **`RunMode.CLI`**, Typer sub-apps: `chat`, `kb`, `bot`, `session`, `notebook`, … and **`deeptutor run <capability>`** building a turn request and calling into **`deeptutor.app.DeepTutorApp`**. |

---

## 3. HTTP API composition (`deeptutor/api/main.py`)

**App factory:** `app = FastAPI(..., lifespan=lifespan)`.

**Lifespan startup (order matters for mental model):**

1. **`validate_tool_consistency()`** — capability manifests vs `ToolRegistry` (misconfiguration fails fast).
2. **`get_llm_client()`** — early LLM init so provider env is live.
3. **`EventBus.start()`** — async internal events.
4. **`get_tutorbot_manager().auto_start_bots()`** — optional TutorBot workers.
5. **`ping_pocketbase()`** — if PocketBase vars set.

**Cross-cutting before routers:**

- **`get_env_store().load()`** — pushes selected keys into **`os.environ`** early (auth, PocketBase).
- **Logging** via `deeptutor.logging.configure_logging`.
- **CORS** — explicit origins for `localhost` / `127.0.0.1` on `FRONTEND_PORT` (and optional `CORS_ORIGIN`).
- **Static mount** `/api/outputs` — **`SafeOutputStaticFiles`** whitelisted by **`path_service`** (not raw user dir exposure).

**Routers** (all under `/api/v1/...` except as noted; most gated by **`require_auth`** when `AUTH_ENABLED`):

- `auth` (public), `multi-user`, `solve`, `chat`, `question`, `knowledge`, `dashboard`, `co_writer`, `notebook`, `book`, `memory`, `sessions`, `question-notebook`, `settings`, `skills`, `system`, `plugins`, `agent-config`, `vision-solver`, `tutorbot`, `attachments` (`/api/attachments`), **`unified_ws`** (WebSocket; auth inside handler).

**Root GET `/`** returns a short JSON welcome (API probe).

---

## 4. Configuration spine

| Source | Used for |
|--------|----------|
| **`.env`** | LLM, embedding, ports, auth flags — canonical for launchers (`launch_settings`, `EnvStore`). |
| **`data/user/settings/interface.json`** | UI language and other front prefs (merged with `.env` for language in launch settings). |
| **Capability / tool YAML** | Loaded at import time in some routers — reason routers are imported **after** directory init in `main.py`. |

---

## 5. Mental model (one diagram)

```text
┌─────────────────────────────────────────────────────────────┐
│  DEEPTUTOR_ROOT (repo root: pyproject, .env, web/, scripts/) │
└─────────────────────────────────────────────────────────────┘
          │ start_web.py / run_server.py
          ▼
┌─────────────────────┐     WebSocket / REST    ┌──────────────┐
│ deeptutor.api.main  │ ◄──────────────────────►│  web/ (UI)   │
│ FastAPI + routers   │                         │  Next.js     │
└─────────────────────┘                         └──────────────┘
          │
          ├── services/ (config, llm, session, tutorbot, …)
          ├── runtime/ (modes, registries, tools)
          ├── capabilities / agents (feature verticals)
          └── deeptutor_cli/ (Typer, same core facades)
```

---

## 6. How to use this in `2Learn`

- When **learning** DeepTutor, keep notes in **`LEARNING_SCOPE.md`** keyed to sections above (e.g. “today: lifespan + auth router only”).
- When **debugging** a local run, start from **`start_web.py`** messages and **`deeptutor/api/main.py`** router list, then narrow to one router under `deeptutor/api/routers/`.
- Prefer **`My-Deep-Proprietary`** or **`deeptutor-mimic`** as the live tree; use Downloads as a **clean reference** for diffs.
