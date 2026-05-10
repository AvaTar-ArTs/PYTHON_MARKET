# DeepTutor tree focus — upstream vs My-Deep-Proprietary

Date: 2026-05-09

**Upstream root:** `/Users/steven/Downloads/Compressed/DeepTutor-main`  
**Proprietary root:** `/Users/steven/PYTHON_MARKETPLACE_MASTER/My-Deep-Proprietary`

This note focuses only on the paths you listed: product subtrees, layered requirements, tooling, frontend, tests, root hygiene files, and how **`My-Deep-Proprietary`** relates.

---

## Parity snapshot (verified with `diff -rq`)

| Scope | Result |
|-------|--------|
| `deeptutor/` | **Identical** (recursive content vs upstream snapshot). |
| `deeptutor_cli/` | **Identical.** |
| `requirements/` | **Identical.** |
| `scripts/` | **Identical.** |
| `tests/` | **Identical.** |
| `web/` | **Identical.** |
| `assets/` | **Only delta:** upstream contains macOS `.DS_Store`; proprietary tree does not. All tracked-style assets (README locales, `releases/`, `figs/`, `roster/*.svg`) match. |
| Listed root files (`.dockerignore`, `.env.example`, `.env.example_CN`, `.gitattributes`, `.gitignore`, `.pre-commit-config.yaml`, `.secrets.baseline`, `AGENTS.md`, `CITATION.cff`, `Communication.md`, `CONTRIBUTING.md`, `DeepTutor.code-workspace`, `docker-compose*.yml`, `Dockerfile`, `LICENSE`, `pyproject.toml`, `README.md`, `requirements.txt`, `SKILL.md`) | **Byte-identical** pairwise (`cmp`) on this machine at review time. |

**Proprietary-only additions** (expected overlay):

- `AVA-TAR-OVERLAY.md` — placement and licensing reminder.
- `NOTICE-THIRD-PARTY.md` — third-party / mixed-license notes.
- `docs/private/` — proprietary annex (`LICENSE-AvaTar-ArTs-PROPRIETARY.txt`, `README-AvaTar-ArTs-ORIGINAL.md`, `.gitkeep`).
- `packages/proprietary/` — placeholder for closed extensions (`README.md`).
- `.github/` — present on proprietary tree from replication policy (upstream may or may not ship the same; treat as normal drift if CI workflows differ after refresh).

---

## Role of each subtree (upstream semantics)

### `assets/`

Marketing and documentation assets: multilingual README fragments under `README/`, release notes under `releases/`, figures (`figs/`), GitHub roster SVGs (`roster/`). Not imported by the Python runtime in the hot path; useful for repo presentation and changelog continuity.

### `deeptutor/` (Python package)

Core product code: **`api`** (FastAPI), **`runtime`** (orchestrator, bootstrap), **`core`** / **`tools`** / **`knowledge`** (RAG and capabilities), **`agents`**, **`tutorbot`**, **`multi_user`**, **`services`**, **`config`**, **`logging`**, etc. Install target name **`deeptutor`** in `pyproject.toml`; extras **`cli`**, **`server`**, **`tutorbot`** mirror split requirements — see `requirements/` below.

### `deeptutor_cli/` (Typer CLI)

Console entry wired via `[project.scripts] deeptutor = deeptutor_cli.main:main`. Subcommands surface chat, KB, bots, providers, sessions (`chat.py`, `kb.py`, `bot.py`, `provider_cmd.py`, `session_cmd.py`, …).

### `requirements/`

Layer files consumed by Docker/docs and kept in sync with `pyproject.toml` optional dependency groups: **`cli.txt`**, **`server.txt`**, **`tutorbot.txt`**, plus **`dev.txt`**, **`matrix.txt`**, **`math-animator.txt`**. Use these when reproducing exact CI or container builds without resolving extras mentally.

### `scripts/`

Operational helpers: install checks, KB migration, prompt audits, web tour, embedding/LLM smoke tests, user-data migration, roster generation, etc. Entry points for operators more than library consumers.

### `tests/`

Pytest tree mirroring package layout (`api`, `runtime`, `knowledge`, …). Guards regressions across Python versions (project declares `>=3.11`).

### `web/`

Next.js application: `app/`, `components/`, `features/`, `i18n`/`locales`, Playwright config, Tailwind/ESLint. Consumes the backend API/WebSocket contracts documented in server code.

---

## Root files you listed (why they matter)

| Artifact | Role |
|----------|------|
| `.dockerignore` / `Dockerfile` / `docker-compose*.yml` | Multi-mode deployment (dev, GHCR, default); defines service topology vs local CLI. |
| `.env.example` / `.env.example_CN` | Required keys template (providers, DB, optional channels) — **never** commit real `.env`. |
| `.gitattributes` / `.gitignore` | Line endings and artifact exclusion (large caches, local secrets). |
| `.pre-commit-config.yaml` / `.secrets.baseline` | Hook + detect-secrets baseline for CI hygiene. |
| `AGENTS.md` | Agent/tooling guidance for contributors (verify on disk vs docs: some trees mention paths not yet present). |
| `CITATION.cff` | Academic citation metadata. |
| `Communication.md` / `CONTRIBUTING.md` | Community and contribution expectations. |
| `DeepTutor.code-workspace` | Minimal VS Code/Cursor workspace pointer. |
| `LICENSE` | **Apache-2.0** for upstream body — keep visible in proprietary replica. |
| `pyproject.toml` | Package metadata, **`deeptutor`** console script, optional dependency groups. |
| `README.md` | Project narrative and quickstart (often ahead of or behind release tags — reconcile when forking). |
| `requirements.txt` | Top-level pin or umbrella; cross-check with `requirements/*.txt` for installs. |
| `SKILL.md` | Skills-style instructions for agent platforms that load repo-local skill files. |

---

## `My-Deep-Proprietary` in this picture

- **Body:** Same shipping surface as upstream for all paths above (verified identical for code/docs subtrees aside from `.DS_Store`).
- **Annex:** `docs/private/` and `packages/proprietary/` hold **your** layered license and future closed code; they do not replace Apache terms for copied DeepTutor files.
- **Operational overlay:** `AVA-TAR-OVERLAY.md` records replication and marketplace placement; refresh via `rsync` from upstream when you intentionally absorb upstream changes — then re-run a parity check:

```bash
ROOT=/Users/steven/Downloads/Compressed/DeepTutor-main
PRO=/Users/steven/PYTHON_MARKETPLACE_MASTER/My-Deep-Proprietary
for p in assets deeptutor deeptutor_cli requirements scripts tests web; do
  echo "==== $p ===="
  diff -rq "$ROOT/$p" "$PRO/$p" || true
done
```

---

## Suggested next actions (fork owner)

1. **Refresh policy:** Document upstream SHA or tag in `docs/private/UPSTREAM-PINS.md` when you adopt this workflow (file may not exist yet — add when pinning).
2. **`.github/`:** Diff workflows between upstream zip and proprietary after each rsync; merge intentional changes.
3. **`AGENTS.md` vs tree:** Spot-check claimed directories (e.g. plugins) exist in **your** checkout before automation relies on them.

---

*Broader repo map:* see `DOCUMENTATION/DEEPTUTOR-REPOSITORY-INDEX.md`. *Architecture thesis:* `DOCUMENTATION/DEEPTUTOR-TECHNICAL-ANALYSIS-EXPANDED.md`. *Mermaid / flow diagrams:* `Guides/DeepTutor-ARCHITECTURE_MAP_MERMAID_AND_EXPLORATION.md`.
