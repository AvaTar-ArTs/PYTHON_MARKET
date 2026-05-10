#!/usr/bin/env python3
"""
Read one Qwen_History JSON, sort all keys, organize structure, pretty-format.
Preserves every field and value; only reorders keys and whitespace.
"""
import json
import sys
from pathlib import Path

# Top-level key order for readability (then alpha for any extra)
TOP_ORDER = ("error", "request", "response", "system", "timestamp")
REQUEST_ORDER = ("model", "messages")
# Message object: role first, then content / tool_calls / tool_call_id etc. (alpha)
CONTENT_PART_ORDER = ("text", "type")
FUNCTION_ORDER = ("arguments", "name")


def sort_key_for(key: str, order: tuple) -> int:
    try:
        return order.index(key)
    except ValueError:
        return len(order) + (0 if key < "a" else 1)


def deep_sort_keys(obj, parent_key=""):
    """Return a copy with all dict keys sorted. Lists and primitives unchanged."""
    if isinstance(obj, dict):
        if parent_key == "request":
            order = REQUEST_ORDER
        else:
            order = TOP_ORDER
        items = list(obj.items())
        items.sort(key=lambda p: (sort_key_for(p[0], order), p[0]))
        return {k: deep_sort_keys(v, k) for k, v in items}
    if isinstance(obj, list):
        return [deep_sort_keys(i, parent_key) for i in obj]
    return obj


def main():
    src = Path(
        "/Users/steven/AI_Chats/Qwen_History/openai-2026-02-13T05-50-16.480Z-6d108d35.json"
    )
    if len(sys.argv) > 1:
        src = Path(sys.argv[1])

    if not src.exists():
        print(f"File not found: {src}", file=sys.stderr)
        sys.exit(1)

    with open(src, "r", encoding="utf-8") as f:
        data = json.load(f)

    organized = deep_sort_keys(data)

    out = src.parent / (src.stem + "-organized.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(organized, f, indent=2, ensure_ascii=False)

    # Analysis: counts only (no content removed)
    req = data.get("request") or {}
    messages = req.get("messages") or []
    role_counts = {}
    for m in messages:
        r = m.get("role", "?")
        role_counts[r] = role_counts.get(r, 0) + 1

    analysis_lines = [
        "# Qwen_History organized export",
        "",
        f"**Source:** `{src.name}`",
        f"**Output:** `{out.name}`",
        "",
        "## Structure (keys sorted, content unchanged)",
        "",
        "| Top-level key | Present |",
        "|---------------|---------|",
    ]
    for k in TOP_ORDER:
        analysis_lines.append(f"| `{k}` | {'yes' if k in data else 'no'} |")
    for k in sorted(data.keys()):
        if k not in TOP_ORDER:
            analysis_lines.append(f"| `{k}` | yes |")

    analysis_lines.extend(
        [
            "",
            "## Request",
            "",
            f"- **model:** `{req.get('model', '')}`",
            f"- **messages:** {len(messages)} items",
            "",
            "### Message roles (in order, nothing removed)",
            "",
            "| Role | Count |",
            "|------|-------|",
        ]
    )
    for r, c in sorted(role_counts.items()):
        analysis_lines.append(f"| `{r}` | {c} |")
    analysis_lines.extend(
        [
            "",
            "## Note",
            "",
            "Full content is in the JSON; this file is analysis only. Organized JSON has all keys sorted and pretty-printed.",
            "",
        ]
    )

    analysis_path = src.parent / (src.stem + "-organized-ANALYSIS.md")
    with open(analysis_path, "w", encoding="utf-8") as f:
        f.write("\n".join(analysis_lines))

    print(f"Written: {out}")
    print(f"Written: {analysis_path}")
    print(f"Messages: {len(messages)} | Roles: {role_counts}")


if __name__ == "__main__":
    main()
