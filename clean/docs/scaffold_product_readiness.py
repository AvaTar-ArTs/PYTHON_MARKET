#!/usr/bin/env python3
from __future__ import annotations

import ast
import csv
import json
from datetime import datetime
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent
DOCS_DIR = ROOT / "DOCUMENTATION"
MATRIX_CSV = DOCS_DIR / "MISSING_ITEMS_MATRIX.csv"
MANIFEST_CSV = DOCS_DIR / "PRODUCT_RELEASE_MANIFEST.csv"
RELEASES_DIR = ROOT / "RELEASES"
ASSETS_DIR = ROOT / "PRODUCT_ASSETS"
NOW = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
PRODUCT_ROOTS = [
    ROOT / "ORIGINAL_PRODUCTS_v1",
    ROOT / "ORIGINAL_PRODUCTS_v2",
    ROOT / "GAP_PRODUCTS",
    ROOT / "UNIQUE_PRODUCTS",
]
IMPORT_TO_PKG = {
    "openai": "openai",
    "pandas": "pandas",
    "tiktoken": "tiktoken",
    "dotenv": "python-dotenv",
    "yaml": "PyYAML",
    "bs4": "beautifulsoup4",
    "PIL": "Pillow",
}


def stdlib() -> set[str]:
    import sys

    names = getattr(sys, "stdlib_module_names", None)
    if names:
        return set(names)
    return {
        "argparse",
        "ast",
        "collections",
        "csv",
        "datetime",
        "json",
        "os",
        "pathlib",
        "re",
        "sys",
        "typing",
    }


def discover_products() -> list[Path]:
    products: list[Path] = []
    for base in PRODUCT_ROOTS:
        if not base.exists():
            continue
        for path in sorted(base.iterdir()):
            if (
                path.is_dir()
                and not path.name.startswith(".")
                and (path / "README.md").exists()
            ):
                products.append(path)
    return products


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def write_if_missing(path: Path, content: str) -> bool:
    if path.exists():
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return True


def extract_title(product_dir: Path) -> str:
    text = read_text(product_dir / "README.md")
    match = re.search(r"^\s*#\s+(.+?)\s*$", text, flags=re.MULTILINE)
    if match:
        return re.sub(r"`", "", match.group(1)).strip()
    return product_dir.name.replace("_", " ").replace("-", " ").title()


def summary_line(product_dir: Path) -> str:
    text = read_text(product_dir / "README.md")
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or stripped.startswith("```"):
            continue
        return re.sub(r"[*`]", "", stripped)
    return (
        "Focused utility product scaffolded from the PYTHON_MARKETPLACE_MASTER catalog."
    )


def source_files(product_dir: Path) -> list[Path]:
    return sorted(
        [p for p in product_dir.rglob("*.py") if "__pycache__" not in p.parts]
    )


def primary_entrypoint(product_dir: Path) -> str:
    for candidate in [product_dir / "src" / "main.py"]:
        if candidate.exists():
            return "python -m src.main --input ./examples/input --output ./outputs"
    py_files = [p for p in source_files(product_dir) if p.parent == product_dir]
    if py_files:
        return f"python3 {py_files[0].name}"
    all_py = source_files(product_dir)
    if all_py:
        return f"python3 {all_py[0].relative_to(product_dir).as_posix()}"
    return "python3 <entrypoint>.py"


def third_party_requirements(product_dir: Path) -> list[str]:
    found: set[str] = set()
    lib = stdlib()
    for py_path in source_files(product_dir):
        try:
            tree = ast.parse(read_text(py_path))
        except SyntaxError:
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    found.add(alias.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
                found.add(node.module.split(".")[0])
    pkgs = []
    for name in sorted(found):
        if name in lib or name == "__future__":
            continue
        pkgs.append(IMPORT_TO_PKG.get(name, name))
    return sorted(dict.fromkeys(pkgs))


def create_requirements(product_dir: Path) -> bool:
    reqs = third_party_requirements(product_dir)
    if reqs:
        content = "\n".join(reqs) + "\n"
    else:
        content = (
            "# No third-party dependencies detected from a static import scan.\n"
            "# Review this file before release if you add external packages.\n"
        )
    return write_if_missing(product_dir / "requirements.txt", content)


def create_license(product_dir: Path) -> bool:
    content = """All rights reserved.

Copyright (c) 2026 Steven

This product may not be copied, redistributed, sublicensed, or resold without
written permission from the rights holder. Final commercial licensing terms can
be replaced per marketplace bundle or client agreement.
"""
    return write_if_missing(product_dir / "LICENSE.txt", content)


def create_listing(product_dir: Path) -> bool:
    title = extract_title(product_dir)
    summary = summary_line(product_dir)
    content = f"""# {title} Listing Angle

## Core Promise
{summary}

## Best Buyer Fit
- Solo operators or small teams who need a focused utility instead of a large platform
- Marketplace buyers who want a downloadable script with clear inputs and outputs
- Service providers who want a reusable starting point for client work

## Offer Positioning
- Fast to test
- Easy to adapt
- Structured for packaging into Gumroad, Fiverr, Upwork, or direct client bundles

## Recommended Add-Ons
- Setup assistance
- Workflow customization
- Branded reporting or output formatting
"""
    return write_if_missing(product_dir / "LISTING.md", content)


def create_usage(product_dir: Path) -> bool:
    entry = primary_entrypoint(product_dir)
    content = f"""# Usage Guide

## Quick Start
```bash
{entry}
```

## Suggested Workflow
1. Review the included `README.md` for the product scope.
2. Put a small test input inside `examples/input/`.
3. Run the command above and write outputs into `outputs/`.
4. Review the generated artifacts before packaging or client delivery.

## Expected Inputs
- Files or folders relevant to the product use case
- Optional dependency install via `requirements.txt`

## Expected Outputs
- Product-specific reports, transformed files, or structured summaries
- Reviewable artifacts suitable for screenshots, previews, or handoff
"""
    return write_if_missing(product_dir / "USAGE.md", content)


def create_smoke_test(product_dir: Path) -> bool:
    content = """from pathlib import Path


def test_product_has_core_files() -> None:
    root = Path(__file__).resolve().parents[1]
    assert (root / "README.md").exists()
    assert (root / "PRODUCT_PAGE.html").exists()
    assert any(root.rglob("*.py"))
"""
    return write_if_missing(product_dir / "tests" / "test_smoke.py", content)


def create_outputs_placeholder(product_dir: Path) -> bool:
    outputs_dir = product_dir / "outputs"
    if outputs_dir.exists():
        return False
    title = extract_title(product_dir)
    content = f"""# Sample Outputs

This folder is reserved for reviewable sample artifacts for `{title}`.

Recommended additions:
- one realistic output generated from the example input
- one screenshot-ready summary artifact
- one machine-readable export if the product supports CSV or JSON outputs
"""
    write_file(outputs_dir / "README.md", content)
    return True


def create_asset_readme(product_dir: Path) -> bool:
    asset_dir = ASSETS_DIR / product_dir.parent.name / product_dir.name
    content = f"""# Product Asset Placeholder

Product: `{product_dir.relative_to(ROOT).as_posix()}`

Add marketplace-ready visuals here:
- hero screenshot
- feature detail image
- before/after result image
- square thumbnail
"""
    return write_if_missing(asset_dir / "README.md", content)


def create_release_readme(product_dir: Path) -> bool:
    release_dir = RELEASES_DIR / product_dir.parent.name / product_dir.name
    content = f"""# Release Bundle Placeholder

Product: `{product_dir.relative_to(ROOT).as_posix()}`

Suggested bundle contents:
- source files
- `README.md`
- `USAGE.md`
- `LISTING.md`
- `LICENSE.txt`
- `requirements.txt`
- `PRODUCT_PAGE.html`
- `examples/`
- `outputs/` sample artifacts
"""
    return write_if_missing(release_dir / "README.md", content)


def write_file(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def scaffold_gap_and_unique_examples(product_dir: Path) -> None:
    name = product_dir.name
    if name == "csv_safe_merge":
        write_file(
            product_dir / "examples" / "input" / "customers_a.csv",
            "customer_id,name,email\n1,Ana,ana@example.com\n2,Ben,ben@example.com\n",
        )
        write_file(
            product_dir / "examples" / "input" / "customers_b.csv",
            "customer_id,name,email\n2,Ben,ben@example.com\n3,Cam,cam@example.com\n",
        )
        write_file(
            product_dir / "outputs" / "merged_customers.csv",
            "customer_id,name,email\n1,Ana,ana@example.com\n2,Ben,ben@example.com\n3,Cam,cam@example.com\n",
        )
    elif name == "directory_tree_csv":
        write_file(
            product_dir / "examples" / "input" / "site" / "about.txt",
            "About page draft\n",
        )
        write_file(
            product_dir / "examples" / "input" / "site" / "posts" / "launch.md",
            "# Launch\n",
        )
        write_file(
            product_dir / "outputs" / "directory_tree.csv",
            "path,depth,name,is_file,size_bytes\n"
            "/example/site/about.txt,1,about.txt,1,17\n"
            "/example/site/posts,1,posts,0,0\n"
            "/example/site/posts/launch.md,2,launch.md,1,9\n",
        )
    elif name == "llm_prompt_batch":
        write_file(
            product_dir / "examples" / "input" / "prompts.txt",
            "Summarize the value of a CSV merge utility.\nWrite a short product tagline for a prompt batch runner.\n",
        )
        write_file(
            product_dir / "examples" / "input" / "prompts.jsonl",
            '{"prompt":"Summarize the value of a CSV merge utility."}\n'
            '{"prompt":"Write a short product tagline for a prompt batch runner."}\n',
        )
        write_file(
            product_dir / "outputs" / "batch_results.jsonl",
            '{"index":0,"prompt":"Summarize the value of a CSV merge utility.","response":"Merges repeated exports into one clean file."}\n'
            '{"index":1,"prompt":"Write a short product tagline for a prompt batch runner.","response":"Run many prompts without manual repetition."}\n',
        )
    elif name == "csv_schema_diff":
        write_file(
            product_dir / "examples" / "input" / "yesterday.csv",
            "order_id,total,status\n1001,24.50,paid\n1002,31.00,pending\n",
        )
        write_file(
            product_dir / "examples" / "input" / "today.csv",
            "order_id,total,status,currency\n1001,24.50,paid,USD\n1003,15.00,paid,USD\n",
        )
        write_file(
            product_dir / "outputs" / "schema_report.md",
            "# CSV schema diff\n\n- Only in A: —\n- Only in B: ['currency']\n- Common: 3 columns\n",
        )
    elif name == "import_requirements_audit":
        write_file(
            product_dir / "examples" / "input" / "sample_project" / "app.py",
            "import pandas as pd\nfrom dotenv import load_dotenv\nprint('sample')\n",
        )
        write_file(
            product_dir / "examples" / "input" / "sample_project" / "requirements.txt",
            "pandas\n",
        )
        write_file(
            product_dir / "outputs" / "audit_report.txt",
            "requirements.txt: sample_project/requirements.txt (1 packages)\n"
            "Possibly missing from requirements (review manually):\n"
            "  - dotenv (pip name often: python-dotenv)\n",
        )
    elif name == "token_budget_estimator":
        write_file(
            product_dir / "examples" / "input" / "prompts.txt",
            "Summarize this weekly analytics report.\nCreate a client-ready revision summary.\n",
        )
        write_file(
            product_dir / "outputs" / "token_estimate.csv",
            "index,input_tokens,preview\n0,9,Summarize this weekly analytics report.\n1,8,Create a client-ready revision summary.\n",
        )


def ensure_root_support_dirs() -> None:
    write_if_missing(
        RELEASES_DIR / "README.md",
        "# Releases\n\nUse this folder for export-ready per-product bundles and final zip artifacts.\n",
    )
    write_if_missing(
        ASSETS_DIR / "README.md",
        "# Product Assets\n\nUse this folder for screenshots, thumbnails, banners, and other marketplace visuals.\n",
    )


def audit_row(product_dir: Path) -> dict[str, str]:
    tests_exist = (product_dir / "tests" / "test_smoke.py").exists() or (
        product_dir / "tests"
    ).exists()
    examples_exist = (product_dir / "examples").exists()
    outputs_exist = (product_dir / "outputs").exists()
    row = {
        "product": product_dir.relative_to(ROOT).as_posix(),
        "family": product_dir.parent.name,
        "README.md": str((product_dir / "README.md").exists()),
        "LISTING.md": str((product_dir / "LISTING.md").exists()),
        "USAGE.md": str((product_dir / "USAGE.md").exists()),
        "requirements.txt": str((product_dir / "requirements.txt").exists()),
        "LICENSE.txt": str((product_dir / "LICENSE.txt").exists()),
        "PRODUCT_PAGE.html": str((product_dir / "PRODUCT_PAGE.html").exists()),
        "tests": str(tests_exist),
        "examples": str(examples_exist),
        "outputs": str(outputs_exist),
        "asset_folder": str(
            (ASSETS_DIR / product_dir.parent.name / product_dir.name).exists()
        ),
        "release_folder": str(
            (RELEASES_DIR / product_dir.parent.name / product_dir.name).exists()
        ),
    }
    missing = [
        k for k, v in row.items() if k not in {"product", "family"} and v != "True"
    ]
    row["missing_after_scaffold"] = ", ".join(missing) if missing else "-"
    return row


def write_matrix(products: list[Path]) -> None:
    rows = [audit_row(product) for product in products]
    fieldnames = list(rows[0].keys())
    with MATRIX_CSV.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def write_manifest(products: list[Path]) -> None:
    fieldnames = [
        "product",
        "title",
        "family",
        "html_page",
        "bundle_folder",
        "asset_folder",
        "bundle_zip_target",
        "status",
        "generated_at",
    ]
    rows = []
    for product in products:
        rel = product.relative_to(ROOT).as_posix()
        rows.append(
            {
                "product": rel,
                "title": extract_title(product),
                "family": product.parent.name,
                "html_page": (product / "PRODUCT_PAGE.html")
                .relative_to(ROOT)
                .as_posix(),
                "bundle_folder": (RELEASES_DIR / product.parent.name / product.name)
                .relative_to(ROOT)
                .as_posix(),
                "asset_folder": (ASSETS_DIR / product.parent.name / product.name)
                .relative_to(ROOT)
                .as_posix(),
                "bundle_zip_target": f"RELEASES/{product.parent.name}/{product.name}/{product.name}.zip",
                "status": "scaffolded",
                "generated_at": NOW,
            }
        )
    with MANIFEST_CSV.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    ensure_root_support_dirs()
    products = discover_products()
    created = 0
    for product in products:
        created += int(create_license(product))
        created += int(create_requirements(product))
        created += int(create_listing(product))
        created += int(create_usage(product))
        created += int(create_smoke_test(product))
        created += int(create_outputs_placeholder(product))
        created += int(create_asset_readme(product))
        created += int(create_release_readme(product))
        if product.parent.name in {"GAP_PRODUCTS", "UNIQUE_PRODUCTS"}:
            scaffold_gap_and_unique_examples(product)
    write_matrix(products)
    write_manifest(products)
    print(
        json.dumps(
            {
                "products": len(products),
                "created_missing_files": created,
                "matrix": str(MATRIX_CSV),
                "manifest": str(MANIFEST_CSV),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
