# Multi-root ecosystem deep review

Date: 2026-05-09  
Scope (user-requested roots):  
`PYTHON_MARKETPLACE_MASTER`, `pythons`, `my-supremepowers`, `n8n_workflows`, `supremepowers`, `Sora_Watermark_Remover`, `scripts`, `iterm2`, `diGiTaLdiVe`, `cursor-plugins`, `~/.qwen`, `~/.gemini`, `~/.cursor`, `~/.codex`

Method: live `du -sh`, top-level listings, selective README/manifest reads. No secrets or credential file contents were opened.

---

## Executive read

You are running **three overlapping economies** on one Mac:

1. **Inventory & monetization surface** — `PYTHON_MARKETPLACE_MASTER` (category pools, HTML/CSV companions, **My-Deep-Proprietary**), plus **`diGiTaLdiVe`** (large narrative/launch/system audits). These trees optimize for **SKU density, SEO-ready artifacts, and storytelling**.

2. **Shipping frameworks** — **`supremepowers`** (clean product repo: adapters, hooks, docs-site, MCP) vs **`my-supremepowers`** (266 MB consolidated mirror: thousands of files under `extensions/`, skills, agents, **~/.npm-cache inside repo ~116 MB** per inventory summary). One is **canonical**; the other is **personal warp core**.

3. **Platform state & integrations** — **`~/.cursor`**, **`~/.gemini`**, **`~/.codex`**, **`~/.qwen`** hold extensions, histories, OAuth fragments, SQLite logs, skills — the **runtime** for daily AI dev. **`iterm2`** is a **meta-repo** that embeds or links sibling ecosystems (see symlink `.cursor` → `~/.cursor`). **`cursor-plugins`** is a **small template-oriented** publishing workspace.

**Heavy outliers:** **`Sora_Watermark_Remover` (~11 GB)** and **`diGiTaLdiVe` (~7.2 GB)** dominate disk; both look **asset- and experiment-heavy** (weights, zips, PNGs, JSON traces), not “small CLI repos.” **`iterm2` (~3.5 GB)** is broad (multi-project + histories). **`pythons` (~979 MB)** is a **tooling + script corpus** with real project hygiene (venv, pre-commit, `.github`).

---

## Footprint snapshot (`du -sh`)

| Path | Size | Archetype |
|------|------|-----------|
| `PYTHON_MARKETPLACE_MASTER` | ~1.6 GB | Marketplace + docs + **My-Deep-Proprietary** |
| `pythons` | ~979 MB | Python toolchain / automation scripts repo |
| `my-supremepowers` | ~266 MB | Consolidated SupremePower + extensions (+ npm cache) |
| `n8n_workflows` | ~1.7 MB | Lean git-first workflow **library** |
| `supremepowers` | ~472 MB | Framework product (node_modules present) |
| `Sora_Watermark_Remover` | ~11 GB | Media/ML artifact warehouse |
| `scripts` | ~48 MB | General scripts bucket |
| `iterm2` | ~3.5 GB | Multi-ecosystem “hub” repo |
| `diGiTaLdiVe` | ~7.2 GB | Brand/system/strategy content + nested projects |
| `cursor-plugins` | ~260 KB | Cursor plugin template repo |
| `~/.qwen` | ~650 MB | Qwen Code CLI config, agents, commands |
| `~/.gemini` | ~1.4 GB | Gemini CLI extensions, history, OAuth-adjacent files |
| `~/.cursor` | ~1.9 GB | Cursor IDE state (~43 extension folders), inventories |
| `~/.codex` | ~1.3 GB | Codex CLI config, **large sqlite logs**, skills, plugins |

**Rough combined order of magnitude:** tens of GB — backups and `.gitignore` discipline matter.

---

## Per-root commentary

### `PYTHON_MARKETPLACE_MASTER`

**Role:** Primary **commercial/documentation spine**: numbered category pools (`01_AI_LLM_TOOLS` … `08_UTILITIES_SCRIPTS`), large CSV inventories, HTML companions, `DOCUMENTATION/*REVIEW*` changelogs, and **`My-Deep-Proprietary`** as flagship app fork.

**Strength:** Systematic **pool summaries** (see `CATEGORY_POOLS_INVENTORY_SUMMARY_2026-05-09.md`) — rare discipline for a personal empire.

**Risk:** Same folder mixes **script soup** with **shipping apps**; navigation relies on docs — maintain index freshness when adding SKUs.

---

### `pythons`

**Role:** Broad **Python workspace** (hundreds of top-level entries in listing sample): analyzers, portfolio HTML, organization scripts, `.venv`, caches, **`.env` present on disk** (verify it is **never** committed — treat as sensitive).

**Strength:** Signs of real engineering (`pre-commit`, `.github`, pytest cache, AGENTS).

**Risk:** **Secrets + caches + repo sprawl** in one directory; periodic pruning (`.pytest_cache`, `.ruff_cache`) and secret scanning (`detect-secrets`) recommended.

---

### `my-supremepowers`

**Role:** **Personal consolidation** of Gemini/Qwen/custom material into one tree; inventory summary shows **`extensions/supremepower` ~8324 files**, **146 skill files**, embedded **`.npm-cache` ~116 MB** — high **duplication surface** vs canonical `supremepowers`.

**Strength:** Single place to grep “what do I already have?”

**Risk:** **Entropy** — `WORKFLOW_CONTROL_PLANE_ANALYSIS.md` (in-repo) already argues for splitting **canonical runtime docs** vs **archive**. Treat this as **library**, not **single source of truth** for product releases.

---

### `n8n_workflows`

**Role:** **Structured workflow library** with explicit **V2 operator docs**, Trend Pulse alignment, free vs premium packaging — unusually rigorous for home-grown n8n asset repos.

**Strength:** `CANONICAL_HOME.md`, `.cursorignore`, changelog — operator-grade.

**Risk:** Credential/env discipline across JSON exports (addressed in their docs layer — keep following it).

---

### `supremepowers`

**Role:** **Productized** SupremePower: adapters for Gemini CLI, Claude Code, Codex, OpenCode; docs-site; MCP server; hooks.

**Strength:** Clear README contract (“14 skills / 13 personas”), ecosystem map doc pointer — this is what you **show outsiders**.

**Risk:** `node_modules` footprint — normal for JS tooling; keep releases pinned.

---

### `Sora_Watermark_Remover`

**Role:** **Experiment + weights + traces** (`best.pt`, zips, JSON session dumps, multiple README duplicates, subprojects `SoraWatermarkCleaner*`). Dominates disk.

**Strength:** Concentrated **vertical** on one monetizable theme.

**Risk:** **11 GB** without obvious separation of “source of truth” vs “generated”; risk of accidental commit of huge binaries — enforce Git LFS or keep binaries out of git; duplicate `README_*` files suggest merge cleanup opportunity.

---

### `scripts`

**Role:** General-purpose **`~/scripts`** (~557 entries) — glue automation, one-offs, utilities.

**Strength:** Central spillover reduces “lost scripts on Desktop.”

**Risk:** Without taxonomy, discoverability decays — periodic tagging or README index helps.

---

### `iterm2`

**Role:** **Orchestration/documentation mega-folder**: Ai-Merge variants, Codex subtree, CLAUDE.md, AGENTS, `.qwen` copy, **symlink `.cursor` → `/Users/steven/.cursor`**, aider histories, PNG artifacts.

**Strength:** Single narrative place for **cross-tool AI ops**.

**Risk:** **Blurs boundaries** between repo and home-dir config (symlink); backups must include **both** if you treat this as canonical; large loose binaries (PNG lists) — consider `git-lfs` or exclusion.

---

### `diGiTaLdiVe`

**Role:** **Business / brand / systems** workspace: huge markdown strategy files, `CODE_MONETIZATION_SYSTEM`, `AvaTarArTs`, calendars HTML, git with nested `.claude`/`.gemini`.

**Strength:** Strategic documents live next to execution artifacts.

**Risk:** **7.2 GB** — likely mixed binaries and drafts; highest-value action is **separating canonical prose** from generated PNG/HTML duplicates (similar to marketplace hygiene).

---

### `cursor-plugins`

**Role:** **Cursor Marketplace plugin template** — small, intentional (`plugins/`, `scripts/validate-template.mjs`).

**Strength:** Correct separation from `~/.cursor` runtime.

---

### `~/.qwen`

**Role:** Qwen Code **home**: agents, commands, hooks, `.env` **symlink** → `/Users/steven/.env.d/llm-apis.env` (good pattern — centralized secrets).

**Strength:** Git-tracked dot-config with manifests (`IMPORT_MANIFEST.md`, invoke indexes).

**Risk:** Ensure **`llm-apis.env`** permissions and backup policy; don’t duplicate API keys into repos.

---

### `~/.gemini`

**Role:** Gemini CLI **extensions** (~17 top-level under `extensions/`), history, hooks, **mode-600** credential-like files (`oauth_creds.json`, `google_accounts.json`, `extension_integrity.json`).

**Strength:** Extension backups folder exists — recovery-aware.

**Risk:** **OAuth artifacts** — treat disk backups as sensitive; sync carefully.

---

### `~/.cursor`

**Role:** Cursor **runtime**: ~43 extensions, `agents/`, merge backups, deep inventories (`DEEPDIVE_REPORT.md`, CSVs), Serena hooks.

**Strength:** You’ve already instrumented inventory locally — reuse those docs when deduping.

**Risk:** **`MERGE_BACKUP_*`** trees — verify they’re intentional retention vs removable bulk.

---

### `~/.codex`

**Role:** Codex CLI: **`logs_2.sqlite` ~22 MB + WAL** (active telemetry/history), `history.jsonl`, `auth.json`, `skills/`, `plugins/`, `qwen-integration/`.

**Strength:** Skills folder shows cross-pollination with Qwen patterns.

**Risk:** SQLite + WAL growth — periodic vacuum or rotation if performance degrades; **`auth.json`** is sensitive.

---

## Cross-cutting themes

| Theme | Observation |
|-------|-------------|
| **Canonical vs mirror** | Ship publicly from **`supremepowers`** + **`PYTHON_MARKETPLACE_MASTER/DOCUMENTATION`**; treat **`my-supremepowers`** + **`iterm2`** as **personal aggregates**. |
| **Duplication** | Superpowers-derived content appears in **`my-supremepowers/extensions`**, **`~/.codex/skills`**, **`~/.cursor`**, **`supremepowers`** — expect **version skew**; pick one upgrade path per artifact type. |
| **Symlinks** | **`iterm2/.cursor` → `~/.cursor`** links repo view to live IDE state — powerful but confusing for tools that assume self-contained trees. |
| **Secrets** | **`pythons/.env`** on disk; **`~/.gemini/*creds*`**, **`~/.codex/auth.json`**, **`~/.qwen/.env`** symlink — **no accidental archive** to cloud without encryption. |
| **Disk gravity** | **`Sora_Watermark_Remover`** + **`diGiTaLdiVe`** + dotdirs drive backup size — tier cold storage vs active git repos. |
| **Automation spine** | **`n8n_workflows`** (scheduled/marketing glue) complements **`scripts`** and marketplace **SEO** artifacts — same economic engine, different layer. |

---

## Recommended next actions (prioritized)

1. **Declare ownership rows** — one sentence each: *canonical*, *mirror*, *volatile*, *publishable* for the 14 roots (prevents “fix in wrong clone”).
2. **Secret audit** — `git ls-files` in `pythons` for `.env`; ensure global gitignore; rotate keys if ever leaked.
3. **Blob purge policy** — `Sora_*` / `diGiTaLdiVe`: directory for **artifacts not in git** + quarterly cleanup of duplicate README/HTML pairs.
4. **Trim npm cache** inside **`my-supremepowers`** if not needed for offline builds (inventory flagged ~116 MB; could grow).
5. **Codex SQLite** — if CLI feels slow, checkpoint/`VACUUM` after backing up `~/.codex`.
6. **Single navigation hub** — your **`~/AvaTar-ArTs`** PROJECTS table already maps symlinks; extend only when a new *class* of root appears (avoid duplicate prose).

---

## Closing mental model

```mermaid
flowchart LR
  subgraph publish ["Publish / SKU"]
    PM[PYTHON_MARKETPLACE_MASTER]
    DD[diGiTaLdiVe]
    N8[n8n_workflows]
  end
  subgraph framework ["Framework products"]
    SP[supremepowers]
    MSP[my-supremepowers]
  end
  subgraph runtime ["Daily runtime"]
    CU[~/.cursor]
    GE[~/.gemini]
    CQ[~/.codex]
    QW[~/.qwen]
  end
  subgraph heavy ["Asset-heavy verticals"]
    SO[Sora_Watermark_Remover]
    PY[pythons]
    SCR[scripts]
  end
  IT[iterm2] --- CU
  CP[cursor-plugins] --> CU
  MSP -. mirror .-> SP
  PM --> MSP
  runtime --- framework
```

---

*For DeepTutor-specific parity vs proprietary fork, see `DEEPTUTOR_TREE_FOCUS_UPSTREAM_VS_PROPRIETARY_2026-05-09.md`. For marketplace pool counts, see `CATEGORY_POOLS_INVENTORY_SUMMARY_2026-05-09.md`. For `my-supremepowers` file-pool detail, see `~/my-supremepowers/docs/MY_SUPREMEPOWERS_INVENTORY_SUMMARY_2026-05-09.md`.*
