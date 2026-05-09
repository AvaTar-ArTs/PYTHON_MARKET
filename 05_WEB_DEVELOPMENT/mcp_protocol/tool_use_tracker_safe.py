import json
import os
import time
from typing import Any, Dict, Optional

LOG_PATH = os.environ.get(
    "MCP_HOOKER_TOOL_LOG", "/Users/steven/mcPHooker/logs/tool-usage.jsonl"
)


def _ensure_log_dir(path: str) -> None:
    dir_name = os.path.dirname(path)
    if dir_name:
        os.makedirs(dir_name, exist_ok=True)


def _shape_args(args: Dict[str, Any]) -> Dict[str, Any]:
    keys = sorted(args.keys()) if isinstance(args, dict) else []
    return {"args_keys": keys, "args_size": len(keys)}


def track_tool(
    tool_name: str,
    args: Dict[str, Any],
    status: str,
    duration_ms: int,
    error: Optional[str],
) -> None:
    _ensure_log_dir(LOG_PATH)
    record = {
        "tool": tool_name,
        "status": status,
        "duration_ms": duration_ms,
        "error": error,
        "timestamp_ms": int(time.time() * 1000),
    }
    record.update(_shape_args(args))

    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")
