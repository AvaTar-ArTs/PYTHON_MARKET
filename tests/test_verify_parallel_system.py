import importlib.util
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = REPO_ROOT / "tools" / "verify_parallel_system.py"


def _load_module():
    spec = importlib.util.spec_from_file_location("verify_parallel_system", SCRIPT_PATH)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_orchestrator_runs_all_checks_and_returns_zero_when_success(
    tmp_path: Path,
) -> None:
    module = _load_module()
    (tmp_path / "COMPREHENSIVE_SCAN_RESULTS.csv").write_text("ok\n", encoding="utf-8")
    (tmp_path / "COMPREHENSIVE_CONTENT_SCAN.csv").write_text("ok\n", encoding="utf-8")

    calls: list[str] = []

    def fake_runner(name: str, *args, **kwargs) -> int:
        calls.append(name)
        return 0

    exit_code = module.verify_parallel_system(
        root=tmp_path,
        run_check=fake_runner,
    )

    assert exit_code == 0
    assert calls == ["validate_artifacts", "check_docs_artifact_refs"]


def test_orchestrator_returns_non_zero_when_any_check_fails(tmp_path: Path) -> None:
    module = _load_module()
    (tmp_path / "COMPREHENSIVE_SCAN_RESULTS.csv").write_text("ok\n", encoding="utf-8")
    (tmp_path / "COMPREHENSIVE_CONTENT_SCAN.csv").write_text("ok\n", encoding="utf-8")

    def fake_runner(name: str, *args, **kwargs) -> int:
        return 1 if name == "check_docs_artifact_refs" else 0

    exit_code = module.verify_parallel_system(
        root=tmp_path,
        run_check=fake_runner,
    )

    assert exit_code == 1


def test_marketplace_smoke_check_reports_missing_required_inputs(
    tmp_path: Path, capsys
) -> None:
    module = _load_module()

    exit_code = module.run_marketplace_input_smoke_check(tmp_path)

    captured = capsys.readouterr()
    assert exit_code == 1
    assert "COMPREHENSIVE_SCAN_RESULTS.csv" in captured.out
    assert "COMPREHENSIVE_CONTENT_SCAN.csv" in captured.out
