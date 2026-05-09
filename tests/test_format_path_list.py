from __future__ import annotations

import importlib.util
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "tools" / "format_path_list.py"


def _load():
    spec = importlib.util.spec_from_file_location("format_path_list", SCRIPT)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_parse_json_array_string() -> None:
    mod = _load()
    raw = '["/a/x/01/foo.py", "/a/x/01/bar.py"]'
    assert mod.parse_input_lines(raw) == ["/a/x/01/foo.py", "/a/x/01/bar.py"]


def test_to_relative_strips_root() -> None:
    mod = _load()
    root = Path("/tmp/fmt_path_root")
    paths = [str(root / "d" / "f.py")]
    assert mod.to_relative(paths, root) == ["d/f.py"]


def test_format_grouped_counts() -> None:
    mod = _load()
    text = mod.format_grouped(["a/x.py", "a/y.py", "b/z.py"], max_names=10)
    assert "a/" in text
    assert "(2 files)" in text
    assert "b/" in text
    assert "(1 files)" in text


def test_format_json_includes_root_key_once() -> None:
    mod = _load()
    root = Path("/tmp/r")
    out = mod.format_json(root, ["d/f.py"])
    data = json.loads(out)
    assert data["root"] == str(root.resolve())
    assert data["paths"] == ["d/f.py"]
