import argparse
import json
import csv
from pathlib import Path


def run(input_path: Path, output_path: Path) -> None:
    output_path.mkdir(parents=True, exist_ok=True)
    text = input_path.read_text()
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    report = {"type": "value_digest", "highlights": lines}
    (output_path / "report.json").write_text(json.dumps(report, indent=2))
    with (output_path / "report.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["highlight"])
        for l in lines:
            w.writerow([l])
    (output_path / "summary.md").write_text(
        f"""# Value Digest\n\nHighlights: {len(lines)}\n"""
    )


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--output", required=True)
    args = p.parse_args()
    run(Path(args.input), Path(args.output))


if __name__ == "__main__":
    main()
