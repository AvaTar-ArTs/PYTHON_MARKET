from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from clean.python_workflow import (
    build_duplicate_groups,
    build_toc_summary,
    enrich_python_file,
    normalize_source_path,
)


def test_build_toc_summary_counts_categories_and_top_dirs():
    rows = [
        {"source_path": "01_AI_LLM_TOOLS/ai_agents/a.py", "category": "audio"},
        {"source_path": "01_AI_LLM_TOOLS/ai_agents/b.py", "category": "audio"},
        {"source_path": "03_MEDIA_PROCESSING/img/c.py", "category": "img"},
    ]

    summary = build_toc_summary(rows)

    assert summary["total_files"] == 3
    assert summary["category_counts"]["audio"] == 2
    assert summary["category_counts"]["img"] == 1
    assert summary["top_level_counts"]["01_AI_LLM_TOOLS"] == 2


def test_enrich_python_file_extracts_hashes_and_code_features(tmp_path):
    script = tmp_path / "demo.py"
    script.write_text(
        "import os\n"
        "from pathlib import Path\n\n"
        "class Thing:\n"
        "    pass\n\n"
        "def hello():\n"
        "    return Path('x')\n",
        encoding="utf-8",
    )

    row = enrich_python_file(script, Path("demo.py"), "docs")

    assert row["category"] == "docs"
    assert row["size_bytes"] == str(script.stat().st_size)
    assert len(row["md5"]) == 32
    assert len(row["sha256"]) == 64
    assert row["import_count"] == "2"
    assert row["function_count"] == "1"
    assert row["class_count"] == "1"


def test_build_duplicate_groups_finds_exact_hash_duplicates():
    rows = [
        {"source_path": "a.py", "md5": "same", "sha256": "x"},
        {"source_path": "b.py", "md5": "same", "sha256": "x"},
        {"source_path": "c.py", "md5": "diff", "sha256": "y"},
    ]

    groups = build_duplicate_groups(rows)

    assert len(groups) == 1
    assert groups[0]["md5"] == "same"
    assert groups[0]["count"] == 2


def test_normalize_source_path_keeps_directory(tmp_path):
    directory = tmp_path / "folder"
    directory.mkdir()

    normalized = normalize_source_path(directory)

    assert normalized == directory


def test_normalize_source_path_uses_parent_for_file(tmp_path):
    file_path = tmp_path / "folder" / "example.py"
    file_path.parent.mkdir()
    file_path.write_text("print('x')", encoding="utf-8")

    normalized = normalize_source_path(file_path)

    assert normalized == file_path.parent
