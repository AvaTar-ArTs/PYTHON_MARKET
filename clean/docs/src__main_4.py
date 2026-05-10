    import argparse
    import json
    from pathlib import Path

    def run(input_path: Path, output_path: Path) -> None:
        output_path.mkdir(parents=True, exist_ok=True)
        report = {
            "input": str(input_path),
            "items": [],
            "summary": {
                "count": 0,
            },
        }
        # TODO: implement domain-specific processing
        (output_path / "report.json").write_text(json.dumps(report, indent=2))
        (output_path / "report.csv").write_text("count
0
")
        (output_path / "summary.md").write_text("# Summary

Count: 0
")

    def main() -> None:
        parser = argparse.ArgumentParser()
        parser.add_argument("--input", required=True)
        parser.add_argument("--output", required=True)
        args = parser.parse_args()
        run(Path(args.input), Path(args.output))

    if __name__ == "__main__":
        main()
