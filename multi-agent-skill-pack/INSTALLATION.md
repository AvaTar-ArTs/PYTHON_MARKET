# Installation Guide -- Multi-Agent Skill Pack

## Prerequisites

- Python 3.8 or higher
- At least one supported AI coding agent installed (see compatibility list below)
- Write access to your home directory and project directories

## Supported Agents

| Agent | Minimum Version | Config File | Auto-Detect |
|-------|----------------|-------------|-------------|
| Claude Code | 1.0+ | `~/.claude/settings.json` | Yes |
| Cursor | 0.40+ | `.cursorrules` | Yes |
| Codex | 1.0+ | `skills/` directory | Yes |
| Gemini CLI | 0.3+ | `.gemini/config.yaml` | Yes |
| GitHub Copilot | 1.200+ | `.github/copilot-instructions.md` | Yes |
| OpenCode | 0.5+ | `opencode.json` | Yes |
| Kimi | 1.0+ | `.kimi/skills/` | Yes |

## Quick Install (All Agents)

### Step 1: Extract the Pack

Unzip the Multi-Agent Skill Pack to your preferred location:

```bash
unzip multi-agent-skill-pack.zip
cd multi-agent-skill-pack
```

### Step 2: Run the Installer

```bash
python install.py
```

The installer will:

1. **Scan** your system for installed agents
2. **Display** which agents were detected
3. **Generate** native configuration files for each detected agent
4. **Copy** skill definitions to the appropriate locations
5. **Validate** that skills are accessible by each agent

### Step 3: Confirm

The installer outputs a summary:

```
=====================================
  Multi-Agent Skill Pack Installer
=====================================

Detected agents:
  [x] Claude Code      -> ~/.claude/skills/
  [x] Cursor           -> ~/.cursorrules updated
  [x] Gemini CLI       -> ~/.gemini/config.yaml updated
  [ ] Codex            -> not detected
  [x] GitHub Copilot   -> .github/copilot-instructions.md created
  [ ] OpenCode         -> not detected
  [ ] Kimi             -> not detected

Skills deployed:
  clinical-trial-design  (ToolUniverse)
  sequence-retrieval     (ToolUniverse)
  setup                  (ToolUniverse)
  optimization           (ToolUniverse)
  fix-tool               (Custom Dev)
  optimize-descriptions  (Custom Dev)
  optimize-skills        (Custom Dev)

Total: 7 skills across 4 agents.
=====================================
```

## Manual Installation (Per-Agent)

If you prefer manual setup or the auto-installer doesn't detect your agent:

### Claude Code

```bash
cp .skill-lock.json ~/.claude/skills/skill-lock.json
```

Claude Code reads `.skill-lock.json` natively from its skills directory.

### Cursor

The installer appends skill instructions to your `.cursorrules` file in the project root. If you prefer manual:

```bash
cat .cursorrules-skill-block >> /your/project/.cursorrules
```

### Codex

```bash
mkdir -p /your/project/skills
cp skills/* /your/project/skills/
```

Codex loads skills from the `skills/` directory in your working project.

### Gemini CLI

```bash
cp .skill-lock.json ~/.gemini/skills/skill-lock.json
```

Then add to `~/.gemini/config.yaml`:

```yaml
skills:
  lock_file: "~/.gemini/skills/skill-lock.json"
```

### GitHub Copilot

```bash
mkdir -p .github
cat copilot-instructions.md >> .github/copilot-instructions.md
```

Copilot reads the merged instructions file from `.github/`.

### OpenCode

```bash
# If opencode.json exists, merge skills:
python merge_opencode.py
# Or manually:
cp opencode-skills.json /your/project/opencode.json
```

### Kimi

```bash
mkdir -p ~/.kimi/skills
cp skills/* ~/.kimi/skills/
```

## Adding New Skills

### Option 1: Edit .skill-lock.json Directly

The `.skill-lock.json` file uses this structure:

```json
{
  "version": "1.0.0",
  "skills": {
    "your-skill-name": {
      "description": "What this skill does",
      "category": "ToolUniverse | Custom Dev | Your Category",
      "commands": ["trigger phrases that activate the skill"],
      "instructions": "Full prompt instructions for the agent",
      "tools": ["optional: tool names this skill uses"],
      "compatibility": ["list of agents this works with"]
    }
  }
}
```

After editing, re-run `python install.py` to deploy to all agents.

### Option 2: Use the optimize-skills Skill

If you have the pack already installed, you can use the `optimize-skills` skill itself to add new skills:

```
"Analyze my current skills and suggest improvements for a new skill about [topic]"
```

## Updating the Pack

When new skills are released:

```bash
# Download the updated pack
# Replace old .skill-lock.json with the new one
python install.py
```

Your custom skills in `.skill-lock.json` are preserved -- the installer merges updates with your existing definitions.

## Uninstalling

```bash
python install.py --uninstall
```

This removes all skill definitions added by the installer and restores backup copies of any modified configuration files.

## Troubleshooting

### Agent Not Detected

**Problem:** The installer says an agent is "not detected" even though you have it installed.

**Solution:** Agents are detected by checking for their config files and/or executable paths. If your agent uses a non-standard installation path, you can specify it manually:

```bash
python install.py --agent-path claude "/custom/path/to/claude"
```

### Skills Not Activating

**Problem:** Skills are installed but the agent doesn't seem to use them.

**Solution:**
1. Restart the agent after installation
2. Check that the skill trigger phrases match what you're typing
3. Verify the config file was written correctly (installer shows paths)
4. For Cursor, ensure `.cursorrules` is in your project root

### Conflicts with Existing Skills

**Problem:** You already have skills defined and don't want them overwritten.

**Solution:** The installer creates backups before modifying any file. Backups are stored in `~/.skill-pack-backups/` with timestamps. Restore any backup manually if needed.

### Permission Errors

**Problem:** Installer fails with permission denied.

**Solution:** Run with appropriate permissions for directories you're writing to. For system-wide agent configs, you may need `sudo`:

```bash
sudo python install.py
```

## Programmatic Usage

For CI/CD or automated setups, the installer can run in non-interactive mode:

```bash
python install.py --non-interactive --agents claude,cursor,copilot
```

This skips detection prompts and deploys only to the specified agents.
