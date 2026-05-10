# Runbook — reproduce full DeepTutor behavior locally

## Preconditions

- Python **≥ 3.11**
- Node toolchain for **`web/`** (see repo `README.md` / `web/package.json` on `DEEPTUTOR_ROOT`)
- Optional: Docker for compose-based mimic

## One-time setup

```bash
cd ~/PYTHON_MARKETPLACE_MASTER/MY_SETUP/deeptutor-mimic
source scripts/set-root.sh
./scripts/install-editable.sh
test -f "$DEEPTUTOR_ROOT/.env" || cp bundled/env.example "$DEEPTUTOR_ROOT/.env"
# Edit .env: LLM_*, EMBEDDING_*, ports
```

Optional guided config:

```bash
python "$DEEPTUTOR_ROOT/scripts/start_tour.py"
```

## Verify framework contracts

```bash
source scripts/set-root.sh
cd "$DEEPTUTOR_ROOT"
deeptutor run chat "Say OK in one word." --format json
deeptutor kb list
```

If API install is correct, tool/capability drift is caught at server start — fix manifests before shipping changes.

## Full stack (browser UI + API)

Preferred upstream entry (manages backend + frontend env):

```bash
source ~/PYTHON_MARKETPLACE_MASTER/MY_SETUP/deeptutor-mimic/scripts/set-root.sh
python "$DEEPTUTOR_ROOT/scripts/start_web.py"
```

Or use **`./scripts/start-full-stack.sh`** from this mimic folder.

## API-only

```bash
source scripts/set-root.sh
cd "$DEEPTUTOR_ROOT"
deeptutor serve --port "${BACKEND_PORT:-8001}"
```

## Docker mimic

```bash
source scripts/set-root.sh
cd "$DEEPTUTOR_ROOT"
docker compose -f docker-compose.yml up --build
```

Bundled copies of **`docker-compose.yml`** and **`Dockerfile`** under `bundled/` are mirrors for offline reading; **live** compose should run from **`DEEPTUTOR_ROOT`** so build contexts resolve.

## TutorBot / channels

Install extras: `pip install -e ".[tutorbot]"` (and `[matrix]` if needed). Configure per repo docs — channel secrets live only in `.env`, never in `MY_SETUP`.
