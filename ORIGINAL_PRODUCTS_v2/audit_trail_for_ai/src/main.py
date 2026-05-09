import argparse
import json
import hashlib
import csv
from pathlib import Path
from datetime import datetime


def file_hash(p: Path) -> str:
    h = hashlib.sha256()
    h.update(p.read_bytes())
    return h.hexdigest()


def run(input_path: Path, output_path: Path) -> None:
    output_path.mkdir(parents=True, exist_ok=True)
    items = []
    for fp in input_path.rglob("*"):
        if fp.is_file():
            items.append(
                {
                    "file": str(fp),
                    "size": fp.stat().st_size,
                    "mtime": datetime.fromtimestamp(fp.stat().st_mtime).isoformat(),
                    "sha256": file_hash(fp),
                }
            )
    report = {"type": "audit_trail", "count": len(items), "items": items}
    (output_path / "report.json").write_text(json.dumps(report, indent=2))
    with (output_path / "report.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["file", "size", "mtime", "sha256"])
        for i in items:
            w.writerow([i["file"], i["size"], i["mtime"], i["sha256"]])
    (output_path / "summary.md").write_text(
        f"""# Audit Trail\n\nFiles: {len(items)}\n"""
    )


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--output", required=True)
    args = p.parse_args()
    run(Path(args.input), Path(args.output))


if __name__ == "__main__":
    main()
