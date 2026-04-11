# Installation Guide

Get MCPHooker Lite up and running in under 2 minutes.

---

## Prerequisites

- Python 3.7 or higher (already on virtually every Mac and Linux machine)
- No `pip install` needed
- No build tools, no compilers, no packages

---

## Step 1: Place the Files

Put `hook.py` and/or `hook_v2.py` somewhere permanent on your system. Good locations:

```
~/tools/mcphooker/hook.py
~/tools/mcphooker/hook_v2.py
```

Or anywhere you'll remember. They're standalone scripts — no directory structure required.

---

## Step 2: Test It Works

Open your terminal and run:

```bash
echo '{"event":"BeforeTool","tool":"Read","args":{"file_path":"test.py"}}' | python3 /path/to/hook.py
```

Then check the output:

```bash
cat ~/.mcphooker/tool-usage.jsonl
```

You should see a JSON line like:

```json
{"ts": 1770581639.0, "tool": "Read", "source": "unknown", "status": "ok", "duration_ms": 0, "args_keys": ["file_path"], "error": null}
```

If you see that, it's working.

---

## Step 3: Wire Into Your AI Assistant

### Claude Code

Edit `~/.claude/settings.json` (create it if it doesn't exist):

```json
{
  "hooks": {
    "PreToolUse": [{
      "matcher": ".*",
      "hooks": [{
        "type": "command",
        "command": "MCP_HOOKER_SOURCE=claude python3 /path/to/hook_v2.py"
      }]
    }],
    "PostToolUse": [{
      "matcher": ".*",
      "hooks": [{
        "type": "command",
        "command": "MCP_HOOKER_SOURCE=claude python3 /path/to/hook_v2.py"
      }]
    }]
  }
}
```

Replace `/path/to/hook_v2.py` with your actual file path.

### Cursor

Cursor supports similar hook mechanisms. Check your Cursor settings for hook configuration, or use the environment variable approach:

```bash
MCP_HOOKER_SOURCE=cursor python3 /path/to/hook_v2.py
```

### Qwen / Qwen Code

```bash
MCP_HOOKER_SOURCE=qwen python3 /path/to/hook_v2.py
```

### Gemini

```bash
MCP_HOOKER_SOURCE=gemini python3 /path/to/hook_v2.py
```

### Any Other Tool

If your AI assistant supports stdin-based hooks or event callbacks, pipe the JSON payload to the script:

```bash
echo '{"event":"BeforeTool","tool":"MyTool","args":{"key":"value"}}' | python3 /path/to/hook.py
```

---

## Step 4: Verify It's Working

After wiring it in, use your AI assistant normally for a few minutes. Then check:

```bash
# How many tool calls were logged?
wc -l ~/.mcphooker/tool-usage.jsonl

# What tools were called?
cat ~/.mcphooker/tool-usage.jsonl | jq -r '.tool' | sort | uniq -c | sort -rn

# If using v2, what files were touched?
cat ~/.mcphooker/file-changes.jsonl | jq -r '.file' | sort | uniq -c | sort -rn
```

---

## Log Directory Structure

After installation, this is what you'll have:

```
~/.mcphooker/
├── tool-usage.jsonl     # All tool calls (created automatically)
├── spans.jsonl          # Session spans (v1 only)
└── file-changes.jsonl   # File change records (v2 only)
```

The directory is created on first use. You don't need to create it yourself.

---

## Updating the Path

If you move the hook script to a different location later, just update the `command` path in your AI assistant's settings.json. No other changes needed — the log directory stays the same.

---

## Troubleshooting

**Nothing appears in the log:**
- Make sure the path to `hook.py` or `hook_v2.py` is correct in your settings
- Test manually with the `echo` command from Step 2
- Check that your AI assistant actually fires hooks

**I get a Python error:**
- Ensure you're running Python 3.7+ (`python3 --version`)
- The script uses only stdlib modules — if you get an import error, something is wrong with your Python installation

**The AI assistant hangs or errors:**
- The hook script writes to stdout (the ACK response). If your assistant captures or suppresses stdout, it may not get the expected response. Verify the ACK format matches what your assistant expects.

**Permission denied on the log directory:**
- Run `mkdir -p ~/.mcphooker && chmod 755 ~/.mcphooker`

---

## Uninstalling

1. Remove the hook entries from your AI assistant's settings.json
2. Delete the log directory: `rm -rf ~/.mcphooker/`
3. Delete the hook scripts

That's it — zero footprint.
