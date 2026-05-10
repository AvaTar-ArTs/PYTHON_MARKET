from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from clean.python_sorter import (
    build_target_path,
    filter_inventory_rows,
    classify_python_file,
    resolve_target_collision,
)


def test_classify_python_file_prefers_audio_keywords():
    category = classify_python_file(
        Path("transcribe_audio.py"),
        "Uses mutagen and mp3 metadata to process audio files.",
    )
    assert category == "audio"


def test_classify_python_file_detects_video_keywords():
    category = classify_python_file(
        Path("clip_editor.py"),
        "Download mp4 assets and process subtitle timing for video clips.",
    )
    assert category == "vids"


def test_classify_python_file_detects_image_keywords():
    category = classify_python_file(
        Path("thumbnail_pipeline.py"),
        "Resize images with PIL and build thumbnail sprites.",
    )
    assert category == "img"


def test_classify_python_file_falls_back_to_docs_for_repo_meta_scripts():
    category = classify_python_file(
        Path("inventory_report.py"),
        "Create csv inventories and markdown reports for the workspace.",
    )
    assert category == "docs"


def test_classify_python_file_falls_back_to_other():
    category = classify_python_file(
        Path("misc_helper.py"),
        "Small generic utility without media-specific behavior.",
    )
    assert category == "other"


def test_build_target_path_places_file_under_clean_category():
    target = build_target_path(
        source=Path("01_AI_LLM_TOOLS/ai_agents/transcribe_audio.py"),
        category="audio",
        clean_root=Path("/tmp/clean"),
    )
    assert target == Path("/tmp/clean/audio/transcribe_audio.py")


def test_resolve_target_collision_uses_parent_hint_for_duplicate_names(tmp_path):
    original = tmp_path / "audio" / "main.py"
    original.parent.mkdir(parents=True)
    original.write_text("first", encoding="utf-8")

    resolved = resolve_target_collision(
        target=original,
        source=Path("some/module/main.py"),
    )

    assert resolved == tmp_path / "audio" / "module__main.py"


def test_filter_inventory_rows_keeps_requested_top_level_dirs():
    rows = [
        {"source_path": "ai-usage-analytics/hook.py", "category": "docs", "target_path": "/tmp/a"},
        {"source_path": "GUMROAD/gumroad_uploader.py", "category": "docs", "target_path": "/tmp/b"},
        {"source_path": "01_AI_LLM_TOOLS/agent.py", "category": "other", "target_path": "/tmp/c"},
    ]

    filtered = filter_inventory_rows(rows, {"ai-usage-analytics", "GUMROAD"})

    assert [row["source_path"] for row in filtered] == [
        "ai-usage-analytics/hook.py",
        "GUMROAD/gumroad_uploader.py",
    ]
