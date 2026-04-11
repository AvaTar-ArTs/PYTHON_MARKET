# Multi-Agent Skill Pack

> **Universal skill definitions that work across 6+ AI coding agents.** One skill pack. Every agent. Zero reconfiguration.

## Overview

The Multi-Agent Skill Pack gives your AI coding agents superpowers through a universal skill definition system. Define a skill once in `.skill-lock.json` and watch it work seamlessly across Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot, OpenCode, Kimi, and more.

No more copy-pasting prompts between tools. No more maintaining separate skill libraries for each agent. Just one source of truth that powers your entire AI workflow.

## What's Included

- **Cross-Agent Skill Registry** -- `.skill-lock.json` format that any compatible agent can read and execute
- **ToolUniverse Skill Set** -- 4 production-ready skills for scientific and data workflows
  - `clinical-trial-design` -- Generate statistically sound clinical trial protocols
  - `sequence-retrieval` -- Retrieve and analyze biological sequence data
  - `setup` -- Automated environment configuration for data pipelines
  - `optimization` -- Parameter tuning and performance optimization workflows
- **Custom Dev Skill Set** -- 3 developer productivity skills
  - `fix-tool` -- Auto-diagnose and repair tool configuration issues
  - `optimize-descriptions` -- Rewrite tool/skill descriptions for clarity and discoverability
  - `optimize-skills` -- Analyze and improve existing skill definitions
- **Installation Scripts** -- One-command setup for all supported agents
- **Agent Compatibility Matrix** -- Detailed compatibility notes per agent

## Quick Start

```bash
# 1. Clone or download this pack
# 2. Run the installer
python install.py

# 3. Your skills are now active across all detected agents
```

## How It Works

```
.skill-lock.json  -->  Claude Code (native)
                 -->  Cursor (via .cursorrules)
                 -->  Codex (via skills/ dir)
                 -->  Gemini CLI (via .gemini/config)
                 -->  GitHub Copilot (via .github/copilot-instructions.md)
                 -->  OpenCode (via opencode.json)
                 -->  Kimi (via .kimi/skills)
```

The `.skill-lock.json` file is the single source of truth. Our installer translates it into each agent's native format automatically. Update once, deploy everywhere.

## Pricing

**$49 -- One-time purchase. Lifetime updates.**

Includes all current and future skills. No subscription required.

## Requirements

- Python 3.8+ (for installer)
- One or more supported AI coding agents installed
- No additional dependencies required

## Support

For issues, questions, or custom skill requests, reach out through the product page.

## License

Single-developer commercial license. Use on any number of your own machines. Not redistributable as a standalone product.
