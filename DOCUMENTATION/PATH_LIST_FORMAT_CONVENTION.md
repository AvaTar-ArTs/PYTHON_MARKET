# Path list format convention

Date: 2026-05-09  
Repo: `PYTHON_MARKETPLACE_MASTER`

## Problem

Flat **JSON arrays of absolute paths** are hard to read, diff, and paste:

- The same prefix repeats hundreds of times.
- Line length explodes; reviews become noise.
- Moves between machines break string equality even when repo-relative meaning is unchanged.

Example of what **not** to emit for humans:

```text
["/Users/steven/PYTHON_MARKETPLACE_MASTER/01_AI_LLM_TOOLS/ai_platform/foo.py", ...]
```

## Rules

### 1. Human-facing lists (chat, markdown, PRs)

Prefer **one** of these shapes:

**A. Repo-relative paths, one per line** (default for this repo)

```text
Root: PYTHON_MARKETPLACE_MASTER (relative paths below)

01_AI_LLM_TOOLS/ai_platform/foo.py
01_AI_LLM_TOOLS/ai_platform/README_foo.md
```

**B. Grouped by directory** (best when a folder has many files)

```text
01_AI_LLM_TOOLS/ai_platform/  (12 files)
  foo.py
  README_foo.md
  ...
```

**C. Short tree** (small trees only)

Use indented bullets or a fenced `tree`-style block; do not repeat the full absolute prefix on every line.

### 2. Machine-facing JSON (scripts, APIs)

If JSON is required:

- Put the anchor **once**, e.g. `"repo_root": "/Users/steven/PYTHON_MARKETPLACE_MASTER"` **or** omit host entirely and use `"root": "."` with paths relative to that root.
- List **relative** strings in `"paths"` or `"files"`.

```json
{
  "root": "PYTHON_MARKETPLACE_MASTER",
  "paths": [
    "01_AI_LLM_TOOLS/ai_platform/foo.py"
  ]
}
```

### 3. CSV exports

Prefer a **directory column** + **filename column** (or a single **relative_path** column) instead of repeating a full absolute path on every row when everything shares one root.

### 4. Absolute paths when they are still required

Use absolute paths **only** when:

- the set spans **multiple** filesystem roots (e.g. Tier A home paths + repo), or
- the consumer is a **shell** that must run outside the repo.

In that case, still avoid one giant JSON line: use **newline-separated** paths or structured JSON with **per-root** arrays.

## Tooling

Convert pasted noise to relative lines or grouped output:

```bash
python3 tools/format_path_list.py --root /Users/steven/PYTHON_MARKETPLACE_MASTER < paths_raw.txt
```

See `tools/format_path_list.py --help`.

## Related

- Inventory hygiene: [ROOT_FILES_REVIEW_2026-05-09.md](ROOT_FILES_REVIEW_2026-05-09.md)  
- Cleanup preview: [CLEANUP_PREVIEW_2026-05-09.md](CLEANUP_PREVIEW_2026-05-09.md)
