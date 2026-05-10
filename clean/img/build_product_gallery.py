#!/usr/bin/env python3
from __future__ import annotations

import csv
from datetime import datetime
from html import escape
from pathlib import Path
import shutil
import subprocess


ROOT = Path(__file__).resolve().parent
MANIFEST_PATH = ROOT / "DOCUMENTATION" / "PRODUCT_RELEASE_MANIFEST.csv"
ASSET_ROOT = ROOT / "PRODUCT_ASSETS"
THUMB_ROOT = ASSET_ROOT / "_thumbnails"
VARIANT_ROOT = ASSET_ROOT / "_variants"
GALLERY_PATH = ROOT / "PRODUCT_GALLERY.html"
CATALOG_PATH = ROOT / "MASTER_CATALOG.html"
NOW = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
VARIANT_SPECS = {
    "gumroad": 1600,
    "fiverr": 1200,
    "upwork": 900,
}


def load_rows() -> list[dict[str, str]]:
    with MANIFEST_PATH.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def product_slug(row: dict[str, str]) -> str:
    return row["product"].replace("/", "__")


def first_asset(asset_dir: Path) -> Path | None:
    images = sorted(
        [
            path
            for path in asset_dir.iterdir()
            if path.is_file()
            and path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}
        ]
    )
    return images[0] if images else None


def resize_image(source: Path, target: Path, size: int) -> bool:
    target.parent.mkdir(parents=True, exist_ok=True)
    if shutil.which("sips") is None:
        shutil.copy2(source, target)
        return True
    result = subprocess.run(
        ["sips", "-Z", str(size), str(source), "--out", str(target)],
        capture_output=True,
        text=True,
    )
    return result.returncode == 0 and target.exists()


def category_label(name: str) -> str:
    return name.replace("_", " ")


def price_band(row: dict[str, str]) -> tuple[str, str]:
    family = row["family"]
    title = row["title"].lower()
    if family == "GAP_PRODUCTS":
        return "$29-$59", "Fast utility"
    if family == "UNIQUE_PRODUCTS":
        return "$49-$99", "Specialist tool"
    if "workflow" in title or "audit" in title or "risk" in title or "policy" in title:
        return "$79-$149", "Ops-focused starter"
    return "$59-$129", "Productized starter"


def cta_copy(row: dict[str, str]) -> str:
    family = row["family"]
    if family == "GAP_PRODUCTS":
        return "Best for quick Gumroad launches and small-team workflow upgrades."
    if family == "UNIQUE_PRODUCTS":
        return "Best for niche buyers who want a sharper problem-solution match."
    if family == "ORIGINAL_PRODUCTS_v2":
        return "Best as a higher-ticket starter product with service upsells."
    return "Best as a portfolio-backed starter offer with custom implementation."


def marketplace_tags(row: dict[str, str]) -> list[str]:
    family = row["family"]
    if family in {"GAP_PRODUCTS", "UNIQUE_PRODUCTS"}:
        return ["Gumroad", "Fiverr", "Direct"]
    return ["Upwork", "Gumroad", "Custom"]


def build_asset_metadata(row: dict[str, str]) -> dict[str, str] | None:
    asset_dir = ROOT / row["asset_folder"]
    source_asset = first_asset(asset_dir)
    if not source_asset:
        return None

    slug = product_slug(row)
    thumb_path = THUMB_ROOT / f"{slug}{source_asset.suffix.lower()}"
    resize_image(source_asset, thumb_path, 720)

    variant_paths: dict[str, Path] = {}
    for variant_name, size in VARIANT_SPECS.items():
        variant_path = (
            VARIANT_ROOT / variant_name / f"{slug}{source_asset.suffix.lower()}"
        )
        resize_image(source_asset, variant_path, size)
        variant_paths[variant_name] = variant_path

    return {
        "source_asset": source_asset.relative_to(ROOT).as_posix(),
        "thumb_asset": thumb_path.relative_to(ROOT).as_posix(),
        **{
            f"variant_{name}": path.relative_to(ROOT).as_posix()
            for name, path in variant_paths.items()
        },
    }


def build_gallery(rows: list[dict[str, str]]) -> None:
    grouped: dict[str, list[str]] = {}
    rendered_cards = 0

    for row in rows:
        asset_meta = build_asset_metadata(row)
        if not asset_meta:
            continue

        price, price_note = price_band(row)
        tags = "".join(
            f'<span class="market-tag">{escape(tag)}</span>'
            for tag in marketplace_tags(row)
        )
        bundle_link = Path(row["bundle_zip_target"]).as_posix()
        product_page_link = Path(row["html_page"]).as_posix()
        spec_link = Path(row["spec_sheet"]).as_posix()

        card = f"""
        <article class="card">
          <div class="card-media">
            <a href="{escape(spec_link)}">
              <img src="{escape(asset_meta['thumb_asset'])}" alt="{escape(row['title'])} code preview">
            </a>
            <div class="media-overlay">
              <span class="pill">{escape(category_label(row['family']))}</span>
              <span class="pill soft">{escape(row.get('status', 'ready'))}</span>
            </div>
            <div class="price-badge">
              <small>Launch Range</small>
              <strong>{escape(price)}</strong>
              <span>{escape(price_note)}</span>
            </div>
          </div>
          <div class="card-body">
            <p class="kicker">{escape(category_label(row['family']))}</p>
            <h3>{escape(row['title'])}</h3>
            <p class="meta"><code>{escape(row['product'])}</code></p>
            <p class="cta">{escape(cta_copy(row))}</p>
            <div class="stats">
              <span>{escape(row.get('bundle_file_count', '?'))} files</span>
              <span>{escape(row.get('asset_count', '?'))} asset</span>
              <span>{escape(row.get('zip_size_bytes', '?'))} bytes</span>
            </div>
            <div class="market-tags">{tags}</div>
            <div class="actions">
              <a href="{escape(product_page_link)}">Product page</a>
              <a href="{escape(spec_link)}">Spec sheet</a>
              <a href="{escape(bundle_link)}">Download zip</a>
              <a href="{escape(asset_meta['source_asset'])}">Full image</a>
            </div>
            <div class="variant-links">
              <span>Thumbnail variants:</span>
              <a href="{escape(asset_meta['variant_gumroad'])}">Gumroad</a>
              <a href="{escape(asset_meta['variant_fiverr'])}">Fiverr</a>
              <a href="{escape(asset_meta['variant_upwork'])}">Upwork</a>
            </div>
          </div>
        </article>
        """
        grouped.setdefault(row["family"], []).append(card)
        rendered_cards += 1

    sections = []
    for family in sorted(grouped):
        sections.append(
            f"""
            <section class="group">
              <div class="group-head">
                <h2>{escape(category_label(family))}</h2>
                <p>{len(grouped[family])} products</p>
              </div>
              <div class="grid">
                {''.join(grouped[family])}
              </div>
            </section>
            """
        )

    total_thumbs = sum(1 for _ in THUMB_ROOT.glob("*"))
    total_variants = sum(1 for _ in VARIANT_ROOT.rglob("*") if _.is_file())
    GALLERY_PATH.write_text(
        f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Python Marketplace Product Gallery</title>
  <style>
    :root {{
      --paper: #f5efe6;
      --panel: rgba(255, 252, 246, 0.92);
      --ink: #1a2428;
      --muted: #607171;
      --line: rgba(214, 199, 176, 0.9);
      --teal: #0f766e;
      --sand: #bc7a2d;
      --rose: #7c2d12;
      --shadow: rgba(57, 43, 24, 0.14);
      --hero: linear-gradient(135deg, rgba(255,255,255,0.84), rgba(244,233,213,0.96));
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      color: var(--ink);
      font-family: "Palatino Linotype", "Book Antiqua", "Iowan Old Style", serif;
      background:
        radial-gradient(circle at top left, rgba(15,118,110,0.14), transparent 28%),
        radial-gradient(circle at bottom right, rgba(188,122,45,0.16), transparent 30%),
        linear-gradient(180deg, #fbf7ef 0%, var(--paper) 100%);
    }}
    .shell {{
      max-width: 1380px;
      margin: 0 auto;
      padding: 26px 18px 70px;
    }}
    .hero {{
      padding: 28px;
      border-radius: 30px;
      border: 1px solid var(--line);
      background: var(--hero);
      box-shadow: 0 18px 48px var(--shadow);
      position: relative;
      overflow: hidden;
    }}
    .hero::after {{
      content: "";
      position: absolute;
      width: 280px;
      height: 280px;
      right: -80px;
      top: -80px;
      background: radial-gradient(circle, rgba(15,118,110,0.16), transparent 62%);
    }}
    .eyebrow {{
      margin: 0 0 10px;
      color: var(--teal);
      font: 700 12px/1 ui-monospace, Menlo, monospace;
      letter-spacing: .14em;
      text-transform: uppercase;
    }}
    h1 {{
      margin: 0;
      font-size: clamp(2.4rem, 5vw, 4.5rem);
      line-height: .95;
      max-width: 12ch;
    }}
    .lead {{
      max-width: 60ch;
      margin-top: 14px;
      color: var(--muted);
      font-size: 1.08rem;
    }}
    .hero-stats {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
      gap: 12px;
      margin-top: 22px;
    }}
    .hero-stat {{
      padding: 14px 16px;
      border-radius: 18px;
      border: 1px solid var(--line);
      background: rgba(255,255,255,0.7);
    }}
    .hero-stat small {{
      display: block;
      color: var(--muted);
      text-transform: uppercase;
      letter-spacing: .08em;
      margin-bottom: 4px;
    }}
    .group {{
      margin-top: 24px;
      padding: 22px;
      border-radius: 26px;
      border: 1px solid var(--line);
      background: rgba(255,252,246,0.8);
      box-shadow: 0 12px 28px var(--shadow);
    }}
    .group-head {{
      display: flex;
      justify-content: space-between;
      align-items: end;
      gap: 16px;
      margin-bottom: 16px;
    }}
    .group-head h2 {{
      margin: 0;
      font-size: 1.5rem;
    }}
    .group-head p {{
      margin: 0;
      color: var(--muted);
    }}
    .grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
      gap: 18px;
    }}
    .card {{
      display: grid;
      gap: 0;
      overflow: hidden;
      border-radius: 22px;
      border: 1px solid var(--line);
      background: rgba(255,255,255,0.82);
      box-shadow: 0 14px 28px rgba(57,43,24,0.12);
    }}
    .card-media {{
      position: relative;
      background: linear-gradient(180deg, #efe6d6, #f8f2e8);
    }}
    .card-media img {{
      display: block;
      width: 100%;
      height: 290px;
      object-fit: cover;
      object-position: top center;
    }}
    .media-overlay {{
      position: absolute;
      top: 12px;
      left: 12px;
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
    }}
    .pill {{
      display: inline-flex;
      align-items: center;
      padding: .26rem .62rem;
      border-radius: 999px;
      background: rgba(15,118,110,0.92);
      color: #f7fffe;
      font: 700 .72rem/1 ui-monospace, Menlo, monospace;
      letter-spacing: .04em;
      text-transform: uppercase;
    }}
    .pill.soft {{
      background: rgba(255,255,255,0.9);
      color: var(--sand);
    }}
    .price-badge {{
      position: absolute;
      right: 14px;
      bottom: 14px;
      padding: 10px 12px;
      border-radius: 16px;
      background: rgba(28, 37, 42, 0.88);
      color: #fff7ef;
      min-width: 126px;
      box-shadow: 0 10px 20px rgba(0,0,0,0.18);
    }}
    .price-badge small {{
      display: block;
      font-size: 0.68rem;
      letter-spacing: .08em;
      text-transform: uppercase;
      opacity: .78;
      margin-bottom: 4px;
    }}
    .price-badge strong {{
      display: block;
      font-size: 1.08rem;
      line-height: 1;
    }}
    .price-badge span {{
      display: block;
      margin-top: 4px;
      font-size: 0.76rem;
      color: #ecd8bb;
    }}
    .card-body {{
      padding: 18px;
    }}
    .kicker {{
      margin: 0 0 8px;
      color: var(--sand);
      font: 700 12px/1 ui-monospace, Menlo, monospace;
      letter-spacing: .09em;
      text-transform: uppercase;
    }}
    .card-body h3 {{
      margin: 0;
      font-size: 1.35rem;
      line-height: 1.05;
    }}
    .meta {{
      margin: 10px 0 0;
      color: var(--muted);
      overflow-wrap: anywhere;
    }}
    .cta {{
      margin: 12px 0 0;
      color: var(--rose);
      font-size: .98rem;
    }}
    code {{
      padding: .12em .35em;
      border-radius: 6px;
      background: #efe5d4;
      font: .9em ui-monospace, Menlo, monospace;
    }}
    .stats {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      margin-top: 14px;
      color: var(--muted);
      font-size: .92rem;
    }}
    .market-tags {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-top: 12px;
    }}
    .market-tag {{
      display: inline-flex;
      align-items: center;
      padding: .2rem .55rem;
      border-radius: 999px;
      background: rgba(15,118,110,.08);
      color: var(--teal);
      font: 700 .72rem/1 ui-monospace, Menlo, monospace;
      letter-spacing: .03em;
      text-transform: uppercase;
    }}
    .actions, .variant-links {{
      display: flex;
      flex-wrap: wrap;
      gap: 12px;
      margin-top: 16px;
    }}
    .actions a, .variant-links a {{
      color: var(--teal);
      text-decoration: none;
      border-bottom: 1px solid rgba(15,118,110,0.25);
      padding-bottom: 2px;
    }}
    .variant-links {{
      color: var(--muted);
      font-size: .9rem;
    }}
    .actions a:hover, .variant-links a:hover {{
      border-color: var(--teal);
    }}
    @media (max-width: 700px) {{
      .shell {{ padding: 14px 10px 50px; }}
      .hero, .group {{ padding: 18px; border-radius: 20px; }}
      .card-media img {{ height: 240px; }}
      .price-badge {{ right: 10px; bottom: 10px; }}
    }}
  </style>
</head>
<body>
  <div class="shell">
    <section class="hero">
      <p class="eyebrow">PYTHON MARKETPLACE MASTER</p>
      <h1>Product Gallery</h1>
      <p class="lead">
        A public-facing showcase of the packaged Python product catalog, built from real Carbon code renders,
        downloadable zip bundles, marketplace-sized thumbnail variants, and per-product release spec sheets.
      </p>
      <div class="hero-stats">
        <div class="hero-stat"><small>Products</small><strong>{len(rows)}</strong></div>
        <div class="hero-stat"><small>Rendered Cards</small><strong>{rendered_cards}</strong></div>
        <div class="hero-stat"><small>Thumbs</small><strong>{total_thumbs}</strong></div>
        <div class="hero-stat"><small>Marketplace Variants</small><strong>{total_variants}</strong></div>
        <div class="hero-stat"><small>Generated</small><strong>{escape(NOW)}</strong></div>
      </div>
    </section>
    {''.join(sections)}
  </div>
</body>
</html>
""",
        encoding="utf-8",
    )


def build_catalog(rows: list[dict[str, str]]) -> None:
    table_rows = []
    for row in rows:
        asset_meta = build_asset_metadata(row)
        if not asset_meta:
            continue
        price, price_note = price_band(row)
        tags = ", ".join(marketplace_tags(row))
        table_rows.append(
            f"""
            <tr>
              <td>{escape(row['title'])}</td>
              <td>{escape(category_label(row['family']))}</td>
              <td>{escape(price)}</td>
              <td>{escape(price_note)}</td>
              <td>{escape(tags)}</td>
              <td><a href="{escape(row['html_page'])}">Product</a></td>
              <td><a href="{escape(row['spec_sheet'])}">Spec</a></td>
              <td><a href="{escape(row['bundle_zip_target'])}">Zip</a></td>
              <td><a href="{escape(asset_meta['variant_gumroad'])}">Gumroad</a></td>
              <td><a href="{escape(asset_meta['variant_fiverr'])}">Fiverr</a></td>
              <td><a href="{escape(asset_meta['variant_upwork'])}">Upwork</a></td>
            </tr>
            """
        )

    CATALOG_PATH.write_text(
        f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Master Catalog</title>
  <style>
    :root {{
      --bg:#f7f0e5; --panel:#fffaf2; --ink:#1e282c; --muted:#617172; --line:#dacdb9; --teal:#0f766e; --shadow:rgba(57,43,24,.12);
    }}
    body {{
      margin:0; color:var(--ink); background:linear-gradient(180deg,#fcf7ef 0%,var(--bg) 100%);
      font-family:"Palatino Linotype","Book Antiqua","Iowan Old Style",serif;
    }}
    .shell {{ max-width:1400px; margin:0 auto; padding:26px 18px 70px; }}
    .hero, .panel {{ background:var(--panel); border:1px solid var(--line); border-radius:24px; box-shadow:0 14px 34px var(--shadow); }}
    .hero {{ padding:24px; }}
    .eyebrow {{ margin:0 0 10px; color:var(--teal); font:700 12px/1 ui-monospace,Menlo,monospace; letter-spacing:.12em; text-transform:uppercase; }}
    h1 {{ margin:0; font-size:clamp(2.2rem,4vw,3.8rem); line-height:.98; }}
    .lead {{ margin-top:12px; color:var(--muted); max-width:64ch; }}
    .panel {{ margin-top:22px; padding:20px; overflow:auto; }}
    table {{ width:100%; border-collapse:collapse; font-size:.96rem; }}
    th, td {{ padding:12px 10px; border:1px solid var(--line); text-align:left; vertical-align:top; }}
    th {{ background:#f2e8d8; }}
    a {{ color:var(--teal); text-decoration:none; }}
  </style>
</head>
<body>
  <div class="shell">
    <section class="hero">
      <p class="eyebrow">PYTHON MARKETPLACE MASTER</p>
      <h1>Master Catalog</h1>
      <p class="lead">
        Structured release catalog for pricing, channels, download bundles, and marketplace-sized visual variants.
        Generated {escape(NOW)} from the live release manifest.
      </p>
    </section>
    <section class="panel">
      <table>
        <thead>
          <tr>
            <th>Title</th>
            <th>Family</th>
            <th>Price</th>
            <th>Positioning</th>
            <th>Channels</th>
            <th>Product</th>
            <th>Spec</th>
            <th>Zip</th>
            <th>Gumroad Art</th>
            <th>Fiverr Art</th>
            <th>Upwork Art</th>
          </tr>
        </thead>
        <tbody>
          {''.join(table_rows)}
        </tbody>
      </table>
    </section>
  </div>
</body>
</html>
""",
        encoding="utf-8",
    )


def main() -> None:
    rows = load_rows()
    THUMB_ROOT.mkdir(parents=True, exist_ok=True)
    VARIANT_ROOT.mkdir(parents=True, exist_ok=True)
    build_gallery(rows)
    build_catalog(rows)
    print(GALLERY_PATH)
    print(CATALOG_PATH)


if __name__ == "__main__":
    main()
