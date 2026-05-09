#!/usr/bin/env python3
"""Plan manifest-driven artifact cleanup actions."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path


DEFAULT_MANIFEST = Path("DOCUMENTATION/artifact_manifest.json")
DEFAULT_ARCHIVE_ROOT = Path("ARCHIVE/historical-artifacts")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Plan or apply archive moves for historical artifacts."
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=DEFAULT_MANIFEST,
        help="Artifact manifest path (default: DOCUMENTATION/artifact_manifest.json)",
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path("."),
        help="Workspace root that manifest paths are resolved from",
    )
    parser.add_argument(
        "--archive-root",
        type=Path,
        default=DEFAULT_ARCHIVE_ROOT,
        help="Archive root for historical artifacts",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print proposed move list only",
    )
    return parser.parse_args()


def load_manifest(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as handle:
        payload = json.load(handle)
    return payload.get("artifacts", [])


def build_actions(artifacts: list[dict], root: Path, archive_root: Path) -> list[dict]:
    actions: list[dict] = []
    for artifact in artifacts:
        tier = artifact.get("tier", "")
        rel_path = artifact.get("path")
        if not rel_path or tier == "tier1":
            continue

        source = root / rel_path
        target = archive_root / tier / rel_path
        actions.append(
            {
                "artifact_id": artifact.get("artifact_id", rel_path),
                "tier": tier,
                "source": source,
                "target": target,
                "exists": source.exists(),
            }
        )
    return actions


def print_actions(actions: list[dict]) -> None:
    if not actions:
        print("No historical artifacts matched cleanup routing rules.")
        return

    for action in actions:
        status = "READY" if action["exists"] else "MISSING"
        print(
            "PROPOSED MOVE | "
            f"tier={action['tier']} | {status} | "
            f"{action['source']} -> {action['target']}"
        )


def apply_actions(actions: list[dict]) -> int:
    moved = 0
    for action in actions:
        source = action["source"]
        target = action["target"]
        if not action["exists"]:
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(source), str(target))
        moved += 1
    print(f"Moved {moved} artifacts.")
    return 0


def main() -> int:
    args = parse_args()
    artifacts = load_manifest(args.manifest)
    actions = build_actions(artifacts, root=args.root, archive_root=args.archive_root)

    print_actions(actions)
    if args.dry_run:
        print("Dry-run mode: no files were modified.")
        return 0
    return apply_actions(actions)


if __name__ == "__main__":
    sys.exit(main())
