# High search volume × few good options (supply gaps)

**Definition used here**

- **High search volume:** Many people type variants of the same job-to-be-done (automation, batch, CLI, “without Excel,” API glue). *Exact monthly numbers change—validate with [Google Keyword Planner](https://ads.google.com/home/tools/keyword-planner), Ahrefs, or Semrush.*
- **Low returns / minimal options:** Search and marketplaces return **fragment answers** (Stack Overflow snippets, Colab notebooks, 2019 blog posts, “hire an agency”) instead of **one purchaseable artifact**: documented CLI, `requirements.txt`, license, support path.

This doc lists **gap clusters** and points to **filled products** in `GAP_PRODUCTS/` (created to address them).

---

## Gap matrix

| Query cluster (examples) | Why options feel “empty” | Gap product | Niche playbook |
|----------------------------|---------------------------|-------------|----------------|
| merge csv dedupe python / csv merge without losing rows | Pandas answers assume coding skill; few **boxed CLIs** | `GAP_PRODUCTS/csv_safe_merge/` | `niche-market/ecommerce-csv-operations/` |
| batch openai prompts file / run prompts from txt python | Notebooks + API chaos; few **clean batch runners** | `GAP_PRODUCTS/llm_prompt_batch/` | `niche-market/llm-batch-builders/` |
| inventory audio files folder / list mp3 wav csv | Creators need a **manifest** before transcribe; tools are scattered | `GAP_PRODUCTS/media_inventory_manifest/` | `niche-market/podcast-audio-ops/` |
| export folder structure csv python / file tree csv | PMs and SEOs search often; few **simple OSS CLIs** sold as products | `GAP_PRODUCTS/directory_tree_csv/` | `niche-market/seo-folder-audits/` |

---

## What “creating the gap” means operationally

Each `GAP_PRODUCTS/*` folder is:

- **One job** = one command story (`--help`, README, examples).
- **Dependencies** pinned in `requirements.txt` where needed.
- **Honest scope:** scripts are utilities, not full SaaS—listings should say so.

---

## Next gaps (not implemented yet — candidates)

| Cluster | Suggested SKU name |
|---------|-------------------|
| broken link checker python small site | `link_check_static` (stdlib http) |
| gdpr redact csv columns | `pii_redact_csv` (regex + column allowlist) |
| notion to csv export helper | depends on Notion API—bigger scope |

Add these as you validate demand.

---

*Search volumes are not asserted numerically here—use a keyword tool before ad spend.*
