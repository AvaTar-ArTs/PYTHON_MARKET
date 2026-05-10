#!/usr/bin/env python3
from __future__ import annotations
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
CONTENT = ROOT / "content"
TEMPLATE = ROOT / "templates" / "base.html"

DIST.mkdir(parents=True, exist_ok=True)


# very small markdown -> html (headings, lists, bold, paragraphs)
def md_to_html(md: str) -> str:
    lines = md.strip().splitlines()
    html = []
    in_list = False
    for line in lines:
        line = line.rstrip()
        if not line:
            if in_list:
                html.append("</ul>")
                in_list = False
            continue
        if line.startswith("# "):
            if in_list:
                html.append("</ul>")
                in_list = False
            html.append(f"<h1>{line[2:].strip()}</h1>")
        elif line.startswith("## "):
            if in_list:
                html.append("</ul>")
                in_list = False
            html.append(f"<h2>{line[3:].strip()}</h2>")
        elif line.startswith("- "):
            if not in_list:
                html.append("<ul>")
                in_list = True
            html.append(f"<li>{line[2:].strip()}</li>")
        else:
            # bold
            line = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", line)
            html.append(f"<p>{line}</p>")
    if in_list:
        html.append("</ul>")
    return "\n".join(html)


base = TEMPLATE.read_text()

# render pages
pages = list((CONTENT / "pages").glob("*.md"))
products = list((CONTENT / "products").glob("*.md"))

# CTA + pricing appended at build time only (does not mutate index.md on disk)
cta = """
## Get Started
- Book a demo
- Download a bundle
- Request a custom build

## Pricing (Guideline)
- Starter tools: $79–$199
- Growth tools: $199–$499
- Pro bundles: $499–$1,499
"""

# checkout placeholders
checkout_html = """
<div class="card">
  <h3>Buy now</h3>
  <p>Choose a checkout option:</p>
  <ul>
    <li><a href="https://gumroad.com/" target="_blank">Gumroad</a></li>
    <li><a href="https://sellfy.com/" target="_blank">Sellfy</a></li>
    <li><a href="https://buy.stripe.com/" target="_blank">Stripe</a></li>
  </ul>
</div>
"""

# build pages
for md_path in pages + products:
    md = md_path.read_text()
    if md_path.name == "index.md":
        md = md + "\n" + cta
    title_match = re.search(r"^#\s+(.+)$", md, re.M)
    title = title_match.group(1) if title_match else "AvatarArts"
    body = md_to_html(md)
    # add checkout on product pages
    if md_path.parent.name == "products":
        body = body + "\n" + checkout_html
    html = base.replace("{{title}}", title).replace("{{content}}", body)
    out = DIST / (md_path.stem + ".html")
    out.write_text(html)

# create a product index page with SEO list
seo_index = ["# Products", "", "## All Products"]
for p in products:
    md = p.read_text()
    title_match = re.search(r"^#\s+(.+)$", md, re.M)
    title = title_match.group(1) if title_match else p.stem
    seo_index.append(f"- {title}")
seo_html = md_to_html("\n".join(seo_index))
seo_page = base.replace("{{title}}", "Products").replace("{{content}}", seo_html)
(DIST / "products.html").write_text(seo_page)

print(DIST)
