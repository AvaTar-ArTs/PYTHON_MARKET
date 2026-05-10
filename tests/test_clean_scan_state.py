from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from clean.scan_state import category_paths


def test_category_paths_are_anchored_to_clean_directory():
    paths = category_paths("img", state_filename="image_data.txt", output_prefix="image_data")

    assert paths["state_file"].name == "image_data.txt"
    assert paths["state_file"].parent.name == "clean"
    assert paths["script_dir"].name == "clean"


def test_category_paths_build_timestamped_csv_in_clean_directory():
    paths = category_paths("audio", state_filename="audio.txt", output_prefix="audio")

    assert paths["csv_dir"].name == "clean"
    assert paths["output_prefix"] == "audio"
