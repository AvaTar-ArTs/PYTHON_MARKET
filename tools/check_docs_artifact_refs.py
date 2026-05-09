from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


DEFAULT_DOCS = [
    Path("DOCUMENTATION/REPO_COMPONENTS_REANALYSIS.md"),
    Path("DOCUMENTATION/DEEPDIVE_ARTIFACTS_CLUSTER_ANALYSIS.md"),
]
ARTIFACT_TOKEN_PATTERN = re.compile(r"`([^`\s]+\.(?:csv|md|json))`")
METADATA_BLOCK_PATTERN = re.compile(
    r"<!--\s*ARTIFACT_METADATA:START\s*-->(.*?)<!--\s*ARTIFACT_METADATA:END\s*-->",
    re.DOTALL,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check docs for artifact references missing from manifest."
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path("DOCUMENTATION/artifact_manifest.json"),
        help="Path to artifact manifest JSON file.",
    )
    parser.add_argument(
        "docs",
        nargs="*",
        type=Path,
        help="Docs to scan. Defaults to the two documentation analysis docs.",
    )
    return parser.parse_args()


def load_manifest_artifact_ids(manifest_path: Path) -> set[str]:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    return {
        str(artifact.get("artifact_id", "")).strip()
        for artifact in manifest.get("artifacts", [])
        if artifact.get("artifact_id")
    }


def extract_artifact_tokens(text: str) -> list[str]:
    blocks = METADATA_BLOCK_PATTERN.findall(text)
    target_text = "\n".join(blocks) if blocks else text
    return ARTIFACT_TOKEN_PATTERN.findall(target_text)


def main() -> int:
    args = parse_args()
    known_artifacts = load_manifest_artifact_ids(args.manifest)
    docs = args.docs or DEFAULT_DOCS

    unknown_refs: list[tuple[Path, str]] = []
    for doc in docs:
        doc_text = doc.read_text(encoding="utf-8")
        for token in extract_artifact_tokens(doc_text):
            if token not in known_artifacts:
                unknown_refs.append((doc, token))

    if unknown_refs:
        print("Unknown artifact refs:")
        for path, token in unknown_refs:
            print(f"{path}: {token}")
        return 1

    print("All artifact refs are present in manifest.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
