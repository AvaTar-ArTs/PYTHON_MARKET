import importlib.util
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
FIXED_TIMESTAMP = "2026-04-26T00:00:00Z"


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_scan_producers_publish_contract_filenames() -> None:
    root_scan = _load_module("root_scan", REPO_ROOT / "comprehensive_scan.py")
    inv_scan = _load_module(
        "inv_scan",
        REPO_ROOT / "python-marketplace-inventory" / "comprehensive_scan.py",
    )
    root_content = _load_module(
        "root_content", REPO_ROOT / "comprehensive_content_scan.py"
    )
    inv_content = _load_module(
        "inv_content",
        REPO_ROOT / "python-marketplace-inventory" / "comprehensive_content_scan.py",
    )

    assert Path(root_scan.OUTPUT_CSV).name == "COMPREHENSIVE_SCAN_RESULTS.csv"
    assert Path(inv_scan.OUTPUT_CSV).name == "COMPREHENSIVE_SCAN_RESULTS.csv"
    assert Path(root_scan.SCAN_SUMMARY).name == "COMPREHENSIVE_SCAN_SUMMARY.md"
    assert Path(inv_scan.SCAN_SUMMARY).name == "COMPREHENSIVE_SCAN_SUMMARY.md"

    assert Path(root_content.CONTENT_CSV).name == "COMPREHENSIVE_CONTENT_SCAN.csv"
    assert Path(inv_content.CONTENT_CSV).name == "COMPREHENSIVE_CONTENT_SCAN.csv"
    assert Path(root_content.DISCOVERED_CONTENT_CSV).name == "DISCOVERED_CONTENT.csv"
    assert Path(inv_content.DISCOVERED_CONTENT_CSV).name == "DISCOVERED_CONTENT.csv"


def test_scan_producers_expose_deterministic_metadata_builder() -> None:
    root_scan = _load_module("root_scan_meta", REPO_ROOT / "comprehensive_scan.py")
    inv_scan = _load_module(
        "inv_scan_meta",
        REPO_ROOT / "python-marketplace-inventory" / "comprehensive_scan.py",
    )
    root_content = _load_module(
        "root_content_meta", REPO_ROOT / "comprehensive_content_scan.py"
    )
    inv_content = _load_module(
        "inv_content_meta",
        REPO_ROOT / "python-marketplace-inventory" / "comprehensive_content_scan.py",
    )

    for module in [root_scan, inv_scan, root_content, inv_content]:
        metadata = module.build_scan_metadata(row_count=7, timestamp=FIXED_TIMESTAMP)
        assert metadata == {"timestamp": FIXED_TIMESTAMP, "row_count": 7}
