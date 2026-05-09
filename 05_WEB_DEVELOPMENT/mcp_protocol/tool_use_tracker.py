import json
import os
import time
from typing import Any, Dict

LOG_PATH = os.environ.get(
    "MCP_HOOKER_TOOL_LOG", os.path.expanduser("~/.mcphooker/tool-usage.jsonl")
)


def log_tool_use(event: Dict[str, Any]) -> None:
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
    event.setdefault("ts", time.time())
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(event, ensure_ascii=False) + "\n")


def track_tool(
    tool_name: str,
    args: Dict[str, Any],
    status: str,
    duration_ms: int,
    error: str | None = None,
) -> None:
    log_tool_use(
        {
            "tool": tool_name,
            "status": status,
            "duration_ms": duration_ms,
            "args_keys": sorted(list(args.keys())) if isinstance(args, dict) else None,
            "error": error,
        }
    )
