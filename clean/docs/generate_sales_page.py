#!/usr/bin/env python3
"""
🚀 Auto Sales Page Generator
Analyzes Python/code projects and generates professional Gumroad sales pages automatically.
"""

import ast
import sys
from pathlib import Path
from datetime import datetime


class C:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    RED = "\033[91m"
    CYAN = "\033[96m"


def analyze_python_file(filepath):
    """Analyze a Python file and extract metadata."""
    info = {
        "functions": [],
        "classes": [],
        "imports": set(),
        "docstring": "",
        "lines": 0,
        "complexity": 0,
    }

    try:
        with open(filepath, "r") as f:
            content = f.read()
            info["lines"] = len(content.split("\n"))

        tree = ast.parse(content)

        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                info["functions"].append(node.name)
            elif isinstance(node, ast.ClassDef):
                info["classes"].append(node.name)
            elif isinstance(node, ast.Import):
                for alias in node.names:
                    info["imports"].add(alias.name)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    info["imports"].add(node.module)

        # Extract module docstring
        if (
            tree.body
            and isinstance(tree.body[0], ast.Expr)
            and isinstance(tree.body[0].value, ast.Constant)
        ):
            info["docstring"] = str(tree.body[0].value.value)[:200]

    except Exception:
        pass

    return info


def scan_project(project_dir):
    """Scan entire project directory."""
    project_path = Path(project_dir)
    if not project_path.exists():
        print(f"{C.RED}Error: {project_dir} not found{C.RESET}")
        sys.exit(1)

    results = {
        "name": project_path.name.replace("-", " ").replace("_", " ").title(),
        "files": [],
        "total_lines": 0,
        "total_functions": 0,
        "total_classes": 0,
        "languages": {},
        "top_imports": {},
        "description": "",
    }

    # Scan Python files
    for py_file in project_path.rglob("*.py"):
        if "__pycache__" in str(py_file) or ".venv" in str(py_file):
            continue

        info = analyze_python_file(py_file)
        results["files"].append(
            {
                "name": py_file.name,
                "path": str(py_file.relative_to(project_path)),
                "lines": info["lines"],
                "functions": info["functions"],
                "classes": info["classes"],
                "imports": list(info["imports"]),
                "docstring": info["docstring"],
            }
        )

        results["total_lines"] += info["lines"]
        results["total_functions"] += len(info["functions"])
        results["total_classes"] += len(info["classes"])

        for imp in info["imports"]:
            results["top_imports"][imp] = results["top_imports"].get(imp, 0) + 1

    # Count file types
    for ext in project_path.rglob("*"):
        if ext.is_file():
            suffix = ext.suffix.lower()
            if suffix:
                results["languages"][suffix] = results["languages"].get(suffix, 0) + 1

    # Find README for description
    for readme in ["README.md", "README.txt", "DESCRIPTION.md"]:
        readme_path = project_path / readme
        if readme_path.exists():
            results["description"] = readme_path.read_text()[:500]
            break

    return results


def generate_sales_page(project_data):
    """Generate a professional sales page."""
    name = project_data["name"]
    files = project_data["files"]
    total_lines = project_data["total_lines"]
    total_functions = project_data["total_functions"]
    total_classes = project_data["total_classes"]
    top_imports = sorted(
        project_data["top_imports"].items(), key=lambda x: x[1], reverse=True
    )[:10]
    file_types = project_data["languages"]

    # Determine product type based on imports
    product_type = "Developer Tool"
    if any(
        "flask" in i or "django" in i or "fastapi" in i
        for i in project_data["top_imports"]
    ):
        product_type = "Web Framework Tool"
    elif any(
        "pandas" in i or "numpy" in i or "scipy" in i
        for i in project_data["top_imports"]
    ):
        product_type = "Data Science Tool"
    elif any(
        "openai" in i or "anthropic" in i or "langchain" in i
        for i in project_data["top_imports"]
    ):
        product_type = "AI/ML Tool"
    elif any("requests" in i or "aiohttp" in i for i in project_data["top_imports"]):
        product_type = "API Integration Tool"

    # Generate features from analysis
    features = []
    if total_functions > 0:
        features.append(f"{total_functions} functions across {len(files)} files")
    if total_classes > 0:
        features.append(f"{total_classes} classes for modular design")
    if total_lines > 1000:
        features.append(f"{total_lines:,} lines of production code")
    if len(file_types) > 1:
        features.append(f"Multi-language support ({', '.join(file_types.keys())})")

    # Get top function names
    all_functions = []
    for f in files:
        all_functions.extend(f["functions"])
    top_functions = list(set(all_functions))[:8]

    # Get top classes
    all_classes = []
    for f in files:
        all_classes.extend(f["classes"])
    top_classes = list(set(all_classes))[:5]

    page = f"""# 🚀 {name}

**{product_type} • {len(files)} Files • {total_lines:,} Lines • Production-Ready**

---

## 📦 What You Get

A complete, production-grade {product_type.lower()} built with modern Python best practices. **{total_functions} functions, {total_classes} classes, and {total_lines:,} lines of battle-tested code** ready to integrate into your projects.

No tutorials needed. No configuration hell. Just plug in and go.

---

## 🎯 Who This Is For

- **Developers** who need {product_type.lower()} functionality without building from scratch
- **Teams** looking for production-ready code with proven patterns
- **Startups** that need to ship fast with reliable code
- **Consultants** who need reusable components for client projects

---

## ✨ Key Features

{chr(10).join(f'- ✅ {f}' for f in features)}

### Top Functions
{chr(10).join(f'- `{fn}`' for fn in top_functions)}

### Architecture
{chr(10).join(f'- `{cls}` class' for cls in top_classes)}

### Tech Stack
{chr(10).join(f'- **{lib}** (used {count}x)' for lib, count in top_imports)}

---

## 📁 Project Structure

```
{name.lower().replace(' ', '-')}/
{chr(10).join(f'├── {f["path"]}' for f in files[:15])}
{'└── ...' if len(files) > 15 else ''}
```

**{len(files)} files • {sum(f['lines'] for f in files):,} total lines**

---

## 💰 Pricing

### {name}
**$49-$99** (one-time purchase, lifetime access)

### Includes
- Complete source code ({total_lines:,} lines)
- {total_functions} functions, {total_classes} classes
- Modern Python patterns
- Production-ready code
- Free updates

---

## 🔒 Guarantee

30-day money-back guarantee. If this code doesn't save you development time, get a full refund.

---

**Generated**: {datetime.now().strftime('%Y-%m-%d')}  
**Analyzed**: {len(files)} files, {total_lines:,} lines  
**Type**: {product_type}
"""

    return page


def main():
    if len(sys.argv) < 2:
        print(f"{C.BOLD}🚀 Auto Sales Page Generator{C.RESET}")
        print(
            f"{C.DIM}Usage: python3 generate_sales_page.py <project_directory>{C.RESET}\n"
        )
        print(f"{C.BOLD}Examples:{C.RESET}")
        print("  python3 generate_sales_page.py ~/projects/my-tool")
        print("  python3 generate_sales_page.py ./fabric-prompt-toolkit")
        sys.exit(0)

    project_dir = sys.argv[1]

    print(f"{C.BOLD}{C.CYAN}🔍 Analyzing project...{C.RESET}\n")
    data = scan_project(project_dir)

    print(f"{C.BOLD}Project: {C.GREEN}{data['name']}{C.RESET}")
    print(
        f"{C.DIM}Files: {len(data['files'])} | Lines: {data['total_lines']:,} | Functions: {data['total_functions']} | Classes: {data['total_classes']}{C.RESET}\n"
    )

    print(f"{C.BOLD}{C.CYAN}📝 Generating sales page...{C.RESET}\n")
    page = generate_sales_page(data)

    output_file = Path(project_dir) / "SALES_PAGE_GENERATED.md"
    output_file.write_text(page)

    print(f"{C.GREEN}✅ Sales page generated: {output_file}{C.RESET}")
    print(f"{C.DIM}Review and customize before publishing!{C.RESET}\n")


if __name__ == "__main__":
    main()
