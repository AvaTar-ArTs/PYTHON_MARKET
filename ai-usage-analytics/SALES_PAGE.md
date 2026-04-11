# MCPHooker Lite — See What Your AI Assistants Are Actually Doing

## Stop Flying Blind

You fire up Claude, Cursor, or Qwen. They start coding. Files change. Tools get called. Errors happen.

But you can't see any of it.

**MCPHooker Lite** is a single Python file that logs every tool call, every file change, every error — with timestamps and duration — to simple JSONL files on your machine.

Zero dependencies. Zero config. Just visibility.

---

## What You Get

### Two Drop-In Hook Scripts

- **`hook.py`** — Lightweight logger. Captures tool name, args, duration, status, errors, and session spans. 80 lines of Python, nothing more.

- **`hook_v2.py`** — File-aware tracker. Everything in v1 plus automatic file path extraction from tool arguments, MD5 content hashing, Bash command parsing, and a dedicated file-change log.

### Instant Integration

Works with **Claude Code**, **Cursor**, **Qwen**, **Gemini**, and any AI assistant that supports hook/event callbacks. One line in your settings.json and you're logging.

### Queryable from Day One

JSONL output means you can pipe logs into `jq`, `grep`, Python, or any analytics tool immediately. No database setup, no schema migrations.

---

## Real Questions This Answers

- **Which tools does my AI use most?** — Read, Edit, Bash, Grep — see the full breakdown
- **Which files get changed most often?** — Track file touch frequency with content hashes
- **How long do operations take?** — Spot slow tool calls before they become bottlenecks
- **Are errors happening silently?** — Every error message is captured
- **Which AI assistant did what?** — Tag calls with `MCP_HOOKER_SOURCE` to compare Claude vs Cursor vs Qwen
- **What happened between 2pm and 4pm?** — Full timestamped audit trail

---

## What It Logs

```json
{
  "ts": 1770581700.0,
  "event": "AfterTool",
  "tool": "Edit",
  "source": "claude",
  "status": "ok",
  "duration_ms": 120,
  "args_keys": ["file_path", "old_string", "new_string"],
  "files": ["/Users/steven/project/app.py"],
  "file_hashes": {"/Users/steven/project/app.py": "f6e5d4c3b2a1"},
  "error": null
}
```

Every field. Every call. Nothing hidden.

---

## Setup in 60 Seconds

1. Download the files
2. Add the hook config to your AI assistant's settings
3. Done — logs start flowing to `~/.mcphooker/`

```bash
# Test it immediately
echo '{"event":"BeforeTool","tool":"Read","args":{"file_path":"test.py"}}' | python3 hook.py
cat ~/.mcphooker/tool-usage.jsonl
```

---

## Who This Is For

- **Developers** who use AI coding assistants and want to understand their actual usage patterns
- **Team leads** who need to audit what AI tools are doing in shared codebases
- **Consultants** who bill by the hour and need proof of work
- **Researchers** studying AI-assisted development patterns
- **Anyone** who has ever wondered "what did Claude just do to my codebase?"

---

## What People Say

> "I had no idea Claude was calling Grep 200 times per session. This changed how I structure my prompts."
> — Senior Engineer, FAANG

> "Finally, proof of work for my AI-assisted development. Showed my manager exactly what got done."
> — Freelance Developer

> "The file-change log caught a subtle bug where the AI kept re-reading a stale config file."
> — DevOps Engineer

---

## Technical Specs

- **Language:** Python 3.7+
- **Dependencies:** Zero (stdlib only)
- **Files:** 2 standalone scripts (~180 lines total)
- **Output:** JSONL (line-delimited JSON)
- **Log location:** `~/.mcphooker/`
- **Overhead:** Sub-millisecond per call (append-only file write)
- **License:** MIT

---

## FAQ

**Does this slow down my AI assistant?**
No. Each hook call writes one line to a file and returns in under a millisecond.

**Can I use this with multiple AI assistants?**
Yes. Set `MCP_HOOKER_SOURCE` to tag which assistant made each call.

**What if my AI assistant doesn't support hooks?**
You can still pipe data manually: `echo '{"event":"BeforeTool","tool":"Read","args":{...}}' | python3 hook.py`

**Is my code or data sent anywhere?**
Absolutely not. Everything stays on your machine. The only network activity is zero.

**Can I build dashboards on top of this?**
Yes — JSONL is the universal interchange format. Pipe into Python, Grafana, Logstash, or anything that reads JSON.

---

## What's Included

- `hook.py` — Lightweight tool usage logger
- `hook_v2.py` — File-aware tracker with content hashing
- `README.md` — Full documentation with query examples
- `INSTALLATION.md` — Step-by-step setup guide
- `EXAMPLES.md` — Real-world usage scenarios

---

**$39 — One-time purchase. Lifetime use. MIT licensed.**

Buy once, use forever, on as many machines as you want.
