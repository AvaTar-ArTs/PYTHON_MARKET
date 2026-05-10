from __future__ import annotations

from pathlib import Path


def category_paths(category: str, *, state_filename: str, output_prefix: str) -> dict[str, Path | str]:
    script_dir = Path(__file__).resolve().parent
    return {
        "category": category,
        "script_dir": script_dir,
        "state_file": script_dir / state_filename,
        "csv_dir": script_dir,
        "output_prefix": output_prefix,
    }
