import argparse
import json
import csv
from pathlib import Path


def score(line: str) -> int:
    s = 0
    if "high" in line:
        s += 3
    if "medium" in line:
        s += 2
    if "low" in line:
        s += 1
    return s


def run(input_path: Path, output_path: Path) -> None:
    output_path.mkdir(parents=True, exist_ok=True)
    lines = [l.strip() for l in input_path.read_text().splitlines() if l.strip()]
    items = [{"item": l, "score": score(l)} for l in lines]
    items.sort(key=lambda x: x["score"], reverse=True)
    report = {"type": "schedule", "items": items}
    (output_path / "report.json").write_text(json.dumps(report, indent=2))
    with (output_path / "report.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["item", "score"])
        for i in items:
            w.writerow([i["item"], i["score"]])
    (output_path / "summary.md").write_text(f"""# Schedule\n\nItems: {len(items)}\n""")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--output", required=True)
    args = p.parse_args()
    run(Path(args.input), Path(args.output))


if __name__ == "__main__":
    main()
