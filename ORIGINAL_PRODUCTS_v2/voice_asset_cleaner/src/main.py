import argparse
import json
import csv
from pathlib import Path


def run(input_path: Path, output_path: Path) -> None:
    output_path.mkdir(parents=True, exist_ok=True)
    audio = [
        fp
        for fp in input_path.rglob("*")
        if fp.suffix.lower() in [".wav", ".mp3", ".m4a"]
    ]
    report = {
        "type": "audio_clean",
        "count": len(audio),
        "files": [a.name for a in audio],
    }
    (output_path / "report.json").write_text(json.dumps(report, indent=2))
    with (output_path / "report.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["file"])
        for a in audio:
            w.writerow([a.name])
    (output_path / "summary.md").write_text(f"""# Audio\n\nFiles: {len(audio)}\n""")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--output", required=True)
    args = p.parse_args()
    run(Path(args.input), Path(args.output))


if __name__ == "__main__":
    main()
