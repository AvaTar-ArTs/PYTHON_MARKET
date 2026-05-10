import configparser
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
PYTEST_INI = REPO_ROOT / "pytest.ini"


def test_pytest_uses_importlib_mode_for_duplicate_smoke_test_names() -> None:
    parser = configparser.ConfigParser()
    parser.read(PYTEST_INI, encoding="utf-8")

    addopts = parser.get("pytest", "addopts", fallback="")

    assert "--import-mode=importlib" in addopts.split()
