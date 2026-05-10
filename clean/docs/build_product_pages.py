#!/usr/bin/env python3
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from html import escape
from pathlib import Path
import os
import re

from markdown_it import MarkdownIt


ROOT = Path(__file__).resolve().parent
INDEX_PATH = ROOT / "PRODUCT_PAGES_INDEX.html"
PRODUCT_ROOTS = [
    ROOT / "ORIGINAL_PRODUCTS_v1",
    ROOT / "ORIGINAL_PRODUCTS_v2",
    ROOT / "GAP_PRODUCTS",
    ROOT / "UNIQUE_PRODUCTS",
]
DOC_FILES = ["README.md", "LISTING.md", "USAGE.md"]
OUTPUT_FILES = ["summary.md", "report.json", "report.csv"]
MD = (
    MarkdownIt(
        "commonmark",
        {
            "html": True,
            "linkify": True,
            "typographer": True,
        },
    )
    .enable("table")
    .enable("strikethrough")
)


@dataclass
class ProductData:
    title: str
    rel_dir: str
    category: str
    page_path: Path
    source_files: list[Path]
    doc_files: list[Path]
    output_files: list[Path]


def discover_products() -> list[Path]:
    products: list[Path] = []
    for base in PRODUCT_ROOTS:
        if not base.exists():
            continue
        for path in sorted(base.iterdir()):
            if not path.is_dir() or path.name.startswith("."):
                continue
            if (path / "README.md").exists():
                products.append(path)
    return products


def markdown_links_to_html(text: str) -> str:
    pattern = re.compile(r'href="([^"]+?\.md)(#[^"]*)?"')

    def repl(match: re.Match[str]) -> str:
        href = match.group(1)
        fragment = match.group(2) or ""
        if re.match(r"^(?:[a-z]+:|/)", href):
            return match.group(0)
        return f'href="{href}.html{fragment}"'

    return pattern.sub(repl, text)


def render_markdown(path: Path | None) -> str:
    if not path or not path.exists():
        return ""
    text = path.read_text(encoding="utf-8", errors="replace")
    return markdown_links_to_html(MD.render(text))


def strip_markdown(md_text: str) -> str:
    text = re.sub(r"`([^`]+)`", r"\1", md_text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\*([^*]+)\*", r"\1", text)
    text = re.sub(r"#+\s*", "", text)
    return re.sub(r"\s+", " ", text).strip()


def extract_title(product_dir: Path) -> str:
    readme = product_dir / "README.md"
    if readme.exists():
        text = readme.read_text(encoding="utf-8", errors="replace")
        match = re.search(r"^\s*#\s+(.+?)\s*$", text, flags=re.MULTILINE)
        if match:
            return strip_markdown(match.group(1))
    return product_dir.name.replace("_", " ").replace("-", " ").title()


def extract_summary(product_dir: Path) -> str:
    readme = product_dir / "README.md"
    if not readme.exists():
        return "Focused product utility packaged from the PYTHON_MARKETPLACE_MASTER catalog."
    text = readme.read_text(encoding="utf-8", errors="replace")
    for line in text.splitlines():
        candidate = line.strip()
        if not candidate or candidate.startswith("#"):
            continue
        if candidate.startswith("```"):
            continue
        return strip_markdown(candidate)
    return (
        "Focused product utility packaged from the PYTHON_MARKETPLACE_MASTER catalog."
    )


def extract_code_fences(paths: list[Path], limit: int = 4) -> list[tuple[str, str]]:
    blocks: list[tuple[str, str]] = []
    pattern = re.compile(r"```([a-zA-Z0-9_-]*)\n(.*?)```", flags=re.DOTALL)
    for path in paths:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for match in pattern.finditer(text):
            language = (match.group(1) or "text").strip()
            body = match.group(2).strip()
            if body:
                blocks.append((language, body))
            if len(blocks) >= limit:
                return blocks
    return blocks


def find_source_files(product_dir: Path) -> list[Path]:
    src_files = sorted(
        [
            path
            for path in product_dir.rglob("*.py")
            if "__pycache__" not in path.parts and ".history" not in path.parts
        ]
    )
    preferred = [path for path in src_files if path.name == "main.py"]
    if preferred:
        others = [path for path in src_files if path not in preferred]
        return preferred + others
    return src_files


def find_output_files(product_dir: Path) -> list[Path]:
    outputs: list[Path] = []
    for name in OUTPUT_FILES:
        for path in product_dir.rglob(name):
            outputs.append(path)
    return sorted(dict.fromkeys(outputs))


def code_excerpt(path: Path, max_lines: int = 120) -> str:
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    excerpt = "\n".join(lines[:max_lines]).strip()
    if len(lines) > max_lines:
        excerpt += "\n# ... truncated ..."
    return excerpt


def requirements_text(product_dir: Path) -> str:
    req = product_dir / "requirements.txt"
    if req.exists():
        return req.read_text(encoding="utf-8", errors="replace").strip()
    return ""


def signatures(source_files: list[Path], limit: int = 12) -> list[str]:
    found: list[str] = []
    pattern = re.compile(
        r"^\s*(?:def|class)\s+([A-Za-z_][A-Za-z0-9_]*)", flags=re.MULTILINE
    )
    for path in source_files:
        text = path.read_text(encoding="utf-8", errors="replace")
        for match in pattern.finditer(text):
            found.append(match.group(0).strip())
            if len(found) >= limit:
                return found
    return found


def sample_output_html(product_dir: Path, output_files: list[Path]) -> str:
    if not output_files:
        return '<p class="muted">No bundled sample outputs were found for this product.</p>'
    cards = []
    for path in output_files[:3]:
        text = path.read_text(encoding="utf-8", errors="replace").strip()
        preview = "\n".join(text.splitlines()[:40]).strip()
        if len(text.splitlines()) > 40:
            preview += "\n... truncated ..."
        cards.append(
            f"""
            <div class="sample-card">
              <div class="sample-head">
                <span>{escape(path.name)}</span>
                <span class="sample-path">{escape(path.relative_to(product_dir).as_posix())}</span>
              </div>
              <pre><code>{escape(preview)}</code></pre>
            </div>
            """
        )
    return "\n".join(cards)


def example_blocks_html(blocks: list[tuple[str, str]]) -> str:
    if not blocks:
        return '<p class="muted">No explicit example blocks were found in the product docs.</p>'
    rendered = []
    for idx, (language, body) in enumerate(blocks, start=1):
        rendered.append(
            f"""
            <div class="sample-card">
              <div class="sample-head">
                <span>Example {idx}</span>
                <span class="pill">{escape(language)}</span>
              </div>
              <pre><code>{escape(body)}</code></pre>
            </div>
            """
        )
    return "\n".join(rendered)


def file_list_html(paths: list[Path], product_dir: Path) -> str:
    if not paths:
        return '<p class="muted">No files found.</p>'
    items = "\n".join(
        f"<li><code>{escape(path.relative_to(product_dir).as_posix())}</code></li>"
        for path in paths
    )
    return f'<ul class="file-list">{items}</ul>'


def product_page_template(
    product: ProductData,
    summary: str,
    readme_html: str,
    listing_html: str,
    usage_html: str,
    examples_html: str,
    outputs_html: str,
    code_html: str,
    requirements: str,
    signature_list: list[str],
    generated_at: str,
) -> str:
    stats = [
        ("Docs", str(len(product.doc_files))),
        ("Code Files", str(len(product.source_files))),
        ("Sample Outputs", str(len(product.output_files))),
        ("Family", product.category.replace("_", " ")),
    ]
    stat_cards = "\n".join(
        f"""
        <div class="stat-card">
          <span class="stat-label">{escape(label)}</span>
          <strong>{escape(value)}</strong>
        </div>
        """
        for label, value in stats
    )
    signature_html = (
        '<ul class="signature-list">'
        + "".join(f"<li><code>{escape(sig)}</code></li>" for sig in signature_list)
        + "</ul>"
        if signature_list
        else '<p class="muted">No function or class signatures were extracted.</p>'
    )
    requirements_html = (
        f"<pre><code>{escape(requirements)}</code></pre>"
        if requirements
        else '<p class="muted">No requirements.txt found for this product.</p>'
    )
    index_href = Path(os.path.relpath(INDEX_PATH, product.page_path.parent)).as_posix()
    source_href = "README.md"

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(product.title)} · Product Page</title>
  <style>
    :root {{
      --bg: #f4ecdf;
      --panel: rgba(255, 250, 240, 0.92);
      --ink: #1b2a2f;
      --muted: #5b6c6c;
      --line: #dbcdb4;
      --accent: #0a7b75;
      --accent-2: #cc7a00;
      --accent-soft: #e3f3ef;
      --shadow: rgba(71, 57, 35, 0.12);
      --code-bg: #152126;
      --code-ink: #f6f1e8;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      color: var(--ink);
      background:
        radial-gradient(circle at top left, rgba(255, 210, 148, 0.36), transparent 28%),
        radial-gradient(circle at bottom right, rgba(10, 123, 117, 0.18), transparent 30%),
        linear-gradient(180deg, #fbf6ed 0%, var(--bg) 100%);
      font-family: "Palatino Linotype", "Book Antiqua", "Iowan Old Style", serif;
      line-height: 1.6;
    }}
    .shell {{
      max-width: 1220px;
      margin: 0 auto;
      padding: 28px 18px 72px;
    }}
    .hero {{
      position: relative;
      overflow: hidden;
      padding: 28px;
      border: 1px solid var(--line);
      border-radius: 28px;
      background:
        linear-gradient(135deg, rgba(255,255,255,0.82), rgba(248,240,225,0.96)),
        linear-gradient(180deg, rgba(10,123,117,0.10), transparent);
      box-shadow: 0 18px 48px var(--shadow);
    }}
    .hero::after {{
      content: "";
      position: absolute;
      inset: auto -40px -40px auto;
      width: 220px;
      height: 220px;
      background: radial-gradient(circle, rgba(10,123,117,0.16), transparent 64%);
      pointer-events: none;
    }}
    .eyebrow {{
      margin: 0 0 10px;
      color: var(--accent);
      font: 700 12px/1 ui-monospace, "SFMono-Regular", Menlo, monospace;
      letter-spacing: 0.12em;
      text-transform: uppercase;
    }}
    h1 {{
      margin: 0;
      font-size: clamp(2.2rem, 5vw, 4rem);
      line-height: 0.98;
      max-width: 12ch;
    }}
    .summary {{
      max-width: 62ch;
      margin-top: 14px;
      color: var(--muted);
      font-size: 1.08rem;
    }}
    .hero-meta {{
      margin-top: 16px;
      color: var(--muted);
      font-size: 0.95rem;
    }}
    .hero-meta a {{
      color: var(--accent);
    }}
    .stats {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
      gap: 14px;
      margin-top: 24px;
    }}
    .stat-card {{
      padding: 14px 16px;
      border-radius: 18px;
      background: rgba(255, 255, 255, 0.72);
      border: 1px solid rgba(219, 205, 180, 0.9);
    }}
    .stat-label {{
      display: block;
      margin-bottom: 6px;
      color: var(--muted);
      font-size: 0.82rem;
      text-transform: uppercase;
      letter-spacing: 0.08em;
    }}
    .layout {{
      display: grid;
      grid-template-columns: minmax(0, 1.5fr) minmax(320px, 0.9fr);
      gap: 20px;
      margin-top: 20px;
    }}
    .panel {{
      padding: 24px;
      border-radius: 24px;
      background: var(--panel);
      border: 1px solid var(--line);
      box-shadow: 0 12px 28px var(--shadow);
      overflow-wrap: anywhere;
    }}
    .stack {{
      display: grid;
      gap: 20px;
    }}
    h2 {{
      margin: 0 0 14px;
      font-size: 1.5rem;
      line-height: 1.08;
    }}
    h3 {{
      margin-top: 1.2em;
      margin-bottom: 0.45em;
      font-size: 1.08rem;
    }}
    p, li {{
      font-size: 1rem;
    }}
    a {{
      color: var(--accent);
      text-decoration: none;
    }}
    a:hover {{
      text-decoration: underline;
    }}
    code {{
      padding: 0.15em 0.38em;
      border-radius: 6px;
      background: #efe5d4;
      font: 0.92em ui-monospace, "SFMono-Regular", Menlo, monospace;
    }}
    pre {{
      margin: 0;
      overflow-x: auto;
      padding: 16px;
      border-radius: 16px;
      background: var(--code-bg);
      color: var(--code-ink);
      box-shadow: inset 0 0 0 1px rgba(255,255,255,0.06);
    }}
    pre code {{
      padding: 0;
      background: transparent;
      color: inherit;
    }}
    blockquote {{
      margin: 1rem 0;
      padding: 0.8rem 1rem;
      background: var(--accent-soft);
      border-left: 4px solid var(--accent);
      color: #1e4542;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 1rem 0;
    }}
    th, td {{
      padding: 10px 12px;
      border: 1px solid var(--line);
      text-align: left;
      vertical-align: top;
    }}
    th {{
      background: #f3ead9;
    }}
    .sample-card {{
      margin-top: 14px;
      border: 1px solid var(--line);
      border-radius: 18px;
      overflow: hidden;
      background: rgba(255,255,255,0.7);
    }}
    .sample-head {{
      display: flex;
      justify-content: space-between;
      gap: 12px;
      align-items: center;
      padding: 12px 14px;
      background: linear-gradient(90deg, rgba(10,123,117,0.12), rgba(204,122,0,0.08));
      border-bottom: 1px solid var(--line);
      font-size: 0.9rem;
      color: var(--muted);
    }}
    .sample-path {{
      font-family: ui-monospace, "SFMono-Regular", Menlo, monospace;
      font-size: 0.8rem;
    }}
    .pill {{
      display: inline-flex;
      align-items: center;
      padding: 0.22rem 0.58rem;
      border-radius: 999px;
      background: rgba(10,123,117,0.12);
      color: var(--accent);
      font: 700 0.74rem/1 ui-monospace, "SFMono-Regular", Menlo, monospace;
      letter-spacing: 0.03em;
      text-transform: uppercase;
    }}
    .signature-list,
    .file-list {{
      margin: 0;
      padding-left: 1.2rem;
    }}
    .muted {{
      color: var(--muted);
    }}
    .footer-note {{
      margin-top: 18px;
      color: var(--muted);
      font-size: 0.92rem;
    }}
    @media (max-width: 980px) {{
      .layout {{
        grid-template-columns: 1fr;
      }}
    }}
    @media (max-width: 640px) {{
      .shell {{
        padding: 14px 10px 48px;
      }}
      .hero, .panel {{
        padding: 18px;
        border-radius: 20px;
      }}
      .sample-head {{
        flex-direction: column;
        align-items: flex-start;
      }}
    }}
  </style>
</head>
<body>
  <div class="shell">
    <section class="hero">
      <p class="eyebrow">{escape(product.category.replace("_", " "))}</p>
      <h1>{escape(product.title)}</h1>
      <p class="summary">{escape(summary)}</p>
      <div class="hero-meta">
        Folder: <code>{escape(product.rel_dir)}</code><br>
        Generated: {escape(generated_at)}<br>
        <a href="{escape(source_href)}">Open source README</a> ·
        <a href="{escape(index_href)}">Product page index</a>
      </div>
      <div class="stats">
        {stat_cards}
      </div>
    </section>

    <section class="layout">
      <div class="stack">
        <article class="panel">
          <h2>Overview</h2>
          {readme_html or '<p class="muted">README.md not found.</p>'}
        </article>

        <article class="panel">
          <h2>Usage And Examples</h2>
          {usage_html or '<p class="muted">USAGE.md not found.</p>'}
          {examples_html}
        </article>

        <article class="panel">
          <h2>Sample Outputs</h2>
          {outputs_html}
        </article>

        <article class="panel">
          <h2>Code Excerpt</h2>
          {code_html}
        </article>
      </div>

      <div class="stack">
        <aside class="panel">
          <h2>Listing Angle</h2>
          {listing_html or '<p class="muted">LISTING.md not found.</p>'}
        </aside>

        <aside class="panel">
          <h2>Implementation Signals</h2>
          {signature_html}
        </aside>

        <aside class="panel">
          <h2>Dependencies</h2>
          {requirements_html}
        </aside>

        <aside class="panel">
          <h2>Files Included</h2>
          {file_list_html(product.doc_files + product.source_files + product.output_files, ROOT / product.rel_dir)}
        </aside>
      </div>
    </section>

    <p class="footer-note">
      This page is generated from the product's own docs, sample outputs, and source code so the examples stay grounded in the repo rather than generic marketing copy.
    </p>
  </div>
</body>
</html>
"""


def build_page(product_dir: Path, generated_at: str) -> ProductData:
    title = extract_title(product_dir)
    rel_dir = product_dir.relative_to(ROOT).as_posix()
    category = product_dir.parent.name
    page_path = product_dir / "PRODUCT_PAGE.html"
    source_files = find_source_files(product_dir)
    doc_files = [
        product_dir / name for name in DOC_FILES if (product_dir / name).exists()
    ]
    output_files = find_output_files(product_dir)

    product = ProductData(
        title=title,
        rel_dir=rel_dir,
        category=category,
        page_path=page_path,
        source_files=source_files,
        doc_files=doc_files,
        output_files=output_files,
    )

    examples = extract_code_fences(doc_files, limit=5)
    lead_source = source_files[0] if source_files else None
    code_html = (
        f'<div class="sample-card"><div class="sample-head"><span>{escape(lead_source.relative_to(product_dir).as_posix())}</span><span class="pill">python</span></div><pre><code>{escape(code_excerpt(lead_source))}</code></pre></div>'
        if lead_source
        else '<p class="muted">No Python source file found for this product.</p>'
    )

    html = product_page_template(
        product=product,
        summary=extract_summary(product_dir),
        readme_html=render_markdown(product_dir / "README.md"),
        listing_html=render_markdown(product_dir / "LISTING.md"),
        usage_html=render_markdown(product_dir / "USAGE.md"),
        examples_html=example_blocks_html(examples),
        outputs_html=sample_output_html(product_dir, output_files),
        code_html=code_html,
        requirements=requirements_text(product_dir),
        signature_list=signatures(source_files),
        generated_at=generated_at,
    )
    page_path.write_text(html, encoding="utf-8")
    return product


def build_index(products: list[ProductData], generated_at: str) -> None:
    grouped: dict[str, list[ProductData]] = {}
    for product in products:
        grouped.setdefault(product.category, []).append(product)
    sections = []
    for category, items in sorted(grouped.items()):
        cards = []
        for product in sorted(items, key=lambda p: p.title.lower()):
            href = product.page_path.relative_to(ROOT).as_posix()
            cards.append(
                f"""
                <a class="card" href="{escape(href)}">
                  <span class="card-kicker">{escape(category.replace('_', ' '))}</span>
                  <strong>{escape(product.title)}</strong>
                  <span>{escape(product.rel_dir)}</span>
                </a>
                """
            )
        sections.append(
            f"""
            <section class="group">
              <h2>{escape(category.replace('_', ' '))}</h2>
              <div class="grid">
                {''.join(cards)}
              </div>
            </section>
            """
        )
    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Product Pages Index</title>
  <style>
    :root {{
      --bg: #f7efe2;
      --panel: rgba(255, 252, 246, 0.92);
      --ink: #1f2b30;
      --muted: #667271;
      --line: #decfb6;
      --accent: #0d766f;
      --accent-2: #bb6d15;
      --shadow: rgba(64, 49, 27, 0.12);
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: "Palatino Linotype", "Book Antiqua", "Iowan Old Style", serif;
      color: var(--ink);
      background:
        radial-gradient(circle at top right, rgba(13,118,111,0.14), transparent 28%),
        radial-gradient(circle at bottom left, rgba(187,109,21,0.14), transparent 26%),
        linear-gradient(180deg, #fcf7ef 0%, var(--bg) 100%);
    }}
    .shell {{
      max-width: 1180px;
      margin: 0 auto;
      padding: 28px 18px 64px;
    }}
    .hero {{
      padding: 26px;
      border-radius: 28px;
      border: 1px solid var(--line);
      background: var(--panel);
      box-shadow: 0 18px 42px var(--shadow);
    }}
    .eyebrow {{
      margin: 0 0 12px;
      color: var(--accent);
      font: 700 12px/1 ui-monospace, "SFMono-Regular", Menlo, monospace;
      letter-spacing: 0.12em;
      text-transform: uppercase;
    }}
    h1 {{
      margin: 0;
      font-size: clamp(2.1rem, 4vw, 3.6rem);
      line-height: 1;
    }}
    .meta {{
      margin-top: 12px;
      color: var(--muted);
    }}
    .group {{
      margin-top: 24px;
      padding: 22px;
      border-radius: 24px;
      border: 1px solid var(--line);
      background: rgba(255,252,246,0.86);
      box-shadow: 0 10px 26px var(--shadow);
    }}
    h2 {{
      margin: 0 0 16px;
      font-size: 1.45rem;
    }}
    .grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 14px;
    }}
    .card {{
      display: flex;
      flex-direction: column;
      gap: 8px;
      padding: 16px;
      border-radius: 18px;
      border: 1px solid var(--line);
      background: linear-gradient(180deg, rgba(255,255,255,0.88), rgba(246,239,226,0.95));
      text-decoration: none;
      color: inherit;
      transition: transform 140ms ease, box-shadow 140ms ease;
    }}
    .card:hover {{
      transform: translateY(-2px);
      box-shadow: 0 10px 24px rgba(64,49,27,0.12);
    }}
    .card-kicker {{
      color: var(--accent-2);
      font: 700 12px/1 ui-monospace, "SFMono-Regular", Menlo, monospace;
      letter-spacing: 0.08em;
      text-transform: uppercase;
    }}
    .card span {{
      color: var(--muted);
      font-size: 0.94rem;
      overflow-wrap: anywhere;
    }}
  </style>
</head>
<body>
  <div class="shell">
    <section class="hero">
      <p class="eyebrow">PYTHON MARKETPLACE MASTER</p>
      <h1>Product Pages Index</h1>
      <p class="meta">
        Generated {escape(generated_at)} for {len(products)} product folders.<br>
        Each page combines README, usage, listing angle, real sample outputs, and source code excerpts.
      </p>
    </section>
    {''.join(sections)}
  </div>
</body>
</html>
"""
    INDEX_PATH.write_text(html, encoding="utf-8")


def main() -> None:
    generated_at = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
    product_dirs = discover_products()
    products = [build_page(product_dir, generated_at) for product_dir in product_dirs]
    build_index(products, generated_at)
    print(f"Generated {len(products)} product pages")
    print(INDEX_PATH)


if __name__ == "__main__":
    main()
