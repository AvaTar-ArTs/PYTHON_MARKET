import subprocess
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = REPO_ROOT / "tools" / "update_docs_artifact_metadata.py"


def _run_updater(
    docs: list[Path],
    *,
    last_verified: str,
    source_artifacts: list[str],
    cwd: Path | None = None,
) -> subprocess.CompletedProcess[str]:
    source_args: list[str] = []
    for artifact in source_artifacts:
        source_args.extend(["--source-artifact", artifact])

    cmd = [
        sys.executable,
        str(SCRIPT_PATH),
        "--last-verified",
        last_verified,
        *source_args,
        *[str(doc) for doc in docs],
    ]
    return subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        check=False,
        cwd=str(cwd) if cwd else None,
    )


def test_inserts_metadata_block_when_missing(tmp_path: Path) -> None:
    doc = tmp_path / "MASTER_INDEX.md"
    doc.write_text("# Header\n\nBody text.\n", encoding="utf-8")

    result = _run_updater(
        [doc],
        last_verified="2026-04-26",
        source_artifacts=["COMPREHENSIVE_CONTENT_SCAN.csv", "DISCOVERED_CONTENT.csv"],
    )

    assert result.returncode == 0
    updated = doc.read_text(encoding="utf-8")
    assert "<!-- ARTIFACT_METADATA:START -->" in updated
    assert "**Last verified:** 2026-04-26" in updated
    assert "- `COMPREHENSIVE_CONTENT_SCAN.csv`" in updated
    assert "- `DISCOVERED_CONTENT.csv`" in updated
    assert "<!-- ARTIFACT_METADATA:END -->" in updated


def test_replaces_existing_metadata_block_deterministically(tmp_path: Path) -> None:
    doc = tmp_path / "COMPREHENSIVE_CONTENT_SCAN_RESULTS.md"
    doc.write_text(
        (
            "# Scan Results\n\n"
            "<!-- ARTIFACT_METADATA:START -->\n"
            "**Last verified:** 2025-01-01\n"
            "**Source artifacts:**\n"
            "- `old.csv`\n"
            "<!-- ARTIFACT_METADATA:END -->\n\n"
            "Content.\n"
        ),
        encoding="utf-8",
    )

    result = _run_updater(
        [doc],
        last_verified="2026-04-26",
        source_artifacts=["COMPREHENSIVE_SCAN_RESULTS.csv", "CONTENT_SCAN_SUMMARY.md"],
    )

    assert result.returncode == 0
    updated = doc.read_text(encoding="utf-8")
    assert updated.count("<!-- ARTIFACT_METADATA:START -->") == 1
    assert "**Last verified:** 2026-04-26" in updated
    assert "- `old.csv`" not in updated
    assert "- `COMPREHENSIVE_SCAN_RESULTS.csv`" in updated
    assert "- `CONTENT_SCAN_SUMMARY.md`" in updated


def test_is_idempotent_for_same_inputs(tmp_path: Path) -> None:
    doc = tmp_path / "DOCUMENTATION_REPO_COMPONENTS_REANALYSIS.md"
    doc.write_text("# Components\n\nDetails.\n", encoding="utf-8")

    first = _run_updater(
        [doc],
        last_verified="2026-04-26",
        source_artifacts=["COMPREHENSIVE_CONTENT_SCAN.csv"],
    )
    assert first.returncode == 0
    first_contents = doc.read_text(encoding="utf-8")

    second = _run_updater(
        [doc],
        last_verified="2026-04-26",
        source_artifacts=["COMPREHENSIVE_CONTENT_SCAN.csv"],
    )
    assert second.returncode == 0
    second_contents = doc.read_text(encoding="utf-8")

    assert first_contents == second_contents
