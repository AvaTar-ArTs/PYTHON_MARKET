#!/usr/bin/env python3
from __future__ import annotations

import csv
from datetime import datetime
from html import escape
import os
from pathlib import Path
import subprocess
import zipfile


ROOT = Path(__file__).resolve().parent
MANIFEST_PATH = ROOT / "DOCUMENTATION" / "PRODUCT_RELEASE_MANIFEST.csv"
RELEASE_INDEX_PATH = ROOT / "RELEASES" / "RELEASE_INDEX.html"
CARBON_BATCH = Path("/Users/steven/scripts/carbon-batch-v4.sh")
NOW = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")

INCLUDE_SUFFIXES = {".py", ".md", ".txt", ".csv", ".json", ".toml", ".cfg", ".html"}
EXCLUDE_SUFFIXES = {".html"}  # handled selectively
EXCLUDE_NAMES = {".DS_Store"}
EXCLUDE_DIRS = {"__pycache__", ".git", ".claude", ".history", "node_modules"}


def load_manifest() -> list[dict[str, str]]:
    with MANIFEST_PATH.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def iter_bundle_files(product_dir: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(product_dir.rglob("*")):
        if not path.is_file():
            continue
        if any(part in EXCLUDE_DIRS for part in path.parts):
            continue
        if path.name in EXCLUDE_NAMES:
            continue
        rel = path.relative_to(product_dir).as_posix()
        if path.name.endswith(".md.html"):
            continue
        if path.suffix == ".html" and path.name != "PRODUCT_PAGE.html":
            continue
        if (
            path.suffix
            and path.suffix not in INCLUDE_SUFFIXES
            and path.name != "PRODUCT_PAGE.html"
        ):
            continue
        files.append(path)
    return files


def primary_code_file(product_dir: Path) -> Path | None:
    preferred = product_dir / "src" / "main.py"
    if preferred.exists():
        return preferred
    top_level = sorted([p for p in product_dir.glob("*.py") if p.is_file()])
    if top_level:
        return top_level[0]
    any_py = sorted(product_dir.rglob("*.py"))
    return any_py[0] if any_py else None


def generate_carbon_asset(product_dir: Path, asset_dir: Path) -> tuple[bool, str]:
    code_file = primary_code_file(product_dir)
    if code_file is None:
        return False, "no code file"
    asset_dir.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["CARBON_OUTPUT_DIR"] = str(asset_dir)
    env["CARBON_LIMIT"] = "1"
    env["CARBON_RECURSIVE"] = "0"
    env["CARBON_EXTENSIONS"] = code_file.suffix.lstrip(".")
    env["CARBON_OPTIMIZE_IMAGES"] = "0"
    result = subprocess.run(
        ["bash", str(CARBON_BATCH), str(code_file)],
        cwd=str(ROOT),
        env=env,
        capture_output=True,
        text=True,
    )
    combined = "\n".join(
        part for part in [result.stdout.strip(), result.stderr.strip()] if part
    ).strip()
    image_count = len(
        [
            p
            for p in asset_dir.glob("*")
            if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}
        ]
    )
    if (
        result.returncode == 0
        and image_count > 0
        and "not found" not in combined.lower()
    ):
        note = (
            result.stdout.strip().splitlines()[-1]
            if result.stdout.strip()
            else "rendered"
        )
        return True, note
    if "carbon-now-cli not found" in combined.lower():
        return False, "carbon-now-cli not installed"
    return False, combined[-400:] if combined else "no asset produced"


def create_zip(product_dir: Path, zip_target: Path) -> tuple[int, int]:
    files = iter_bundle_files(product_dir)
    zip_target.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_target, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in files:
            rel = path.relative_to(product_dir)
            zf.write(path, arcname=rel.as_posix())
    return len(files), zip_target.stat().st_size


def make_spec_sheet(
    row: dict[str, str],
    product_dir: Path,
    asset_dir: Path,
    release_dir: Path,
    zip_target: Path,
    file_count: int,
    zip_size: int,
    carbon_ok: bool,
    carbon_note: str,
) -> Path:
    images = sorted(
        [
            p
            for p in asset_dir.glob("*")
            if p.suffix.lower() in {".png", ".webp", ".jpg", ".jpeg"}
        ]
    )
    file_list = "".join(
        f"<li><code>{escape(path.relative_to(product_dir).as_posix())}</code></li>"
        for path in iter_bundle_files(product_dir)
    )
    image_html = (
        "".join(
            f"""
            <figure class="asset-card">
              <img src="../../{escape(img.relative_to(ROOT).as_posix())}" alt="{escape(img.name)}">
              <figcaption>{escape(img.name)}</figcaption>
            </figure>
            """
            for img in images
        )
        if images
        else f'<p class="muted">No Carbon asset generated yet. Status: {escape(carbon_note)}</p>'
    )
    spec_path = release_dir / "SPEC_SHEET.html"
    spec_path.write_text(
        f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(row['title'])} · Release Spec</title>
  <style>
    :root {{
      --bg:#f5efe5; --panel:#fffaf2; --ink:#1d2a2f; --muted:#617172;
      --line:#ddcfb8; --accent:#0a7b75; --accent2:#c97822; --shadow:rgba(69,52,29,0.12);
    }}
    * {{ box-sizing:border-box; }}
    body {{
      margin:0; color:var(--ink);
      font-family:"Palatino Linotype","Book Antiqua","Iowan Old Style",serif;
      background:radial-gradient(circle at top right, rgba(10,123,117,0.12), transparent 28%), linear-gradient(180deg,#fcf7ef 0%,var(--bg) 100%);
    }}
    .shell {{ max-width:1180px; margin:0 auto; padding:24px 18px 64px; }}
    .hero, .panel {{ background:var(--panel); border:1px solid var(--line); border-radius:24px; box-shadow:0 14px 34px var(--shadow); }}
    .hero {{ padding:26px; }}
    .eyebrow {{ margin:0 0 10px; color:var(--accent); font:700 12px/1 ui-monospace,Menlo,monospace; letter-spacing:.12em; text-transform:uppercase; }}
    h1 {{ margin:0; font-size:clamp(2rem,4vw,3.4rem); line-height:1; }}
    .meta {{ margin-top:12px; color:var(--muted); }}
    .grid {{ display:grid; grid-template-columns:1.2fr .8fr; gap:20px; margin-top:20px; }}
    .panel {{ padding:22px; }}
    h2 {{ margin:0 0 14px; font-size:1.4rem; }}
    code {{ padding:.15em .38em; border-radius:6px; background:#efe5d4; font:.92em ui-monospace,Menlo,monospace; }}
    .stats {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(180px,1fr)); gap:12px; margin-top:18px; }}
    .stat {{ padding:14px 16px; border:1px solid var(--line); border-radius:16px; background:rgba(255,255,255,.7); }}
    .stat small {{ display:block; color:var(--muted); text-transform:uppercase; letter-spacing:.08em; margin-bottom:5px; }}
    .asset-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:16px; }}
    .asset-card {{ margin:0; border:1px solid var(--line); border-radius:18px; overflow:hidden; background:rgba(255,255,255,.76); }}
    .asset-card img {{ display:block; width:100%; height:auto; background:#f3eadb; }}
    .asset-card figcaption {{ padding:10px 12px; color:var(--muted); font-size:.92rem; }}
    .muted {{ color:var(--muted); }}
    ul {{ margin:0; padding-left:1.2rem; }}
    a {{ color:var(--accent); text-decoration:none; }}
    @media (max-width:900px) {{ .grid {{ grid-template-columns:1fr; }} }}
  </style>
</head>
<body>
  <div class="shell">
    <section class="hero">
      <p class="eyebrow">{escape(row['family'].replace('_', ' '))}</p>
      <h1>{escape(row['title'])}</h1>
      <p class="meta">
        Product: <code>{escape(row['product'])}</code><br>
        Generated: {escape(NOW)}<br>
        Bundle: <a href="{escape(zip_target.name)}">{escape(zip_target.name)}</a>
      </p>
      <div class="stats">
        <div class="stat"><small>Status</small><strong>{'bundle + assets ready' if carbon_ok else 'bundle ready / asset review needed'}</strong></div>
        <div class="stat"><small>Bundle Files</small><strong>{file_count}</strong></div>
        <div class="stat"><small>Zip Size</small><strong>{zip_size:,} bytes</strong></div>
        <div class="stat"><small>Asset Count</small><strong>{len(images)}</strong></div>
      </div>
    </section>
    <section class="grid">
      <article class="panel">
        <h2>Release Contents</h2>
        <ul>{file_list}</ul>
      </article>
      <article class="panel">
        <h2>Asset Preview</h2>
        <div class="asset-grid">{image_html}</div>
      </article>
    </section>
  </div>
</body>
</html>
""",
        encoding="utf-8",
    )
    return spec_path


def build_release_index(rows: list[dict[str, str]]) -> None:
    cards = []
    for row in rows:
        cards.append(
            f"""
            <a class="card" href="{escape(row['spec_sheet'])}">
              <span class="kicker">{escape(row['family'].replace('_', ' '))}</span>
              <strong>{escape(row['title'])}</strong>
              <span>{escape(row['status'])}</span>
            </a>
            """
        )
    RELEASE_INDEX_PATH.write_text(
        f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Release Index</title>
<style>
:root{{--bg:#f6efe4;--panel:#fffaf3;--ink:#1f2b2f;--line:#ddcfb7;--accent:#0a7b75;--shadow:rgba(69,52,29,.12);}}
body{{margin:0;background:linear-gradient(180deg,#fcf7ef 0%,var(--bg) 100%);color:var(--ink);font-family:"Palatino Linotype","Book Antiqua","Iowan Old Style",serif;}}
.shell{{max-width:1180px;margin:0 auto;padding:26px 18px 64px;}}
.hero,.card{{background:var(--panel);border:1px solid var(--line);box-shadow:0 12px 28px var(--shadow);}}
.hero{{padding:24px;border-radius:24px;}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin-top:20px;}}
.card{{display:flex;flex-direction:column;gap:8px;padding:16px;border-radius:18px;text-decoration:none;color:inherit;}}
.kicker{{color:var(--accent);font:700 12px/1 ui-monospace,Menlo,monospace;letter-spacing:.08em;text-transform:uppercase;}}
</style></head><body><div class="shell"><section class="hero"><p class="kicker">PYTHON MARKETPLACE MASTER</p><h1>Release Index</h1><p>Generated {escape(NOW)} with zip bundles, spec sheets, and Carbon code-card assets.</p></section><section class="grid">{''.join(cards)}</section></div></body></html>""",
        encoding="utf-8",
    )


def main() -> None:
    rows = load_manifest()
    updated_rows: list[dict[str, str]] = []
    for row in rows:
        product_dir = ROOT / row["product"]
        release_dir = ROOT / row["bundle_folder"]
        asset_dir = ROOT / row["asset_folder"]
        zip_target = ROOT / row["bundle_zip_target"]

        carbon_ok, carbon_note = generate_carbon_asset(product_dir, asset_dir)
        file_count, zip_size = create_zip(product_dir, zip_target)
        spec_path = make_spec_sheet(
            row,
            product_dir,
            asset_dir,
            release_dir,
            zip_target,
            file_count,
            zip_size,
            carbon_ok,
            carbon_note,
        )

        row = dict(row)
        row["status"] = (
            "bundle_created_with_assets"
            if carbon_ok
            else "bundle_created_asset_pending"
        )
        row["generated_at"] = NOW
        row["zip_exists"] = "True"
        row["zip_size_bytes"] = str(zip_size)
        row["bundle_file_count"] = str(file_count)
        row["asset_count"] = str(
            len(
                [
                    p
                    for p in asset_dir.glob("*")
                    if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}
                ]
            )
        )
        row["spec_sheet"] = spec_path.relative_to(ROOT).as_posix()
        row["carbon_note"] = carbon_note
        updated_rows.append(row)

    fieldnames = list(updated_rows[0].keys())
    with MANIFEST_PATH.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(updated_rows)

    build_release_index(updated_rows)
    print(f"Built {len(updated_rows)} release bundles")
    print(RELEASE_INDEX_PATH)


if __name__ == "__main__":
    main()
