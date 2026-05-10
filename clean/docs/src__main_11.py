import argparse
import json
import csv
from pathlib import Path
from collections import defaultdict


def run(input_path: Path, output_path: Path) -> None:
    output_path.mkdir(parents=True, exist_ok=True)
    bundles = defaultdict(list)
    for fp in input_path.rglob("*"):
        if fp.is_file():
            bundles[fp.suffix or "no_ext"].append(fp.name)
    report = {"type": "bundle", "bundles": bundles}
    (output_path / "report.json").write_text(json.dumps(report, indent=2))
    with (output_path / "report.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["bundle", "count"])
        for k, v in bundles.items():
            w.writerow([k, len(v)])
    (output_path / "summary.md").write_text(
        f"""# Bundles\n\nBundles: {len(bundles)}\n"""
    )


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--output", required=True)
    args = p.parse_args()
    run(Path(args.input), Path(args.output))


if __name__ == "__main__":
    main()
