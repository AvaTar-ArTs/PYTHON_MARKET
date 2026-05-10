from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path
from typing import Callable, Sequence


SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent

REQUIRED_MARKETPLACE_INPUTS = (
    "COMPREHENSIVE_SCAN_RESULTS.csv",
    "COMPREHENSIVE_CONTENT_SCAN.csv",
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run parallel marketplace verification gate."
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
        help="Repository root used to resolve artifact paths and marketplace inputs.",
    )
    parser.add_argument(
        "docs",
        nargs="*",
        type=Path,
        help="Optional doc files to pass to docs artifact reference checker.",
    )
    return parser.parse_args()


def run_subprocess_check(name: str, command: Sequence[str]) -> int:
    print(f"[RUN] {name}: {' '.join(command)}")
    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=False,
        cwd=str(REPO_ROOT),
    )
    if result.stdout:
        print(result.stdout.rstrip())
    if result.stderr:
        print(result.stderr.rstrip())
    print(
        f"[{ 'PASS' if result.returncode == 0 else 'FAIL' }] {name} (exit={result.returncode})"
    )
    return result.returncode


def run_marketplace_input_smoke_check(
    root: Path, required_inputs: Sequence[str] = REQUIRED_MARKETPLACE_INPUTS
) -> int:
    resolved_root = Path(root).resolve()
    missing = [name for name in required_inputs if not (resolved_root / name).exists()]
    if missing:
        missing_list = ", ".join(missing)
        print(
            f"[FAIL] marketplace_input_smoke (exit=1) missing under {resolved_root}: {missing_list}"
        )
        return 1

    print("[PASS] marketplace_input_smoke (exit=0)")
    return 0


def verify_parallel_system(
    root: Path,
    manifest: Path | None = None,
    docs: Sequence[Path] | None = None,
    run_check: Callable[[str, Sequence[str]], int] = run_subprocess_check,
) -> int:
    resolved_root = Path(root).resolve()
    resolved_manifest = (
        Path(manifest).resolve()
        if manifest is not None
        else (REPO_ROOT / "DOCUMENTATION/artifact_manifest.json").resolve()
    )
    docs = docs or []

    validate_cmd = [
        sys.executable,
        str(SCRIPT_DIR / "validate_artifacts.py"),
        "--manifest",
        str(resolved_manifest),
        "--root",
        str(resolved_root),
    ]
    docs_cmd = [
        sys.executable,
        str(SCRIPT_DIR / "check_docs_artifact_refs.py"),
        "--manifest",
        str(resolved_manifest),
    ]
    docs_cmd.extend(str(path) for path in docs)

    exit_codes = [
        run_check("validate_artifacts", validate_cmd),
        run_check("check_docs_artifact_refs", docs_cmd),
        run_marketplace_input_smoke_check(resolved_root),
    ]

    final_code = 0 if all(code == 0 for code in exit_codes) else 1
    print(f"[SUMMARY] parallel-system verification exit={final_code}")
    return final_code


def main() -> int:
    args = parse_args()
    return verify_parallel_system(
        root=args.root, manifest=args.manifest, docs=args.docs
    )


if __name__ == "__main__":
    raise SystemExit(main())
