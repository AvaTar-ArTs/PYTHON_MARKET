# `2Learn` — standalone layout

**Purpose:** isolate **learning**, **notes**, and **small experiments** that should not live inside `deeptutor-mimic/` (upstream-shaped app tree) or `My-Deep-Proprietary/` (canonical product).

**Default:** treat **`LEARN_ROOT`** as **this directory** (`2Learn/`). Override only when you intentionally point at another checkout:

```bash
export LEARN_ROOT=/path/to/other/learn-tree
```

## Folder map (everything under `2Learn/`)

| Directory / file | Role |
|------------------|------|
| `courses/`, `labs/`, `notes/`, `snippets/` | Your learning content (see each `README.md`). |
| `templates/` | Copy-paste session and weekly templates. |
| `flows/` | DeepTutor runtime analysis + reading order + `LEARNING_SCOPE.md`. |
| `checklists/` | Repeatable procedures (e.g. local smoke after upgrade). |
| `journal/` | Optional dated log. |
| `references/` | URLs and **example** path tables (`paths.example.md`). |
| `assets/` | Small diagrams you commit. |
| `resources/` | Large files — document location; often not in git. |
| `private/` | Secrets — **gitignored** except `private/README.md`. |
| `.gitignore` | Keeps `private/` and `.env` out of commits. |
| `RUNBOOK.md`, `CHANGELOG.md` | Ops and hub history. |

## What goes here

| OK here | Prefer elsewhere |
|---------|-------------------|
| Course outlines, spaced-repetition decks, study checklists | Shipping DeepTutor code → `My-Deep-Proprietary/` |
| Scratch scripts, tiny demos without their own repo | Full app mirror → `deeptutor-mimic/` |
| Links and indexes to [`../../Guides/`](../../Guides/) (sibling of `MY_SETUP`) | Large binaries unless you accept git weight |

## Bundled `MY_SETUP` additions (parallel to mimic)

| Path | Role |
|------|------|
| `mimic-scripts/set-root.sh` / `set-root.zsh` | Export `LEARN_ROOT` (default: this folder); bash vs zsh entrypoints. |
| `flows/LEARNING_SCOPE.md` | Optional: learning goals and review cadence. |
| `flows/DEEPTUTOR_RUNTIME_ANALYSIS.md` | How DeepTutor runs (from codebase review); use with `DEEPTUTOR_ROOT` checkout. |
| `flows/DEEPTUTOR_READING_ORDER.md` | Suggested file reading order for study sessions. |
| `INDEX.md`, `How-To.md`, `README.md` | Hub docs. |

## Typical commands

```bash
cd ~/PYTHON_MARKETPLACE_MASTER/MY_SETUP/2Learn
source mimic-scripts/set-root.sh   # bash; zsh: source mimic-scripts/set-root.zsh
echo "$LEARN_ROOT"
```

DeepTutor runtime commands do **not** start from here unless you add your own wrappers.
