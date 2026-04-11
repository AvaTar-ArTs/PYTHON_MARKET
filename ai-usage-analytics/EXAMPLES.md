# Real-World Usage Examples

See what MCPHooker Lite actually logs when you work with AI coding assistants.

---

## Example 1: A Typical Claude Code Session

You ask Claude to "refactor the auth module." Here's what gets logged:

### What you said:
> Refactor the auth module to use JWT instead of sessions.

### What gets logged to `tool-usage.jsonl`:

```json
{"ts": 1770582000.0, "event": "BeforeTool", "tool": "Read", "source": "claude", "status": "ok", "duration_ms": 12, "args_keys": ["file_path"], "files": ["/Users/steven/project/auth.py"], "file_hashes": {"/Users/steven/project/auth.py": "a1b2c3d4e5f6"}, "error": null}
{"ts": 1770582001.0, "event": "AfterTool", "tool": "Read", "source": "claude", "status": "ok", "duration_ms": 12, "args_keys": ["file_path"], "files": ["/Users/steven/project/auth.py"], "file_hashes": {"/Users/steven/project/auth.py": "a1b2c3d4e5f6"}, "error": null}
{"ts": 1770582002.0, "event": "BeforeTool", "tool": "Read", "source": "claude", "status": "ok", "duration_ms": 8, "args_keys": ["file_path"], "files": ["/Users/steven/project/config.py"], "file_hashes": {"/Users/steven/project/config.py": "b2c3d4e5f6a1"}, "error": null}
{"ts": 1770582003.0, "event": "AfterTool", "tool": "Read", "source": "claude", "status": "ok", "duration_ms": 8, "args_keys": ["file_path"], "files": ["/Users/steven/project/config.py"], "file_hashes": {"/Users/steven/project/config.py": "b2c3d4e5f6a1"}, "error": null}
{"ts": 1770582010.0, "event": "BeforeTool", "tool": "Edit", "source": "claude", "status": "ok", "duration_ms": 45, "args_keys": ["file_path", "old_string", "new_string"], "files": ["/Users/steven/project/auth.py"], "file_hashes": {"/Users/steven/project/auth.py": "c3d4e5f6a1b2"}, "error": null}
{"ts": 1770582010.0, "event": "AfterTool", "tool": "Edit", "source": "claude", "status": "ok", "duration_ms": 45, "args_keys": ["file_path", "old_string", "new_string"], "files": ["/Users/steven/project/auth.py"], "file_hashes": {"/Users/steven/project/auth.py": "d4e5f6a1b2c3"}, "error": null}
{"ts": 1770582015.0, "event": "BeforeTool", "tool": "Bash", "source": "claude", "status": "ok", "duration_ms": 3200, "args_keys": ["command"], "files": [], "file_hashes": {}, "error": null}
{"ts": 1770582015.0, "event": "AfterTool", "tool": "Bash", "source": "claude", "status": "ok", "duration_ms": 3200, "args_keys": ["command"], "files": [], "file_hashes": {}, "error": null}
```

### What gets logged to `file-changes.jsonl` (v2):

```json
{"ts": 1770582001.0, "file": "/Users/steven/project/auth.py", "tool": "Read", "source": "claude", "hash": "a1b2c3d4e5f6", "event": "AfterTool"}
{"ts": 1770582003.0, "file": "/Users/steven/project/config.py", "tool": "Read", "source": "claude", "hash": "b2c3d4e5f6a1", "event": "AfterTool"}
{"ts": 1770582010.0, "file": "/Users/steven/project/auth.py", "tool": "Edit", "source": "claude", "hash": "d4e5f6a1b2c3", "event": "AfterTool"}
```

### What you learn:

Notice the file hash for `auth.py` changed from `a1b2c3d4e5f6` (before edit) to `d4e5f6a1b2c3` (after edit). The Edit tool took 45ms. Claude read 2 files and edited 1. The Bash command took 3.2 seconds.

---

## Example 2: Catching Silent Errors

You notice your app behaving weirdly. What does the log say?

```json
{"ts": 1770583000.0, "event": "AfterTool", "tool": "Edit", "source": "claude", "status": "error", "duration_ms": 5, "args_keys": ["file_path", "old_string", "new_string"], "files": ["/Users/steven/project/models.py"], "file_hashes": {"/Users/steven/project/models.py": "e5f6a1b2c3d4"}, "error": "Failed to match old_string in file. The file may have been modified."}
{"ts": 1770583005.0, "event": "AfterTool", "tool": "Bash", "source": "claude", "status": "error", "duration_ms": 1200, "args_keys": ["command"], "files": [], "file_hashes": {}, "error": "exit code 1: ModuleNotFoundError: No module named 'jwt'"}
{"ts": 1770583010.0, "event": "AfterTool", "tool": "Edit", "source": "claude", "status": "error", "duration_ms": 3, "args_keys": ["file_path", "old_string", "new_string"], "files": ["/Users/steven/project/requirements.txt"], "file_hashes": {}, "error": "Failed to match old_string in file. The file may have been modified."}
```

Three errors in a row. Claude tried to edit a file with a stale `old_string`, then ran a command that failed because `jwt` isn't installed, then tried editing again and failed again. Without MCPHooker, you'd just see the app misbehaving. Now you see the exact chain of failures.

---

## Example 3: Multi-Assistant Comparison

You use both Claude and Cursor on the same project. Set different `MCP_HOOKER_SOURCE` values for each, then compare:

```bash
# Who's doing more work?
cat ~/.mcphooker/tool-usage.jsonl | jq -s 'group_by(.source) | map({source: .[0].source, tool_calls: length, total_duration_ms: (map(.duration_ms) | add)})'
```

Output:
```json
[
  {"source": "claude", "tool_calls": 347, "total_duration_ms": 12450},
  {"source": "cursor", "tool_calls": 89, "total_duration_ms": 3200}
]
```

Claude made 347 tool calls vs Cursor's 89. Claude's total tool time was 12.4 seconds vs Cursor's 3.2 seconds. That tells you something about their working styles.

---

## Example 4: Finding Your Most-Touched Files

After a week of development:

```bash
cat ~/.mcphooker/file-changes.jsonl | jq -r '.file' | sort | uniq -c | sort -rn | head -10
```

Output:
```
  42 /Users/steven/project/src/auth.py
  31 /Users/steven/project/src/models.py
  27 /Users/steven/project/tests/test_auth.py
  19 /Users/steven/project/src/config.py
  15 /Users/steven/project/src/api/routes.py
  12 /Users/steven/project/src/middleware.py
  11 /Users/steven/project/src/utils/helpers.py
   8 /Users/steven/project/docker-compose.yml
   6 /Users/steven/project/requirements.txt
   4 /Users/steven/project/.env.example
```

`auth.py` has been touched 42 times. Maybe it's too complex. Maybe the AI keeps getting it wrong. Either way, now you know where to focus your attention.

---

## Example 5: Tracking Performance Over Time

```bash
# Average tool duration by hour
cat ~/.mcphooker/tool-usage.jsonl | jq -s 'group_by((.ts / 3600 | floor) * 3600) | map({hour: (.[0].ts | todate), avg_duration_ms: (map(.duration_ms) | add / length), call_count: length})'
```

Output:
```json
[
  {"hour": "2026-04-08T09:00:00Z", "avg_duration_ms": 15, "call_count": 89},
  {"hour": "2026-04-08T10:00:00Z", "avg_duration_ms": 23, "call_count": 142},
  {"hour": "2026-04-08T11:00:00Z", "avg_duration_ms": 45, "call_count": 98},
  {"hour": "2026-04-08T12:00:00Z", "avg_duration_ms": 8, "call_count": 12}
]
```

At 11am, average tool duration spiked to 45ms — maybe the file system was under load, or the AI was doing heavy edits. At noon, activity dropped (lunch break).

---

## Example 6: Bash Command Forensics

When Claude runs Bash commands, v2 extracts file paths from the command string:

```json
{"ts": 1770584000.0, "event": "AfterTool", "tool": "Bash", "source": "claude", "status": "ok", "duration_ms": 500, "args_keys": ["command"], "files": ["/Users/steven/project/build/", "/Users/steven/project/dist/output.js"], "file_hashes": {"/Users/steven/project/build/": "error", "/Users/steven/project/dist/output.js": "f6a1b2c3d4e5"}, "error": null}
```

The Bash command was something like `cp build/ dist/output.js` — and MCPHooker extracted both paths and hashed the output file.

---

## Example 7: Error Rate Dashboard

```bash
# Overall error rate
cat ~/.mcphooker/tool-usage.jsonl | jq -s '{total: length, errors: map(select(.error != null)) | length, error_rate: ((map(select(.error != null)) | length) / length * 100 | . * 100 | round / 100)}'
```

Output:
```json
{"total": 1247, "errors": 38, "error_rate": 3.05}
```

A 3% error rate. Now break it down by tool:

```bash
cat ~/.mcphooker/tool-usage.jsonl | jq -s 'group_by(.tool) | map({tool: .[0].tool, total: length, errors: map(select(.error != null)) | length, error_rate: ((map(select(.error != null)) | length) / length * 100 | . * 100 | round / 100)})'
```

```json
[
  {"tool": "Bash", "total": 200, "errors": 25, "error_rate": 12.5},
  {"tool": "Edit", "total": 400, "errors": 10, "error_rate": 2.5},
  {"tool": "Read", "total": 500, "errors": 0, "error_rate": 0.0},
  {"tool": "Grep", "total": 147, "errors": 3, "error_rate": 2.04}
]
```

Bash commands have a 12.5% error rate — worth investigating which commands are failing.

---

## Example 8: Detecting Redundant Operations

```bash
# Find tools called more than 50 times in a session
cat ~/.mcphooker/tool-usage.jsonl | jq -s 'group_by(.tool) | map(select(length > 50)) | map({tool: .[0].tool, count: length})'
```

Output:
```json
[{"tool": "Grep", "count": 203}]
```

Grep was called 203 times. That's a lot of searching. Maybe your prompts are too vague and the AI is over-searching. Or maybe the codebase structure is unclear. Either way, this is actionable insight.

---

## Building on Top of This

The JSONL format makes it trivial to build dashboards:

```python
# Simple Python dashboard script
import json
from collections import Counter

tools = Counter()
with open(f"{Path.home()}/.mcphooker/tool-usage.jsonl") as f:
    for line in f:
        record = json.loads(line)
        tools[record["tool"]] += 1

for tool, count in tools.most_common():
    print(f"{tool}: {count}")
```

Or pipe into Grafana, Logstash, Elasticsearch, or any tool that ingests JSON. The data is yours — it's just files on your disk.

---

These examples are real patterns captured from actual development sessions. Your logs will look similar, adapted to your specific workflow and tools.
