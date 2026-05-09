import json
import subprocess
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = REPO_ROOT / "tools" / "check_docs_artifact_refs.py"


def _run_checker(
    manifest_path: Path,
    docs: list[Path] | None = None,
    cwd: Path | None = None,
) -> subprocess.CompletedProcess[str]:
    cmd = [
        sys.executable,
        str(SCRIPT_PATH),
        "--manifest",
        str(manifest_path),
    ]
    if docs:
        cmd.extend(str(doc) for doc in docs)

    return subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        check=False,
        cwd=str(cwd) if cwd else None,
    )


def test_returns_non_zero_and_reports_unknown_artifact_refs(tmp_path: Path) -> None:
    manifest_path = tmp_path / "artifact_manifest.json"
    manifest_path.write_text(
        json.dumps(
            {
                "artifacts": [
                    {"artifact_id": "known.csv"},
                    {"artifact_id": "known.md"},
                ]
            }
        ),
        encoding="utf-8",
    )
    doc_path = tmp_path / "doc.md"
    doc_path.write_text(
        "Known: `known.csv`.\nUnknown: `missing.json`.\n",
        encoding="utf-8",
    )

    result = _run_checker(manifest_path=manifest_path, docs=[doc_path])

    assert result.returncode == 1
    assert str(doc_path) in result.stdout
    assert "missing.json" in result.stdout


def test_returns_zero_when_all_refs_are_present_in_manifest(tmp_path: Path) -> None:
    manifest_path = tmp_path / "artifact_manifest.json"
    manifest_path.write_text(
        json.dumps(
            {
                "artifacts": [
                    {"artifact_id": "known.csv"},
                    {"artifact_id": "known.md"},
                    {"artifact_id": "known.json"},
                ]
            }
        ),
        encoding="utf-8",
    )
    doc_path = tmp_path / "doc.md"
    doc_path.write_text(
        (
            "Refs: `known.csv`, `known.md`, `known.json`.\n"
            "Ignore this plain token: unknown.csv\n"
        ),
        encoding="utf-8",
    )

    result = _run_checker(manifest_path=manifest_path, docs=[doc_path])

    assert result.returncode == 0
    assert "Unknown artifact refs" not in result.stdout


def test_uses_default_docs_when_no_file_list_is_provided(tmp_path: Path) -> None:
    docs_dir = tmp_path / "DOCUMENTATION"
    docs_dir.mkdir(parents=True)
    manifest_path = docs_dir / "artifact_manifest.json"
    manifest_path.write_text(
        json.dumps({"artifacts": [{"artifact_id": "known.csv"}]}),
        encoding="utf-8",
    )
    (docs_dir / "REPO_COMPONENTS_REANALYSIS.md").write_text(
        "Safe ref: `known.csv`\n",
        encoding="utf-8",
    )
    (docs_dir / "DEEPDIVE_ARTIFACTS_CLUSTER_ANALYSIS.md").write_text(
        "Safe ref: `known.csv`\n",
        encoding="utf-8",
    )

    result = _run_checker(manifest_path=manifest_path, docs=None, cwd=tmp_path)

    assert result.returncode == 0
