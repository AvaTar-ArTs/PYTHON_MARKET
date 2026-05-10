# DeepTutor — How-To (local setup)

**Using-superpowers:** Treat this as a **structured walkthrough** (clear phases, no guessing). Steps match the repo’s own **Get Started** flow in [`README.md`](./README.md) (**Option A** / **Option B** / **Option C**), adapted so **your tree can live at** `/Users/steven/Downloads/Compressed/DeepTutor-main` (or any clone — use `cd` to your root).

**Reuse elsewhere:** Same phase pattern works for other projects: **0 prerequisites → 1 enter repo → 2 language env → 3 install profile → 4 config → 5 run → 6 verify → 7 optional container**.

---

## 0. Prerequisites (once)

| Check | Requirement |
|--------|--------------|
| `python3 --version` | **Python 3.11+** |
| `node --version` | **Node 20.9+** (needed for local **web** UI) |
| `npm --version` | Comes with Node |
| Money/key | At least one **LLM API key** (tour or `.env` walks you through providers) |

Windows without a compiler: see [`README.md`](./README.md) (Visual Studio Build Tools).

---

## 1. Go to the project

A zip checkout counts the same as a `git clone`:

```bash
cd /Users/steven/Downloads/Compressed/DeepTutor-main
```

Or any path:

```bash
cd /path/to/DeepTutor
```

(Optional later: `python scripts/update.py` when you want to sync with Git — see README.)

---

## 2. Create and activate a Python environment

Pick **one** pattern:

| Approach | When to use |
|----------|-------------|
| **venv** | Default; matches Docker-style **pip**; no extra installer. |
| **uv** + venv | Same as venv, faster creates/installs if you use [uv](https://docs.astral.sh/uv/). |
| **Miniforge + mamba** | Full **conda-forge** stack + fast **`mamba`** solver — **§2.1** below. |
| **Micromamba** | Single static binary, same env model — **§2.2** below. |
| **conda** (classic) | **`conda create`** if you do not have **mamba** — **§2.3** below. |

**Matrix (`libolm`) on macOS:** **`brew install libolm`** (do not rely on **`mamba install libolm`** on osx — solver often has no package). **Standalone copy** of this conda material (tables, troubleshooting): **[`Miniforge-Mamba-Micromamba.md`](./Miniforge-Mamba-Micromamba.md)**.

### venv (typical on macOS / Linux)

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

**Windows PowerShell:**

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

### uv + `.venv` (optional)

Requires [uv](https://github.com/astral-sh/uv). **`--seed`** installs **pip** so normal `python -m pip` works.

```bash
cd /path/to/DeepTutor
uv venv .venv --python 3.11 --seed
source .venv/bin/activate   # Windows: .venv\Scripts\activate
python -m pip install -U pip setuptools wheel
# or: uv pip install -U pip setuptools wheel
```

### 2.1 Miniforge + mamba (conda-forge)

1. Install **[Miniforge](https://github.com/conda-forge/miniforge/releases)** (includes **`conda`** + **`mamba`**). Restart the terminal, then (once):

   ```bash
   conda config --set channel_priority strict
   conda config --set solver libmamba
   ```

2. Create and activate a **`deeptutor`** env (Python **3.11** or **3.12**):

   ```bash
   mamba create -n deeptutor python=3.11 pip git -y
   mamba activate deeptutor
   ```

3. If **`mamba activate`** says **“Shell not initialized”**, open a **new** shell after install, or run once:

   ```bash
   eval "$(mamba shell hook --shell zsh)"
   mamba activate deeptutor
   ```

   One-off without activating: **`mamba run -n deeptutor python -V`**.

4. **Matrix extras (macOS):** **`brew install libolm`** before **`pip install -e ".[tutorbot,matrix]"`**. Linux: distro **`libolm`** dev packages, or check **conda-forge** on your arch.

More context (two installers on one Mac, **`PYTHONNOUSERSITE`**, **`micromamba run`**): **[`Miniforge-Mamba-Micromamba.md`](./Miniforge-Mamba-Micromamba.md)**.

### 2.2 Micromamba

Official install: **[Micromamba installation](https://mamba.readthedocs.io/en/latest/installation/micromamba-installation.html)** (script, **`brew install micromamba`**, or manual binary).

Put **`shell init` on its own line** (no **`# comment`** after it on the same line — **micromamba** treats **`#`** as a bad argument):

```bash
micromamba shell init -s zsh -r ~/micromamba
```

Restart the shell or **`source ~/.zshrc`**. Use **`-s bash`** (or fish, powershell, …) if needed. Then:

```bash
micromamba config append channels conda-forge
micromamba config set channel_priority strict
micromamba create -n deeptutor python=3.11 pip git -y
micromamba activate deeptutor
```

**`micromamba run -n deeptutor <cmd>`** is useful in CI. If **`activate`** still fails: **`eval "$(micromamba shell hook -s zsh)"`**, or **`micromamba run -n deeptutor bash`**.

If **Miniforge** and **micromamba** both added **`# >>> mamba initialize >>>`** blocks to **`~/.zshrc`**, pick **one** **`MAMBA_ROOT_PREFIX`** for daily use so they do not fight (details in the companion doc).

### 2.3 conda (classic solver)

If you do not have **`mamba`**:

```bash
conda create -n deeptutor python=3.11 pip git -y
conda activate deeptutor
```

### After your env is active (any of the above)

From the **repo root**:

```bash
cd /path/to/DeepTutor
python -m pip install -U pip setuptools wheel
```

Then continue to **§3** for `pip install -e ".[…]"`. When finished, deactivate the conda-family env the way your installer documents (**`conda deactivate`** is usual after `mamba activate`; **`micromamba deactivate`** after `micromamba activate`).

**Sanity check (before any `pip install`):**

1. **`which python`** — expect **`…/your-repo/.venv/bin/python`** (venv) or **`…/micromamba/envs/deeptutor/bin/python`** (micromamba).
2. For conda-style envs: **`echo "$CONDA_PREFIX"`** — must print the env directory (non-empty). If it is empty, **`activate` did not run**; do not run **`pip`** yet (otherwise installs land in **user** `~/Library/Python/...`).
3. Do not put **`# …` comments on the same line** as **`pip install …`** when pasting multi-line snippets; a stray **`#`** line can be parsed as a **requirement** and yield *`Invalid requirement: '#'`*.

---

## 3. Install software — choose **one** path

### Path **A — Setup Tour** (recommended by upstream)

Runs an interactive wizard: checks tooling, installs Python + Node deps, writes `.env`, optional TutorBot/Matrix/Manim.

```bash
python scripts/start_tour.py
```

When it asks for a profile, first-time users usually pick **Web app (recommended)**.

Then skip ahead to **step 5** for daily launch.

### Path **B — Manual** (you run each command yourself)

```bash
python -m pip install -e ".[server]"
```

Optional extras (only if you need them):

```bash
python -m pip install -e ".[tutorbot]"
# python -m pip install -e ".[math-animator]"   # Manim + heavy native deps — only if you need it
# python -m pip install -e ".[dev]"            # tests + pre-commit (no Matrix/Manim)
```

**Avoid `pip install -e ".[all]"` unless you really need everything** — it pulls **Matrix** (`python-olm`) and **Manim** together; both are brittle on macOS from source.

Frontend:

```bash
cd web && npm install && cd ..
```

### Pip troubleshooting (Matrix, `python-olm`, `~/.local`)

**1. `Requirement already satisfied … in ~/.local/lib/...` while you use a venv/mamba env**

Your user site-packages are being mixed in. For one session, prefer an isolated env:

```bash
export PYTHONNOUSERSITE=1
python -m pip install -e ".[server]"
```

You can also clear **`PYTHONPATH`** if it points at another tree.

**2. Matrix / `python-olm` / CMake: *“Compatibility with CMake < 3.5 has been removed”***

PyPI may build **`python-olm`** from source when no wheel matches. **CMake 4+** rejects the old `cmake_minimum_required` in that tree. Install bindings with the policy shim (after **`brew install libolm`** on macOS), then install the project with Matrix extras:

```bash
export CMAKE_POLICY_VERSION_MINIMUM=3.5
python -m pip install "python-olm~=3.2"
python -m pip install -e ".[tutorbot,matrix]"
```

Or one line for **`matrix-nio[e2e]`** alone: **`CMAKE_POLICY_VERSION_MINIMUM=3.5 pip install "matrix-nio[e2e]"`** (see [matrix-nio#541](https://github.com/matrix-nio/matrix-nio/issues/541)). If you then hit a **compiler** error on macOS, the same issue thread suggests a **Homebrew GCC** pin for **`CC`/`CXX`** — try that before fighting Manim + Matrix in one go.

**3. `pip install -e ".[all]"`**

**`[all]`** includes **`[matrix]`** and **`[math-animator]`** plus **`[dev]`**. Prefer **`[server]`** / **`[tutorbot]`** and add **`[matrix]`** or **`[math-animator]`** only when needed, using the steps above.

---

## 4. Configure `.env`

```bash
cp .env.example .env
```

Edit `.env`. Minimum to **chat**:

- `LLM_BINDING`, `LLM_MODEL`, `LLM_API_KEY`, and usually `LLM_HOST`

For **Knowledge / RAG**, also set embedding vars (`EMBEDDING_*`). Comments in [`.env.example`](./.env.example) spell out that **`EMBEDDING_HOST` must be the full embeddings URL** (v1.3.0+).

Default ports (unless you changed them): backend **8001**, frontend **3782**.

---

## 5. Start the app (browser UI)

From repo root, with your Python env active (venv or `mamba activate`):

```bash
python scripts/start_web.py
```

Leave that terminal open; open the URL it prints (typically [http://localhost:3782](http://localhost:3782)).

**Manual split** (two terminals), same as README:

```bash
python -m deeptutor.api.run_server
```

```bash
cd web && npm run dev -- -p 3782
```

---

## 6. Quick CLI sanity check (optional)

```bash
deeptutor run chat "Say OK in one word."
```

More commands and agent-facing usage are in [`SKILL.md`](./SKILL.md) and [`AGENTS.md`](./AGENTS.md).

---

## 7. Docker instead (optional — Option C)

From repo root after `.env` exists:

- Pull image: `docker compose -f docker-compose.ghcr.yml up -d`
- Or build locally: `docker compose up -d`

Then open [http://localhost:3782](http://localhost:3782). Details stay in the same README **Option C** block.

---

## Mental model (one line per layer)

- **`deeptutor/`** — Python backend + orchestration + APIs  
- **`deeptutor_cli/`** — `deeptutor` CLI  
- **`web/`** — Next.js UI  
- **`.env`** — providers, ports, auth flags  
- **`scripts/start_web.py`** — usual way to boot **backend + frontend** together  

For **architecture** (flows, routers, Mermaid), if you keep a cross-repo atlas: `PYTHON_MARKETPLACE_MASTER/Guides/DeepTutor-ARCHITECTURE_MAP_MERMAID_AND_EXPLORATION.md`.
