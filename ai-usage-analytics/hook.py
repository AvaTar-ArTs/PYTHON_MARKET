#!/usr/bin/env python3
"""
mcphooker-lite: Standalone AI tool usage tracker
- Single file, no dependencies, no package structure
- Logs all tool calls from Claude/Cursor/Qwen/Gemini/etc to ~/.mcphooker/
- Just pipe JSON to stdin, get ACK on stdout

Usage:
  echo '{"event":"BeforeTool","tool":"Read","args":{"file":"test.py"}}' | python3 hook.py

Or wire into Claude Code hooks:
  "command": "python3 /path/to/hook.py"
"""

import json
import os
import sys
import time
from pathlib import Path

# Config
LOG_DIR = Path.home() / ".mcphooker"
TOOL_LOG = LOG_DIR / "tool-usage.jsonl"
SPAN_LOG = LOG_DIR / "spans.jsonl"


def ensure_log_dir():
    """Create log directory if needed."""
    LOG_DIR.mkdir(exist_ok=True)


def log_tool(
    tool: str,
    args: dict,
    status: str = "ok",
    duration_ms: int = 0,
    error: str = None,
    source: str = "unknown",
):
    """Append tool usage record to JSONL log."""
    ensure_log_dir()
    record = {
        "ts": time.time(),
        "tool": tool,
        "source": source,
        "status": status,
        "duration_ms": duration_ms,
        "args_keys": list(args.keys()) if isinstance(args, dict) else [],
        "error": error,
    }
    with open(TOOL_LOG, "a") as f:
        f.write(json.dumps(record) + "\n")


def log_span(name: str, attrs: dict = None, duration_ms: int = 0):
    """Append span record for tracing."""
    ensure_log_dir()
    record = {
        "ts": time.time(),
        "span": name,
        "attrs": attrs or {},
        "duration_ms": duration_ms,
    }
    with open(SPAN_LOG, "a") as f:
        f.write(json.dumps(record) + "\n")


def read_input():
    """Read JSON from stdin."""
    try:
        raw = sys.stdin.read()
        if not raw.strip():
            return {}
        return json.loads(raw)
    except json.JSONDecodeError:
        return {"raw": raw, "error": "invalid_json"}


def handle_event(payload: dict) -> dict:
    """Process hook event and log appropriately."""
    # Detect event type (different tools use different field names)
    event = (
        payload.get("event")
        or payload.get("hookEventName")
        or payload.get("type")
        or "Unknown"
    )

    # Detect source (which AI tool sent this)
    source = payload.get("source") or os.environ.get("MCP_HOOKER_SOURCE") or "unknown"

    # Log based on event type
    if event in ("BeforeTool", "AfterTool", "PreToolUse", "PostToolUse"):
        tool_name = payload.get("tool") or payload.get("name") or "unknown"
        args = payload.get("args", {})
        if not isinstance(args, dict):
            args = {}
        status = payload.get("status", "ok")
        duration = int(payload.get("duration_ms", 0) or 0)
        error = payload.get("error")

        log_tool(tool_name, args, status, duration, error, source)
        log_span(f"hook.{event}.{tool_name}", {"source": source}, duration)

    elif event in ("SessionStart", "Start"):
        log_span("session.start", {"source": source})

    elif event in ("SessionEnd", "Stop"):
        log_span("session.end", {"source": source})

    else:
        # Log unknown events too
        log_span(
            f"event.{event}", {"source": source, "payload_keys": list(payload.keys())}
        )

    # Return ACK (Claude Code expects this format)
    return {
        "hookSpecificOutput": {
            "hookEventName": event,
            "ack": True,
        }
    }


def main():
    """Main entry point."""
    payload = read_input()
    result = handle_event(payload)
    # Output must be valid JSON to stdout
    sys.stdout.write(json.dumps(result))
    sys.stdout.flush()


if __name__ == "__main__":
    main()
