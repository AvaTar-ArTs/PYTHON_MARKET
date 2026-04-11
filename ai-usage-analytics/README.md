# MCPHooker Lite

**A lightweight, zero-dependency tool-usage logger for AI assistants.**

Log every tool call from Claude Code, Cursor, Qwen, Gemini, and any other AI coding assistant — with timestamps, duration, arguments, errors, and file-change tracking — to simple JSONL files.

One file. Zero dependencies. Works everywhere.

---

## Why This Exists

When you work with AI coding assistants all day, you lose visibility into what they're doing. Which tools do they call most? Which files get touched? How long do operations take? Are errors silently slipping through?

MCPHooker Lite answers these questions by intercepting every tool call at the hook level and writing a structured log entry. No daemons, no databases, no pip installs — just append-only JSONL files you can query with `jq`, grep, or any analytics pipeline.

---

## Features

- **Zero dependencies** — Python 3.7+ stdlib only, no `pip install`
- **Universal compatibility** — Works with Claude Code, Cursor, Qwen, Gemini, and any tool that supports hook/event callbacks
- **Two tracking modes**:
  - `hook.py` — lightweight mode: logs tool name, args keys, duration, status, errors, and source
  - `hook_v2.py` — file-aware mode: everything in v1 plus file path extraction, content hashing (MD5), and a dedicated file-change log
- **Structured JSONL output** — append-only, line-delimited JSON ready for streaming analytics
- **Source identification** — know which AI assistant made each call via `MCP_HOOKER_SOURCE` env var
- **Hook-compatible ACK format** — returns the `hookSpecificOutput` envelope that Claude Code and similar tools expect

---

## Quick Start

### 1. Test it locally

```bash
echo '{"event":"BeforeTool","tool":"Read","args":{"file_path":"test.py"}}' | python3 hook.py
cat ~/.mcphooker/tool-usage.jsonl
```

You'll see:
```json
{"ts": 1770581639.0, "tool": "Read", "source": "unknown", "status": "ok", "duration_ms": 0, "args_keys": ["file_path"], "error": null}
```

### 2. Wire it into Claude Code

Edit `~/.claude/settings.json`:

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

### 3. Identify the source

Set the `MCP_HOOKER_SOURCE` environment variable to tag which AI assistant is making calls:

```bash
MCP_HOOKER_SOURCE=claude python3 hook_v2.py
MCP_HOOKER_SOURCE=cursor python3 hook_v2.py
MCP_HOOKER_SOURCE=qwen   python3 hook_v2.py
MCP_HOOKER_SOURCE=gemini python3 hook_v2.py
```

---

## Output

All logs live in `~/.mcphooker/`:

```
~/.mcphooker/
├── tool-usage.jsonl     # Every tool call (both versions)
├── spans.jsonl          # Session/event spans (v1 only)
└── file-changes.jsonl   # File change records with hashes (v2 only)
```

### tool-usage.jsonl

```json
{"ts": 1770581639.0, "event": "BeforeTool", "tool": "Read", "source": "claude", "status": "ok", "duration_ms": 45, "args_keys": ["file_path"], "files": ["/Users/steven/project/app.py"], "file_hashes": {"/Users/steven/project/app.py": "a1b2c3d4e5f6"}, "error": null}
{"ts": 1770581700.0, "event": "AfterTool", "tool": "Edit", "source": "cursor", "status": "ok", "duration_ms": 120, "args_keys": ["file_path", "old_string", "new_string"], "files": ["/Users/steven/project/app.py"], "file_hashes": {"/Users/steven/project/app.py": "f6e5d4c3b2a1"}, "error": null}
{"ts": 1770581800.0, "event": "PreToolUse", "tool": "Bash", "source": "qwen", "status": "error", "duration_ms": 3000, "args_keys": ["command"], "files": [], "file_hashes": {}, "error": "exit code 1"}
```

### file-changes.jsonl (v2 only)

```json
{"ts": 1770581700.0, "file": "/Users/steven/project/app.py", "tool": "Edit", "source": "cursor", "hash": "f6e5d4c3b2a1", "event": "AfterTool"}
```

---

## Querying Your Logs

```bash
# Most-used tools today
cat ~/.mcphooker/tool-usage.jsonl | jq -s 'group_by(.tool) | map({tool: .[0].tool, count: length}) | sort_by(.count) | reverse'

# Slowest operations
cat ~/.mcphooker/tool-usage.jsonl | jq -s 'sort_by(.duration_ms) | reverse | .[0:10] | .[] | {tool, duration_ms, source}'

# Usage by AI assistant
cat ~/.mcphooker/tool-usage.jsonl | jq -s 'group_by(.source) | map({source: .[0].source, count: length})'

# Error rate
cat ~/.mcphooker/tool-usage.jsonl | jq -s '{total: length, errors: map(select(.error != null)) | length}'

# Files most often edited
cat ~/.mcphooker/file-changes.jsonl | jq -s 'group_by(.file) | map({file: .[0].file, edits: length}) | sort_by(.edits) | reverse | .[0:10]'

# Timeline of activity
cat ~/.mcphooker/tool-usage.jsonl | jq -s '[.[] | {ts: (.ts | todate), tool}]'
```

---

## Which Version to Use

| Feature | `hook.py` (v1) | `hook_v2.py` (v2) |
|---|---|---|
| Tool call logging | Yes | Yes |
| Duration tracking | Yes | Yes |
| Error logging | Yes | Yes |
| Source identification | Yes | Yes |
| Session span logging | Yes | No |
| File path extraction | No | Yes |
| Content hashing (MD5) | No | Yes |
| File-change log | No | Yes |
| Bash command parsing | No | Yes |

**Use v1** if you want the simplest possible logger with session tracing.
**Use v2** if you care about which files are being touched and how they change over time.

---

## License

MIT — use it however you want.
