# `2Learn` mimic-scripts

Small shell helpers for the **standalone learning** root (`LEARN_ROOT`).

| Script | Purpose |
|--------|---------|
| [`set-root.sh`](./set-root.sh) | Default `LEARN_ROOT` to `2Learn/` when **sourced from bash** (`BASH_SOURCE`). |
| [`set-root.zsh`](./set-root.zsh) | Same when **sourced from zsh** (`%x`). |

Override before sourcing: `export LEARN_ROOT=/path/to/other/tree`.

There is no install or sync script here by design: this tree is not the DeepTutor app.
