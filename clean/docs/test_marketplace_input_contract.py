import importlib.util
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]

TARGETS = [
    "run_all_marketplaces.py",
    "create_comprehensive_package.py",
    "AUTOMATED_LISTING_UPLOADER.py",
    "codester_uploader.py",
    "fiverr_uploader.py",
    "gumroad_uploader.py",
    "upwork_uploader.py",
]

REQUIRED_TIER1_ARTIFACTS = [
    "COMPREHENSIVE_SCAN_RESULTS.csv",
    "COMPREHENSIVE_CONTENT_SCAN.csv",
]


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_marketplace_consumers_resolve_tier1_artifacts_via_marketplace_root(
    tmp_path: Path,
) -> None:
    for artifact in REQUIRED_TIER1_ARTIFACTS:
        (tmp_path / artifact).write_text("header\n", encoding="utf-8")

    for script_name in TARGETS:
        module = _load_module(f"contract_{script_name}", REPO_ROOT / script_name)
        resolved = module.resolve_tier1_inputs(tmp_path)
        assert set(resolved.keys()) == set(REQUIRED_TIER1_ARTIFACTS)
        assert all(path.parent == tmp_path for path in resolved.values())


def test_marketplace_consumers_fail_fast_with_actionable_missing_tier1_error(
    tmp_path: Path,
) -> None:
    for script_name in TARGETS:
        module = _load_module(f"missing_{script_name}", REPO_ROOT / script_name)
        try:
            module.resolve_tier1_inputs(tmp_path)
            assert False, f"{script_name} should fail when tier1 artifacts are missing"
        except FileNotFoundError as exc:
            message = str(exc)
            assert "MARKETPLACE_ROOT" in message
            assert "COMPREHENSIVE_SCAN_RESULTS.csv" in message
            assert "COMPREHENSIVE_CONTENT_SCAN.csv" in message
