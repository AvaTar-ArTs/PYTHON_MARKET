# DeepTutor — suggested reading order (for `2Learn` study)

Use this as a **checklist** while exploring any checkout whose root matches upstream (e.g. Downloads, `deeptutor-mimic`, `My-Deep-Proprietary`). Check off files as you read; link each bullet to your local path under `$DEEPTUTOR_ROOT`.

---

## Tier 0 — ship and run (30 min)

1. **Root** `README.md` — features, install options A/B/C.
2. **`scripts/start_web.py`** (first ~120 lines) — how backend + frontend are spawned and ports resolved.
3. **`deeptutor/services/config/launch_settings.py`** — `.env` vs `interface.json` vs defaults.
4. **`.env.example`** — skim comments for `LLM_*`, `EMBEDDING_*`, ports.

---

## Tier 1 — request path (1–2 sessions)

5. **`deeptutor/api/run_server.py`** — uvicorn entry, reload excludes.
6. **`deeptutor/api/main.py`** — lifespan, CORS, static outputs, **`include_router`** list (your map of the HTTP surface).
7. **One vertical router** — e.g. `deeptutor/api/routers/chat.py` — see patterns: dependencies, pydantic models, service calls.

---

## Tier 2 — agent / capability spine (ongoing)

8. **`deeptutor/app/`** (facade, `DeepTutorApp`) — how CLI and server share orchestration.
9. **`deeptutor/runtime/`** — mode (`RunMode`), tool registry, capability registry (ties to `validate_tool_consistency` in lifespan).
10. **`deeptutor_cli/main.py`** — Typer structure and `deeptutor run` → `DeepTutorApp`.

---

## Tier 3 — depth by interest

| Interest | Next hops |
|----------|-----------|
| RAG / KB | `deeptutor/api/routers/knowledge.py`, `deeptutor/tools/rag_tool.py`, services under `deeptutor/services/` |
| TutorBot | `deeptutor/services/tutorbot/`, `deeptutor/api/routers/tutorbot.py` |
| Multi-user | `deeptutor/multi_user/`, `deeptutor/api/routers/auth.py` |
| Sessions / WS | `deeptutor/api/routers/unified_ws.py`, `deeptutor/services/session/` |

---

## Companion doc

See **`DEEPTUTOR_RUNTIME_ANALYSIS.md`** in this folder for the consolidated “how it works” summary without file-by-file pacing.
