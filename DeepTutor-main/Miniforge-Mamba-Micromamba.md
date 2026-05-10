# Miniforge, mamba, and micromamba — DeepTutor companion guide

This document is **only** about the **conda-forge family** of installers and envs. The same **Miniforge / mamba / micromamba / conda** steps are **inlined in `[How-To.md](./How-To.md)` §2.1–2.3**; this file is the **longer** reference (extra tables, troubleshooting, links). For the full local setup (venv, uv, tour, `.env`, run), use `**How-To.md`** end-to-end.

**DeepTutor still installs with `pip`** from the repo root (`pip install -e ".[server]"`, etc.) once a Python env is active—conda here supplies **Python + native libs + isolation**, not a replacement for `pyproject.toml` extras.

---

## 1. What each name means


| Name           | What it is                                                                                                                                                                                                                                                            |
| -------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Miniforge**  | A minimal **conda** distribution that defaults to **conda-forge** (no `defaults` channel). Ships `**conda`** and `**mamba**`. [Releases](https://github.com/conda-forge/miniforge/releases)                                                                           |
| **mamba**      | A **faster** drop-in for `**conda install` / `conda create`** (same env layout, same `activate`). Binary is bundled with Miniforge (or installable alongside conda). [Docs](https://mamba.readthedocs.io/)                                                            |
| **micromamba** | A **single static binary** with the same solver/env model; **no** full Anaconda tree. Envs and cache live under `**MAMBA_ROOT_PREFIX`** (often `**~/micromamba**`). [Install guide](https://mamba.readthedocs.io/en/latest/installation/micromamba-installation.html) |


`**mamba**` and `**micromamba**` share the same codebase; only packaging and defaults differ.

---

## 2. Pick one “root” on a machine

On macOS with **Homebrew**, the **`miniforge`** cask installs under **`$(brew --prefix)/Caskroom/miniforge/base`** (Intel: **`/usr/local/...`**, Apple Silicon: **`/opt/homebrew/...`**). The older **`mambaforge`** cask was **removed from Homebrew** — use **`brew install --cask miniforge`** instead. You can also use a **`~/miniforge3`** layout from the **official shell installer** on the Miniforge GitHub releases page.

You can have **Miniforge** **and** **micromamba** (`~/micromamba` or another `**MAMBA_ROOT_PREFIX**`) on the same Mac, but **do not** let two different `**MAMBA_ROOT_PREFIX`** / shell init blocks fight each other:

- Prefer **either** Miniforge’s `**mamba activate`** **or** micromamba’s `**micromamba activate`** for day-to-day.
- Comment out or remove the duplicate init block in `**~/.zshrc**` if both installers appended `**# >>> mamba initialize >>>**` sections.

### If you ran `mamba shell init --root-prefix ~/.local/share/mamba` by mistake

That block sets `**MAMBA_ROOT_PREFIX**` to **`~/.local/share/mamba`** while **Miniforge** (Homebrew cask) keeps envs under **`$(brew --prefix)/Caskroom/miniforge/base/envs/`**. You then get:

- **`mamba activate`** → *“mamba is running as a subprocess…”* / **`critical libmamba Shell not initialized`** when the shell hook fails and the init script falls back to **`alias mamba=…`** (activate cannot change the parent shell).

**Fix (Miniforge is your source of truth):** delete the whole **`# >>> mamba initialize >>>` … `<<< mamba initialize <<<`** block that points at **`~/.local/share/mamba`**, open a **new** terminal, then run **`mamba-on`** (or `**source "$(brew --prefix)/Caskroom/miniforge/base/etc/profile.d/mamba.sh"**`) once per session before **`mamba activate`**.

**Fix (micromamba-only):** remove Miniforge / conda **`mamba shell init`** hooks instead, run **`micromamba shell init -s zsh -r ~/micromamba`**, and **recreate** envs under that root — do not expect old Miniforge env paths to work.

---

## 3. Miniforge + mamba (recommended if you want full conda-forge)

1. Install from **[Miniforge releases](https://github.com/conda-forge/miniforge/releases)** and **restart the terminal**.
2. Prefer **conda-forge-first** settings (once per user; **`mamba`** reads the same **`~/.condarc`** as **`conda`**):
  ```bash
   conda config --set channel_priority strict
   conda config --set solver libmamba
  ```
   Keep **`channels`** listing **`conda-forge`** first (or only). Homebrew Miniforge usually ships that way; remove **`defaults`** if you added it and want a pure conda-forge stack. To re-apply in one shot: **`~/scripts/install-miniforge-brew-stack.sh`** (or **`install_miniforge_brew_stack.sh`**).
3. Create a **DeepTutor** env (Python **3.11** or **3.12** per `pyproject.toml`):
  ```bash
   mamba create -n deeptutor python=3.11 pip git -y
   mamba activate deeptutor
  ```
4. If `**mamba activate**` prints **“Shell not initialized”**, either open a **new** shell after install, or run once per session:
  ```bash
   eval "$(mamba shell hook --shell zsh)"
   mamba activate deeptutor
  ```
   (Use `**bash**`, `**fish**`, etc. if that is your shell.) One-off commands without activating:
5. **Deactivate** when done: `**conda deactivate`** (works after `mamba activate` on typical Miniforge setups).

---

## 4. micromamba (minimal / CI / second stack)

### Install

Options are summarized in the official doc: **[Micromamba installation](https://mamba.readthedocs.io/en/latest/installation/micromamba-installation.html)** — e.g.:

```text
"${SHELL}" <(curl -L micro.mamba.pm/install.sh)
```

or `**brew install micromamba**`.

### First-time shell integration

Put `**micromamba shell init**` on **its own** command (no trailing `**# comment`** on the same line — the CLI will treat `**#**` as a bad argument):

```bash
micromamba shell init -s zsh -r ~/micromamba
```

Restart the shell or `**source ~/.zshrc**`. Use `**-s bash**` (or fish, powershell, …) if you are not on zsh.

### Channels and env

```bash
micromamba config append channels conda-forge
micromamba config set channel_priority strict
micromamba create -n deeptutor python=3.11 pip git -y
micromamba activate deeptutor
```

Verify before `**pip**`:

```bash
echo "$CONDA_PREFIX"
which python
```

### CI / scripts

```bash
micromamba run -n deeptutor python -m pytest
micromamba run -n deeptutor python -m pip install -e ".[server]"
```

### Self-update

```bash
micromamba self-update
```

---

## 5. conda (classic solver)

If you only have `**conda**` (no `**mamba**`):

```bash
conda create -n deeptutor python=3.11 pip git -y
conda activate deeptutor
```

Same `**cd` → `python -m pip install -e ".[…]"**` flow as with mamba.

---

## 6. DeepTutor-specific notes

### Install the app (after any activate above)

```bash
cd /path/to/DeepTutor-main
export PYTHONNOUSERSITE=1
python -m pip install -U pip setuptools wheel
python -m pip install -e ".[server]"
```

Use `**PYTHONNOUSERSITE=1**` if `**pip**` keeps resolving `**Requirement already satisfied …**` under `**~/.local/lib/...**` while you intend to use only the env.

### Matrix / `libolm` on macOS

- Install the C library with **Homebrew**: `**brew install libolm`**.  
- Do **not** rely on `**mamba install -c conda-forge libolm`** on **osx** — the package often **does not exist** for that platform (solver: *“libolm does not exist”*).

### Matrix / `python-olm` and CMake 4+

If `**pip`** builds `**python-olm**` from source and CMake errors with **“Compatibility with CMake < 3.5 has been removed”**, see the **“Pip troubleshooting”** section in `[How-To.md](./How-To.md)` and [matrix-nio#541](https://github.com/matrix-nio/matrix-nio/issues/541) (`**CMAKE_POLICY_VERSION_MINIMUM=3.5`**).

### Avoid `".[all]"` until you mean it

`**[all]**` pulls **dev + Matrix + Manim** together; both Matrix and Manim are heavy on macOS. Prefer `**[server]`** / `**[tutorbot]**` and add extras only when needed (same as `[How-To.md](./How-To.md)`).

---

## 7. Quick troubleshooting


| Symptom                                                      | What to try                                                                                                                                          |
| ------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Shell not initialized**                                    | New terminal; or `**eval "$(mamba shell hook --shell zsh)"`** / `**eval "$(micromamba shell hook -s zsh)"**`; or `**mamba run` / `micromamba run**`. |
| **Stray `#` / “arguments were not expected”** after activate | Put `**activate`** on a line **alone** — no `**# …`** after it.                                                                                      |
| `**CONDA_PREFIX` empty** after “activate”                    | Activate did not run; do not `**pip install`** until fixed.                                                                                          |
| **Two init blocks in `.zshrc`**                              | Keep one of Miniforge vs micromamba for daily use.                                                                                                   |
| **`mamba activate` → subprocess / shell not initialized**    | Usually **conflicting `mamba shell init` root** vs Miniforge, or hook failed → **alias-only `mamba`**. Remove the bad init block; use **`mamba-on`** + new shell (see §2 above). |
| **`mamba install libolm` → “does not exist”** (osx)            | Use **`brew install libolm`** for the C library; conda-forge often has **no `libolm` build** for macOS in a solvable form. Use **`mamba run`** / **`pip`** for **`python-olm`** after CMake policy (see `How-To.md`). |
| **Wrong Python in `pip`**                                    | `**which python**` must be under `**envs/deeptutor**` (or your venv).                                                                                |


---

## 8. Further reading

- [mamba / micromamba documentation](https://mamba.readthedocs.io/)
- [conda-forge](https://conda-forge.org/)
- DeepTutor main walkthrough: `[How-To.md](./How-To.md)`

