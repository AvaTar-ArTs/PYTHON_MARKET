# `2Learn` — How-To (standalone)

**Goal:** use this folder as a **stable root** for learning material and small tooling, without mixing it into the DeepTutor product trees.

**Pattern:** sections 0–7 from [`../WALKTHROUGH_PATTERN.md`](../WALKTHROUGH_PATTERN.md) apply to any project; below is the **2Learn-specific** minimum.

---

## 0. Prerequisites

- **bash** or **zsh** (use the matching `set-root` script below).
- Optional: Python/Node only if **you** add projects under `2Learn/` later.

---

## 1. Enter the standalone root

```bash
cd ~/PYTHON_MARKETPLACE_MASTER/MY_SETUP/2Learn
```

---

## 2. Set `LEARN_ROOT` (recommended)

**bash:**

```bash
source mimic-scripts/set-root.sh
```

**zsh:**

```zsh
source mimic-scripts/set-root.zsh
```

`LEARN_ROOT` defaults to this directory. Scripts or notes you write can rely on `"$LEARN_ROOT"`.

---

## 3. Add your content

Use the prepared areas: **`courses/`**, **`labs/`**, **`notes/`**, **`snippets/`**, **`journal/`**, **`templates/`** (copy a template into `notes/` or `labs/`). Put secrets only under **`private/`** (gitignored). See **[`INDEX.md`](./INDEX.md)** for the full map.

---

## 4. Relate to the rest of the marketplace

| Need | Go to |
|------|--------|
| DeepTutor app + mimic helpers | [`../deeptutor-mimic/`](../deeptutor-mimic/) |
| Canonical product + overlays | [`../../My-Deep-Proprietary/`](../../My-Deep-Proprietary/) |
| Long-form guides | [`../../Guides/`](../../Guides/) (if present on your machine) |
| **How DeepTutor works** (runtime map) | [`flows/DEEPTUTOR_RUNTIME_ANALYSIS.md`](./flows/DEEPTUTOR_RUNTIME_ANALYSIS.md) |
| **Study order** for the repo | [`flows/DEEPTUTOR_READING_ORDER.md`](./flows/DEEPTUTOR_READING_ORDER.md) |

---

## 5. Verify

```bash
test -d "$LEARN_ROOT" && echo "LEARN_ROOT ok: $LEARN_ROOT"
```

---

## 6–7. Optional

Extend this tree with your own `Makefile`, `justfile`, or project `pyproject.toml` under a subfolder; keep this **root** as the thin hub so `set-root.sh` stays trivial.
