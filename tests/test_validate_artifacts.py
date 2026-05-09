import json
import subprocess
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = REPO_ROOT / "tools" / "validate_artifacts.py"


def _run_validator(
    manifest_path: Path, root_path: Path
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            sys.executable,
            str(SCRIPT_PATH),
            "--manifest",
            str(manifest_path),
            "--root",
            str(root_path),
        ],
        capture_output=True,
        text=True,
        check=False,
    )


def test_returns_non_zero_when_tier1_artifact_is_missing(tmp_path: Path) -> None:
    manifest_path = tmp_path / "artifact_manifest.json"
    manifest_path.write_text(
        json.dumps(
            {
                "version": "1.0.0",
                "artifacts": [
                    {
                        "artifact_id": "required.csv",
                        "path": "required.csv",
                        "tier": "tier1",
                    },
                    {
                        "artifact_id": "optional.md",
                        "path": "optional.md",
                        "tier": "tier2",
                    },
                ],
            }
        ),
        encoding="utf-8",
    )
    (tmp_path / "optional.md").write_text("ok", encoding="utf-8")

    result = _run_validator(manifest_path=manifest_path, root_path=tmp_path)

    assert result.returncode != 0
    assert "required.csv | tier=tier1 | MISSING" in result.stdout
    assert "optional.md | tier=tier2 | OK" in result.stdout


def test_returns_zero_when_all_artifacts_exist(tmp_path: Path) -> None:
    manifest_path = tmp_path / "artifact_manifest.json"
    manifest_path.write_text(
        json.dumps(
            {
                "version": "1.0.0",
                "artifacts": [
                    {
                        "artifact_id": "required.csv",
                        "path": "required.csv",
                        "tier": "tier1",
                    },
                    {
                        "artifact_id": "optional.md",
                        "path": "optional.md",
                        "tier": "tier2",
                    },
                ],
            }
        ),
        encoding="utf-8",
    )
    (tmp_path / "required.csv").write_text("ok", encoding="utf-8")
    (tmp_path / "optional.md").write_text("ok", encoding="utf-8")

    result = _run_validator(manifest_path=manifest_path, root_path=tmp_path)

    assert result.returncode == 0
    assert "required.csv | tier=tier1 | OK" in result.stdout
    assert "optional.md | tier=tier2 | OK" in result.stdout
