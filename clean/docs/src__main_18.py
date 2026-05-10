import argparse
import json
import csv
from pathlib import Path


def run(input_path: Path, output_path: Path) -> None:
    output_path.mkdir(parents=True, exist_ok=True)
    text = input_path.read_text()
    issues = []
    if "TODO" in text or "FIXME" in text:
        issues.append("unresolved_todos")
    if "error" not in text.lower():
        issues.append("no_error_handling_mentioned")
    report = {"type": "workflow_lint", "issues": issues}
    (output_path / "report.json").write_text(json.dumps(report, indent=2))
    with (output_path / "report.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["issue"])
        for i in issues:
            w.writerow([i])
    (output_path / "summary.md").write_text(
        f"""# Workflow Lint\n\nIssues: {len(issues)}\n"""
    )


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--output", required=True)
    args = p.parse_args()
    run(Path(args.input), Path(args.output))


if __name__ == "__main__":
    main()
