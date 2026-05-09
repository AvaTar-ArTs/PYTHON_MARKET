import argparse
import json
import shutil
import csv
from pathlib import Path


def run(input_path: Path, output_path: Path) -> None:
    output_path.mkdir(parents=True, exist_ok=True)
    brief = output_path / "briefcase"
    brief.mkdir(exist_ok=True)
    files = []
    for fp in input_path.rglob("*"):
        if fp.is_file():
            dest = brief / fp.name
            shutil.copy2(fp, dest)
            files.append(dest.name)
    report = {"type": "briefcase", "count": len(files), "files": files}
    (output_path / "report.json").write_text(json.dumps(report, indent=2))
    with (output_path / "report.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["file"])
        for name in files:
            w.writerow([name])
    (output_path / "summary.md").write_text(
        f"""# Briefcase\n\nFiles copied: {len(files)}\n"""
    )


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--output", required=True)
    args = p.parse_args()
    run(Path(args.input), Path(args.output))


if __name__ == "__main__":
    main()
