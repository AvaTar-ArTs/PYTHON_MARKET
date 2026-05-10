import json
import subprocess
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = REPO_ROOT / "tools" / "plan_artifact_cleanup.py"


def _run_planner(
    manifest_path: Path,
    root_path: Path,
    archive_root: Path,
    dry_run: bool = True,
) -> subprocess.CompletedProcess[str]:
    cmd = [
        sys.executable,
        str(SCRIPT_PATH),
        "--manifest",
        str(manifest_path),
        "--root",
        str(root_path),
        "--archive-root",
        str(archive_root),
    ]
    if dry_run:
        cmd.append("--dry-run")

    return subprocess.run(cmd, capture_output=True, text=True, check=False)


def test_dry_run_prints_proposed_move_list_without_modifying_files(
    tmp_path: Path,
) -> None:
    root_path = tmp_path / "workspace"
    root_path.mkdir()
    archive_root = tmp_path / "archive"
    archive_root.mkdir()

    history_file = root_path / "historical" / "legacy.csv"
    history_file.parent.mkdir(parents=True)
    history_file.write_text("legacy", encoding="utf-8")

    tier1_file = root_path / "active" / "required.csv"
    tier1_file.parent.mkdir(parents=True)
    tier1_file.write_text("active", encoding="utf-8")

    manifest_path = tmp_path / "artifact_manifest.json"
    manifest_path.write_text(
        json.dumps(
            {
                "version": "1.0.0",
                "artifacts": [
                    {
                        "artifact_id": "legacy.csv",
                        "path": "historical/legacy.csv",
                        "tier": "tier3",
                        "owner": "legacy_scan.py",
                        "consumers": [],
                    },
                    {
                        "artifact_id": "required.csv",
                        "path": "active/required.csv",
                        "tier": "tier1",
                        "owner": "scan.py",
                        "consumers": ["run_all_marketplaces.py"],
                    },
                ],
            }
        ),
        encoding="utf-8",
    )

    result = _run_planner(
        manifest_path=manifest_path,
        root_path=root_path,
        archive_root=archive_root,
        dry_run=True,
    )

    assert result.returncode == 0
    assert "PROPOSED MOVE" in result.stdout
    assert "historical/legacy.csv" in result.stdout
    assert "tier=tier3" in result.stdout
    assert str(archive_root / "tier3" / "historical" / "legacy.csv") in result.stdout

    assert history_file.exists()
    assert not (archive_root / "tier3" / "historical" / "legacy.csv").exists()
    assert tier1_file.exists()
