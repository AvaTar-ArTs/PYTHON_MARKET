#!/usr/bin/env python3
"""
mcphooker-lite v2: File-aware tool tracker
- Tracks which files are touched by AI tools
- Computes content hashes to detect changes
- Logs file paths alongside tool calls

Usage:
  echo '{"event":"BeforeTool","tool":"Edit","args":{"file_path":"/path/to/file.txt"}}' | python3 hook_v2.py
"""

import hashlib
import json
import os
import sys
import time
from pathlib import Path

# Config
LOG_DIR = Path.home() / ".mcphooker"
TOOL_LOG = LOG_DIR / "tool-usage.jsonl"
FILE_LOG = LOG_DIR / "file-changes.jsonl"  # NEW: dedicated file change log

# Tools that touch files
FILE_TOOLS = {
    "Read": ["file_path", "path"],
    "Write": ["file_path", "path"],
    "Edit": ["file_path", "path"],
    "MultiEdit": ["file_path", "path"],
    "NotebookEdit": ["notebook_path"],
    "Glob": ["path", "pattern"],
    "Grep": ["path"],
}

# Bash commands that move/copy files
BASH_FILE_COMMANDS = ["mv", "cp", "rm", "mkdir", "touch", "cat", "head", "tail"]


def ensure_log_dir():
    LOG_DIR.mkdir(exist_ok=True)


def file_hash(path: str) -> str:
    """Compute MD5 hash of file content. Returns 'missing' if file doesn't exist."""
    try:
        p = Path(path).expanduser()
        if p.exists() and p.is_file():
            return hashlib.md5(p.read_bytes()).hexdigest()[:12]
        return "missing"
    except Exception:
        return "error"


def extract_file_paths(tool: str, args: dict) -> list:
    """Extract file paths from tool arguments."""
    paths = []

    # Check known file tools
    if tool in FILE_TOOLS:
        for key in FILE_TOOLS[tool]:
            if key in args and args[key]:
                paths.append(str(args[key]))

    # Check for file_path in any args
    for key in ["file_path", "path", "notebook_path", "source", "destination"]:
        if key in args and args[key] and str(args[key]) not in paths:
            val = str(args[key])
            if "/" in val or val.startswith("~"):
                paths.append(val)

    return paths


def extract_bash_files(command: str) -> list:
    """Try to extract file paths from bash command."""
    paths = []
    if not command:
        return paths

    parts = command.split()
    for part in parts:
        # Skip flags
        if part.startswith("-"):
            continue
        # Look for path-like strings
        if "/" in part or part.startswith("~"):
            paths.append(part)

    return paths


def log_tool(record: dict):
    """Append tool usage record."""
    ensure_log_dir()
    with open(TOOL_LOG, "a") as f:
        f.write(json.dumps(record) + "\n")


def log_file_change(record: dict):
    """Append file change record."""
    ensure_log_dir()
    with open(FILE_LOG, "a") as f:
        f.write(json.dumps(record) + "\n")


def read_input():
    try:
        raw = sys.stdin.read()
        if not raw.strip():
            return {}
        return json.loads(raw)
    except json.JSONDecodeError:
        return {"raw": raw, "error": "invalid_json"}


def handle_event(payload: dict) -> dict:
    """Process hook event with file tracking."""
    event = (
        payload.get("event") or
        payload.get("hookEventName") or
        payload.get("type") or
        "Unknown"
    )

    source = payload.get("source") or os.environ.get("MCP_HOOKER_SOURCE", "unknown")
    tool = payload.get("tool") or payload.get("name") or "unknown"
    args = payload.get("args", {})
    if not isinstance(args, dict):
        args = {}

    status = payload.get("status", "ok")
    duration = int(payload.get("duration_ms", 0) or 0)
    error = payload.get("error")

    # Extract file paths
    file_paths = []
    if tool == "Bash":
        cmd = args.get("command", "")
        file_paths = extract_bash_files(cmd)
    else:
        file_paths = extract_file_paths(tool, args)

    # Compute hashes for files
    file_hashes = {}
    for fp in file_paths:
        file_hashes[fp] = file_hash(fp)

    # Log tool usage (enhanced)
    tool_record = {
        "ts": time.time(),
        "event": event,
        "tool": tool,
        "source": source,
        "status": status,
        "duration_ms": duration,
        "args_keys": list(args.keys()),
        "files": file_paths,
        "file_hashes": file_hashes,
        "error": error,
    }
    log_tool(tool_record)

    # Log file-specific changes (for file tools)
    if file_paths and event in ("AfterTool", "PostToolUse"):
        for fp in file_paths:
            file_record = {
                "ts": time.time(),
                "file": fp,
                "tool": tool,
                "source": source,
                "hash": file_hashes.get(fp, "unknown"),
                "event": event,
            }
            log_file_change(file_record)

    return {
        "hookSpecificOutput": {
            "hookEventName": event,
            "ack": True,
            "files_tracked": len(file_paths),
        }
    }


def main():
    payload = read_input()
    result = handle_event(payload)
    sys.stdout.write(json.dumps(result))
    sys.stdout.flush()


if __name__ == "__main__":
    main()
