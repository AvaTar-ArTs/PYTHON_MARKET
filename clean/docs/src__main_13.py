import argparse
import json
import re
import csv
from pathlib import Path


def run(input_path: Path, output_path: Path) -> None:
    output_path.mkdir(parents=True, exist_ok=True)
    text = input_path.read_text()
    must = re.findall(r"must\s+([a-z ]{3,30})", text, flags=re.I)
    must_not = re.findall(r"must not\s+([a-z ]{3,30})", text, flags=re.I)
    conflicts = []
    for m in must:
        for n in must_not:
            if m.strip() == n.strip():
                conflicts.append(m.strip())
    report = {"type": "contradiction", "conflicts": list(set(conflicts))}
    (output_path / "report.json").write_text(json.dumps(report, indent=2))
    with (output_path / "report.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["conflict"])
        for c in report["conflicts"]:
            w.writerow([c])
    (output_path / "summary.md").write_text(
        f"""# Contradictions\n\nConflicts: {len(report['conflicts'])}\n"""
    )


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--output", required=True)
    args = p.parse_args()
    run(Path(args.input), Path(args.output))


if __name__ == "__main__":
    main()
