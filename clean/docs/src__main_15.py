import argparse
import json
import csv
from pathlib import Path

RISK = ["guarantee", "instant", "profit", "risk-free", "miracle"]


def run(input_path: Path, output_path: Path) -> None:
    output_path.mkdir(parents=True, exist_ok=True)
    text = input_path.read_text().lower()
    hits = [w for w in RISK if w in text]
    score = min(100, len(hits) * 20)
    report = {"type": "risk", "score": score, "hits": hits}
    (output_path / "report.json").write_text(json.dumps(report, indent=2))
    with (output_path / "report.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["hit"])
        for h in hits:
            w.writerow([h])
    (output_path / "summary.md").write_text(f"""# Risk\n\nScore: {score}\n""")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--output", required=True)
    args = p.parse_args()
    run(Path(args.input), Path(args.output))


if __name__ == "__main__":
    main()
