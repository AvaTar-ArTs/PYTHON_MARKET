from __future__ import annotations

import argparse
import re
from pathlib import Path

START_MARKER = "<!-- ARTIFACT_METADATA:START -->"
END_MARKER = "<!-- ARTIFACT_METADATA:END -->"
METADATA_BLOCK_PATTERN = re.compile(
    rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}\n*",
    re.DOTALL,
)
DEFAULT_DOCS = [
    Path("MASTER_INDEX.md"),
    Path("COMPREHENSIVE_CONTENT_SCAN_RESULTS.md"),
    Path("DOCUMENTATION/REPO_COMPONENTS_REANALYSIS.md"),
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Insert or update artifact metadata blocks in operational docs."
    )
    parser.add_argument(
        "--last-verified",
        required=True,
        help="Date stamp to place in metadata (for example: 2026-04-26).",
    )
    parser.add_argument(
        "--source-artifact",
        action="append",
        default=[],
        dest="source_artifacts",
        help="Artifact ID to list in source artifacts (repeatable).",
    )
    parser.add_argument(
        "docs",
        nargs="*",
        type=Path,
        help="Docs to update. Defaults to the three operational docs.",
    )
    return parser.parse_args()


def render_metadata_block(last_verified: str, source_artifacts: list[str]) -> str:
    normalized_artifacts = sorted(
        {item.strip() for item in source_artifacts if item.strip()}
    )
    lines = [
        START_MARKER,
        f"**Last verified:** {last_verified}",
        "**Source artifacts:**",
    ]
    lines.extend(f"- `{artifact}`" for artifact in normalized_artifacts)
    lines.append(END_MARKER)
    return "\n".join(lines) + "\n\n"


def insert_after_first_heading(content: str, metadata_block: str) -> str:
    lines = content.splitlines(keepends=True)
    for index, line in enumerate(lines):
        if line.lstrip().startswith("#"):
            insert_idx = index + 1
            if insert_idx < len(lines) and lines[insert_idx].strip() == "":
                insert_idx += 1
            return (
                "".join(lines[:insert_idx])
                + metadata_block
                + "".join(lines[insert_idx:])
            )
    return metadata_block + content


def update_doc(content: str, metadata_block: str) -> str:
    if METADATA_BLOCK_PATTERN.search(content):
        return METADATA_BLOCK_PATTERN.sub(metadata_block, content, count=1)
    return insert_after_first_heading(content, metadata_block)


def main() -> int:
    args = parse_args()
    docs = args.docs or DEFAULT_DOCS
    metadata_block = render_metadata_block(args.last_verified, args.source_artifacts)

    for doc_path in docs:
        original = doc_path.read_text(encoding="utf-8")
        updated = update_doc(original, metadata_block)
        if updated != original:
            doc_path.write_text(updated, encoding="utf-8")
        print(f"updated {doc_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
