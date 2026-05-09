#!/usr/bin/env python3
from __future__ import annotations
import csv
import shutil
from pathlib import Path
from datetime import datetime
from collections import defaultdict

BASE = Path("/Users/steven/PYTHON_MARKETPLACE_EMPIRE_v3")
INVENTORY = Path(
    "/Users/steven/python-marketplace-inventory_v2/YOUR_PYTHON_SCRIPTS.csv"
)
TOP_N = 50

CATEGORY_NAMES = {
    "ai_llm": "01_AI_LLM_TOOLS",
    "automation": "02_AUTOMATION_BOTS",
    "media_processing": "03_MEDIA_PROCESSING",
    "business": "04_BUSINESS_TOOLS",
    "development": "05_WEB_DEVELOPMENT",
    "data_analysis": "06_DATA_ANALYSIS",
    "marketing_seo": "07_MARKETING_SEO",
    "utilities": "08_UTILITIES_SCRIPTS",
}

FALLBACK_CATEGORY = "development"


def category_folder(cat: str) -> str:
    return CATEGORY_NAMES.get(cat, CATEGORY_NAMES.get(FALLBACK_CATEGORY))


def normalize_subcategory(sub: str) -> str:
    return (sub or "misc").strip().lower()


def score_row(row: dict) -> float:
    try:
        conf = float(row.get("confidence_score", 0))
    except Exception:
        conf = 0
    try:
        size = float(row.get("file_size_kb", 0))
    except Exception:
        size = 0
    ready = 30 if row.get("marketplace_ready", "").lower() == "yes" else 0
    size_bonus = min(size / 5.0, 20)
    return conf + ready + size_bonus


def safe_copy(src: Path, dest: Path) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.exists():
        shutil.copy2(src, dest)
        return dest
    stem = dest.stem
    suffix = dest.suffix
    for i in range(1, 1000):
        new = dest.with_name(f"{stem}__dup{i}{suffix}")
        if not new.exists():
            shutil.copy2(src, new)
            return new
    return dest


def write_script_readme(script_path: Path, row: dict, rel_path: str):
    readme = script_path.with_name(f"README_{script_path.stem}.md")
    if readme.exists():
        return
    content = f"""# {script_path.name}

## Summary
{row.get('description','Python script')}

## Category
- Category: {row.get('category','unknown')}
- Subcategory: {row.get('subcategory','unknown')}

## Source
- Original path: `{row.get('full_path','')}`
- Copied to: `{rel_path}`
- Last modified: {row.get('last_modified','unknown')}
- Size: {row.get('file_size_kb','?')} KB

## Usage (Fill In)
```bash
python {script_path.name}
```

## Inputs / Outputs
- Inputs: (describe required inputs or args)
- Outputs: (describe files or stdout)

## Notes
- Add any setup steps or dependencies.
- Add example commands.
"""
    readme.write_text(content)


def main():
    BASE.mkdir(parents=True, exist_ok=True)

    rows = []
    with INVENTORY.open() as f:
        r = csv.DictReader(f)
        for row in r:
            rows.append(row)

    grouped = defaultdict(list)
    for row in rows:
        cat = row.get("category", "development")
        sub = normalize_subcategory(row.get("subcategory", "misc"))
        grouped[(cat, sub)].append(row)

    selected = []
    for (cat, sub), items in grouped.items():
        items.sort(key=score_row, reverse=True)
        selected.extend(items[:TOP_N])

    copy_report = []
    for row in selected:
        src = Path(row["full_path"])
        if not src.exists():
            continue
        cat_folder = category_folder(row.get("category", "development"))
        sub = normalize_subcategory(row.get("subcategory", "misc"))
        dest = BASE / cat_folder / sub / src.name
        copied = safe_copy(src, dest)
        rel = copied.relative_to(BASE)
        write_script_readme(copied, row, str(rel))
        copy_report.append((row, str(rel)))

    docs = BASE / "DOCUMENTATION"
    docs.mkdir(exist_ok=True)
    listings = BASE / "MARKETPLACE_LISTINGS"
    listings.mkdir(exist_ok=True)

    master = docs / "MASTER_INVENTORY.csv"
    fieldnames = list(rows[0].keys()) + ["marketability_score", "included_in_empire"]
    with master.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        selected_paths = set(r["full_path"] for r, _ in copy_report)
        for row in rows:
            row2 = dict(row)
            row2["marketability_score"] = f"{score_row(row):.1f}"
            row2["included_in_empire"] = (
                "yes" if row["full_path"] in selected_paths else "no"
            )
            w.writerow(row2)

    for cat, folder in CATEGORY_NAMES.items():
        cat_dir = BASE / folder
        cat_dir.mkdir(parents=True, exist_ok=True)
        cat_rows = [r for r in rows if r.get("category") == cat]
        selected_cat = [r for r, _ in copy_report if r.get("category") == cat]
        sub_counts = defaultdict(int)
        sub_selected = defaultdict(int)
        for r in cat_rows:
            sub_counts[normalize_subcategory(r.get("subcategory", "misc"))] += 1
        for r in selected_cat:
            sub_selected[normalize_subcategory(r.get("subcategory", "misc"))] += 1

        readme = cat_dir / "README.md"
        with readme.open("w") as f:
            f.write(f"# {folder.replace('_',' ')}\n\n")
            f.write(f"**Total Scripts in Category:** {len(cat_rows):,}\n")
            f.write(f"**Scripts Included:** {len(selected_cat):,}\n\n")
            f.write("## Subcategories\n\n")
            f.write(
                "| Subcategory | Total | Included |\n|-------------|-------|----------|\n"
            )
            for sub, total in sorted(sub_counts.items(), key=lambda x: -x[1]):
                f.write(f"| {sub} | {total:,} | {sub_selected.get(sub,0):,} |\n")
            f.write("\n## How to Use\n\n")
            f.write("1. Browse the subcategory folders\n")
            f.write("2. Review each script and its README_*.md\n")
            f.write("3. Use templates in MARKETPLACE_LISTINGS for selling\n")
            f.write("\n---\n\n")
            f.write(
                f"**Note:** This folder includes the top {TOP_N} scripts per subcategory.\n"
            )

        manifest = cat_dir / "CATEGORY_MANIFEST.md"
        with manifest.open("w") as f:
            f.write(f"# {folder.replace('_',' ')}\n\n")
            f.write("**Description:** Category manifest\n\n")
            f.write(f"**Total Scripts:** {len(cat_rows):,}\n\n")
            f.write("## Subcategories\n\n")
            f.write("| Subcategory | Count |\n|-------------|-------|\n")
            for sub, total in sorted(sub_counts.items(), key=lambda x: -x[1]):
                f.write(f"| {sub} | {total:,} |\n")

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    copy_report_md = docs / "COPY_REPORT.md"
    with copy_report_md.open("w") as f:
        f.write("# Script Copy Report\n\n")
        f.write(f"**Generated:** {now}\n\n")
        f.write(f"- Files Copied: {len(copy_report):,}\n")
        f.write(f"- Max per subcategory: {TOP_N}\n")

    stats = docs / "STATISTICS_REPORT.md"
    with stats.open("w") as f:
        f.write("# Statistics Report\n\n")
        f.write(f"**Generated:** {now}\n\n")
        f.write(f"- Total scripts in inventory: {len(rows):,}\n")
        f.write(f"- Scripts copied into empire: {len(copy_report):,}\n")

    pricing = docs / "PRICING_GUIDE.md"
    with pricing.open("w") as f:
        f.write("# Pricing Guide (Conservative Tiers)\n\n")
        f.write(
            "These tiers are guidelines, not guarantees. Adjust based on scope and support.\n\n"
        )
        f.write(
            "| Type | Gumroad | Fiverr | Upwork (per project) |\n|------|---------|--------|---------------------|\n"
        )
        f.write("| Simple utility | $19-$49 | $50-$150 | $150-$500 |\n")
        f.write("| Automation tool | $49-$149 | $150-$500 | $500-$2,000 |\n")
        f.write("| AI/LLM tool | $99-$299 | $300-$900 | $1,000-$5,000 |\n")
        f.write("| Multi-script bundle | $199-$499 | $500-$1,500 | $2,000-$8,000 |\n")

    selling = docs / "SELLING_STRATEGY.md"
    with selling.open("w") as f:
        f.write("# Selling Strategy (Defensible)\n\n")
        f.write(
            "Focus on outcomes, demos, and clear setup steps. Avoid inflated valuations.\n\n"
        )
        f.write("1. Pick 5-10 scripts with clear business outcomes.\n")
        f.write("2. Add setup + usage notes (README_*.md).\n")
        f.write("3. Provide a short demo or screenshots.\n")
        f.write("4. Start with conservative pricing, iterate on demand.\n")

    upwork = listings / "UPWORK_LISTINGS.md"
    with upwork.open("w") as f:
        f.write("# UPWORK Listings (Service-based)\n\n")
        f.write("Use this template and customize per script category.\n\n")
        f.write("**Title:** Python Automation / AI Tools Development\n\n")
        f.write(
            "**Description:** I deliver production-ready Python tools with setup docs and support.\n\n"
        )
        f.write("**Starting at:** $300-$2,000 per project (scope-based)\n")

    fiverr = listings / "FIVERR_LISTINGS.md"
    with fiverr.open("w") as f:
        f.write("# FIVERR Listings (Gig-based)\n\n")
        f.write("**Gig Title:** I will deliver a Python automation script\n\n")
        f.write("| Package | Price | Delivery |\n|---------|-------|----------|\n")
        f.write(
            "| Basic | $49 | 3 days |\n| Standard | $149 | 5 days |\n| Premium | $399 | 7 days |\n"
        )

    gumroad = listings / "GUMROAD_LISTINGS.md"
    with gumroad.open("w") as f:
        f.write("# GUMROAD Listings (Digital products)\n\n")
        f.write("**Product:** Python Script Bundle\n\n")
        f.write("**Price:** $29-$199 depending on bundle size\n")

    overview = BASE / "EMPIRE_OVERVIEW.md"
    with overview.open("w") as f:
        f.write("# PYTHON MARKETPLACE EMPIRE - OVERVIEW\n\n")
        f.write(f"**Generated:** {now}\n\n")
        f.write(f"- Inventory scripts: {len(rows):,}\n")
        f.write(f"- Copied to empire: {len(copy_report):,}\n\n")
        f.write("This folder is a curated subset for marketplace listings.\n")

    quick = BASE / "QUICK_START.md"
    with quick.open("w") as f:
        f.write("# Quick Start\n\n")
        f.write("1. Pick a category folder.\n")
        f.write("2. Read README_*.md for each script.\n")
        f.write("3. Use listing templates in MARKETPLACE_LISTINGS.\n")

    root_readme = BASE / "README.md"
    with root_readme.open("w") as f:
        f.write("# Python Scripts Marketplace Empire\n\n")
        f.write(f"**Generated:** {now}\n")
        f.write(f"**Scripts Included:** {len(copy_report):,}\n\n")
        f.write(
            "This is a curated, sellable subset of your scripts with per‑script usage notes.\n"
        )


if __name__ == "__main__":
    main()
