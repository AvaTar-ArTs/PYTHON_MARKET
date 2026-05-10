from pathlib import Path


def test_product_has_core_files() -> None:
    root = Path(__file__).resolve().parents[1]
    assert (root / "README.md").exists()
    assert (root / "PRODUCT_PAGE.html").exists()
    assert any(root.rglob("*.py"))
