from __future__ import annotations

import argparse
import json
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate artifact paths listed in artifact manifest."
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path("DOCUMENTATION/artifact_manifest.json"),
        help="Path to artifact manifest JSON file.",
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path("."),
        help="Repository root used to resolve artifact paths.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    root = args.root.resolve()

    missing_tier1 = False
    for artifact in manifest.get("artifacts", []):
        artifact_id = artifact.get("artifact_id", "<unknown>")
        tier = artifact.get("tier", "<unknown>")
        artifact_path = root / artifact.get("path", "")
        exists = artifact_path.exists()
        status = "OK" if exists else "MISSING"
        print(f"{artifact_id} | tier={tier} | {status}")
        if tier == "tier1" and not exists:
            missing_tier1 = True

    return 1 if missing_tier1 else 0


if __name__ == "__main__":
    raise SystemExit(main())
