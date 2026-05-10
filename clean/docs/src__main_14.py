import argparse
import json
import re
import csv
from pathlib import Path


def run(input_path: Path, output_path: Path) -> None:
    output_path.mkdir(parents=True, exist_ok=True)
    text = input_path.read_text()
    items = re.findall(r"(shall|must)\s+([^\\n\\.]+)", text, flags=re.I)
    checklist = [b.strip() for _, b in items]
    report = {"type": "policy", "checklist": checklist}
    (output_path / "report.json").write_text(json.dumps(report, indent=2))
    with (output_path / "report.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["item"])
        for c in checklist:
            w.writerow([c])
    (output_path / "summary.md").write_text(
        f"""# Checklist\n\nItems: {len(checklist)}\n"""
    )


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--output", required=True)
    args = p.parse_args()
    run(Path(args.input), Path(args.output))


if __name__ == "__main__":
    main()
