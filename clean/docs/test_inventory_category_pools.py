from __future__ import annotations

import csv
import importlib.util
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "tools" / "inventory_category_pools.py"


def _load():
    spec = importlib.util.spec_from_file_location("inventory_category_pools", SCRIPT)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_run_inventory_one_pool(tmp_path: Path) -> None:
    mod = _load()
    master = tmp_path
    pool = "01_AI_LLM_TOOLS"
    (master / pool / "sub").mkdir(parents=True)
    (master / pool / "sub" / "a.py").write_text("x", encoding="utf-8")
    (master / pool / "README.md").write_text("# hi", encoding="utf-8")
    csv_path = tmp_path / "out.csv"
    md_path = tmp_path / "out.md"
    n, per = mod.run_inventory(
        master,
        [pool],
        csv_path,
        md_path,
        include_root_files=False,
        summary_title="Test summary",
        extra_footer_lines=(),
    )
    assert n == 2
    assert per[pool]["files"] == 2
    assert per[pool]["py"] == 1
    with csv_path.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    rels = {r["rel_path"] for r in rows}
    assert f"{pool}/README.md" in rels
    assert f"{pool}/sub/a.py" in rels
    assert md_path.is_file()
