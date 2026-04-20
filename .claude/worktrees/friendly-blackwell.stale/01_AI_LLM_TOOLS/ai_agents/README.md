# ai_agents

**Category:** [01 AI LLM TOOLS](../README.md)

## Purpose

Agent-style automation: long-running or multi-step behaviors, ecosystem management patterns, and **agentic workflows** (chained tools, planners, or role-like modules). This folder is for code that behaves as an **agent** rather than a single-shot script.

## Inventory (this folder)

| Metric | Count |
|--------|------:|
| Python (`.py`) | 50 |
| Markdown (`.md`) | 0 |
| **Total files** | 50 |

## Typical contents

- Agent entrypoints (`agent.py`, ecosystem managers).
- Workflow-style modules (`agentic_workflows*.py`).
- Variants suffixed `_1`, `_2` (keep the best-tested copy for listings).

## Selling / packaging

- Prefer one **entry script** + a short README at product root for Gumroad/Codester.
- Add explicit API keys / env vars in a `.env.example` (never commit secrets).

## See also

- [../CATEGORY_MANIFEST.md](../CATEGORY_MANIFEST.md)
- [../README.md](../README.md)
