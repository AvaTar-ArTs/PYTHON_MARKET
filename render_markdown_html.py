#!/usr/bin/env python3
from __future__ import annotations

from datetime import datetime
from html import escape
import os
from pathlib import Path
import re

from markdown_it import MarkdownIt


ROOT = Path(__file__).resolve().parent
INDEX_PATH = ROOT / "HTML_EXPORT_INDEX.html"

SKIP_DIR_NAMES = {
    ".git",
    ".claude",
    ".history",
    "__pycache__",
    "node_modules",
    "dist",
}

SKIP_PATH_PARTS = {
    "avatararts_site/dist",
}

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


def should_skip(path: Path) -> bool:
    parts = set(path.parts)
    if parts & SKIP_DIR_NAMES:
        return True
    path_str = path.as_posix()
    return any(skip in path_str for skip in SKIP_PATH_PARTS)


def iter_markdown_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*.md"):
        if should_skip(path):
            continue
        files.append(path)
    return sorted(files)


def extract_title(md_text: str, path: Path) -> str:
    match = re.search(r"^\s*#\s+(.+?)\s*$", md_text, flags=re.MULTILINE)
    if match:
        return match.group(1).strip()
    return path.stem


def rewrite_local_md_links(html_text: str) -> str:
    pattern = re.compile(r'href="([^"]+?\.md)(#[^"]*)?"')

    def repl(match: re.Match[str]) -> str:
        href = match.group(1)
        fragment = match.group(2) or ""
        if re.match(r"^(?:[a-z]+:|/)", href):
            return match.group(0)
        return f'href="{href}.html{fragment}"'

    return pattern.sub(repl, html_text)


def page_template(
    title: str,
    body: str,
    source_label: str,
    source_href: str,
    index_href: str,
    generated_at: str,
) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <style>
    :root {{
      --bg: #f6f1e8;
      --paper: #fffdf8;
      --ink: #1f2933;
      --muted: #5c6773;
      --line: #e6dcc9;
      --accent: #0f766e;
      --accent-soft: #dff5f2;
      --code: #f4efe5;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      color: var(--ink);
      background:
        radial-gradient(circle at top right, #f4e7cf 0, transparent 28%),
        linear-gradient(180deg, #fbf7ef 0%, var(--bg) 100%);
      font-family: "Iowan Old Style", "Palatino Linotype", "Book Antiqua", serif;
      line-height: 1.65;
    }}
    .shell {{
      max-width: 1100px;
      margin: 0 auto;
      padding: 32px 20px 80px;
    }}
    .masthead {{
      margin-bottom: 24px;
      padding: 24px 28px;
      background: rgba(255, 253, 248, 0.88);
      border: 1px solid var(--line);
      border-radius: 20px;
      backdrop-filter: blur(8px);
    }}
    .eyebrow {{
      margin: 0 0 10px;
      color: var(--accent);
      font: 600 12px/1.2 ui-monospace, "SFMono-Regular", Menlo, monospace;
      letter-spacing: 0.08em;
      text-transform: uppercase;
    }}
    h1 {{
      margin: 0;
      font-size: clamp(2rem, 4vw, 3.4rem);
      line-height: 1.05;
    }}
    .meta {{
      margin-top: 14px;
      color: var(--muted);
      font-size: 0.95rem;
    }}
    .meta a {{
      color: var(--accent);
    }}
    article {{
      padding: 32px;
      background: var(--paper);
      border: 1px solid var(--line);
      border-radius: 24px;
      box-shadow: 0 10px 30px rgba(94, 82, 64, 0.08);
      overflow-wrap: anywhere;
    }}
    article > :first-child {{
      margin-top: 0;
    }}
    h1, h2, h3, h4 {{
      line-height: 1.15;
      margin-top: 1.4em;
      margin-bottom: 0.5em;
    }}
    p, li {{
      font-size: 1.02rem;
    }}
    a {{
      color: var(--accent);
      text-decoration: none;
    }}
    a:hover {{
      text-decoration: underline;
    }}
    code {{
      padding: 0.15em 0.4em;
      background: var(--code);
      border-radius: 6px;
      font: 0.92em ui-monospace, "SFMono-Regular", Menlo, monospace;
    }}
    pre {{
      overflow-x: auto;
      padding: 16px 18px;
      background: #1f2933;
      color: #f8fafc;
      border-radius: 14px;
    }}
    pre code {{
      background: transparent;
      padding: 0;
      color: inherit;
    }}
    blockquote {{
      margin: 1.25rem 0;
      padding: 0.75rem 1rem;
      border-left: 4px solid var(--accent);
      background: var(--accent-soft);
      color: #153b39;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 1.25rem 0;
      font-size: 0.97rem;
    }}
    th, td {{
      padding: 10px 12px;
      border: 1px solid var(--line);
      text-align: left;
      vertical-align: top;
    }}
    th {{
      background: #f7f0e2;
    }}
    img {{
      max-width: 100%;
      height: auto;
    }}
    ul, ol {{
      padding-left: 1.4rem;
    }}
    @media (max-width: 700px) {{
      .shell {{
        padding: 16px 12px 56px;
      }}
      .masthead, article {{
        padding: 20px;
        border-radius: 18px;
      }}
    }}
  </style>
</head>
<body>
  <div class="shell">
    <section class="masthead">
      <p class="eyebrow">PYTHON MARKETPLACE MASTER</p>
      <h1>{escape(title)}</h1>
      <div class="meta">
        Source: <a href="{escape(source_href)}">{escape(source_label)}</a><br>
        Generated: {escape(generated_at)}<br>
        <a href="{escape(index_href)}">HTML export index</a>
      </div>
    </section>
    <article>
{body}
    </article>
  </div>
</body>
</html>
"""


def render_file(path: Path, generated_at: str) -> tuple[str, str]:
    md_text = path.read_text(encoding="utf-8", errors="replace")
    title = extract_title(md_text, path)
    body = rewrite_local_md_links(MD.render(md_text))
    rel_source = path.relative_to(ROOT).as_posix()
    out_path = Path(str(path) + ".html")
    source_href = path.name
    index_href = Path(os.path.relpath(INDEX_PATH, out_path.parent)).as_posix()
    html_output = page_template(
        title,
        body,
        rel_source,
        source_href,
        index_href,
        generated_at,
    )
    out_path.write_text(html_output, encoding="utf-8")
    return rel_source, out_path.relative_to(ROOT).as_posix()


def build_index(entries: list[tuple[str, str]], generated_at: str) -> None:
    items = "\n".join(
        f'<li><a href="{escape(html_rel)}">{escape(source_rel)}</a></li>'
        for source_rel, html_rel in entries
    )
    body = f"""
    <h2>Markdown Export</h2>
    <p>Generated {escape(generated_at)} for <strong>{len(entries)}</strong> Markdown files.</p>
    <ul>
      {items}
    </ul>
    """
    INDEX_PATH.write_text(
        page_template(
            "HTML Export Index",
            body,
            "HTML_EXPORT_INDEX.html",
            "HTML_EXPORT_INDEX.html",
            "HTML_EXPORT_INDEX.html",
            generated_at,
        ),
        encoding="utf-8",
    )


def main() -> None:
    generated_at = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
    entries: list[tuple[str, str]] = []
    for md_path in iter_markdown_files():
        entries.append(render_file(md_path, generated_at))
    build_index(entries, generated_at)
    print(f"Generated {len(entries)} HTML pages")
    print(INDEX_PATH)


if __name__ == "__main__":
    main()
