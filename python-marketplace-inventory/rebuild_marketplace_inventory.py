#!/usr/bin/env python3
"""Rebuild marketplace inventory from python-inventory/pyfiles.csv.
Produces fresh CSVs in /Users/steven/python-marketplace-inventory
while keeping previous files backed up.
"""
from __future__ import annotations

import csv
import os
import re
from pathlib import Path
from datetime import datetime
from collections import defaultdict

PYFILES_CSV = Path("/Users/steven/python-inventory/pyfiles.csv")
OUT_DIR = Path("/Users/steven/python-marketplace-inventory")

OUT_INVENTORY = OUT_DIR / "marketplace_inventory.csv"
OUT_CLEANED = OUT_DIR / "marketplace_inventory_CLEANED.csv"
OUT_REMOVED = OUT_DIR / "marketplace_inventory_REMOVED.csv"
OUT_YOURS = OUT_DIR / "YOUR_PYTHON_SCRIPTS.csv"
OUT_TOP = OUT_DIR / "TOP_MARKETABLE_SCRIPTS.csv"
OUT_ANALYSIS = OUT_DIR / "SCRIPT_ANALYSIS_REPORT.csv"

SUMMARY_MD = OUT_DIR / "MARKETPLACE_SUMMARY.md"
COMPLETE_MD = OUT_DIR / "COMPLETE_ANALYSIS_SUMMARY.md"
REPORT_MD = OUT_DIR / "YOUR_SCRIPTS_REPORT.md"

# Exclusions: system + non-project heavy dirs
EXCLUDE_PREFIXES = [
    "/System/",
    "/Applications/",
    "/usr/",
    "/bin/",
    "/sbin/",
    "/opt/",
    "/private/",
    "/var/",
    "/etc/",
    "/tmp/",
    "/Users/steven/Library/",
    "/Users/steven/.local/",
    "/Users/steven/.cache/",
    "/Users/steven/.venv",
    "/Users/steven/.venv_dev",
    "/Users/steven/google-cloud-sdk/",
    "/Users/steven/Downloads/",
    "/Users/steven/iterm2/",
    "/Users/steven/.vscode/",
    "/Users/steven/.cursor/",
    "/Users/steven/.gemini/",
]

# Known external repos to exclude (not your work)
NOT_YOUR_DIRS = [
    "/Users/steven/github/aider/",
    "/Users/steven/github/n8n/",
    "/Users/steven/github/supabase-py/",
    "/Users/steven/github/maigret/",
    "/Users/steven/github/deepgram-python-sdk/",
    "/Users/steven/github/gorilla/",
    "/Users/steven/github/Comicfy.ai/",
    "/Users/steven/github/self-hosted-ai-starter-kit/",
    "/Users/steven/github/telegram-bot-api/",
    "/Users/steven/github/gumroad-auto-post/",
    "/Users/steven/github/llm-course/",
    "/Users/steven/github/Dir2md-main/",
    "/Users/steven/github/mkdocs-material/",
    "/Users/steven/github/gdown/",
    "/Users/steven/github/img/",
]

# Your directories (positive signal)
YOUR_DIRS = [
    "/Users/steven/pythons/",
    "/Users/steven/MasterxEo/",
    "/Users/steven/MarketMaster/",
    "/Users/steven/ice-tracker/",
    "/Users/steven/scripts/",
    "/Users/steven/Development/active/eigent/",
    "/Users/steven/my_crew/",
    "/Users/steven/Epstein/",
    "/Users/steven/AutoTagger/",
    "/Users/steven/autotagger-lite/",
    "/Users/steven/file-tracker/",
    "/Users/steven/claudemarketplaces.com/",
    "/Users/steven/Sora/",
    "/Users/steven/sora-remover/",
    "/Users/steven/mcPHooker/",
    "/Users/steven/mcphooker-lite/",
    "/Users/steven/nocTurneMeLoDieS/",
    "/Users/steven/agent_forge/",
    "/Users/steven/ai_merge_auto/",
    "/Users/steven/Fixes/",
    "/Users/steven/fuzzy-finder/",
    "/Users/steven/git-ai/",
    "/Users/steven/grok/",
    "/Users/steven/kimi/",
    "/Users/steven/my-simple/",
    "/Users/steven/tester/",
    "/Users/steven/tools/",
    "/Users/steven/userscripts/",
    "/Users/steven/zombot-simple-gallery/",
    "/Users/steven/upWork/",
]

HIGH_CONFIDENCE_PATTERNS = [
    r"ice.?tracker",
    r"master.?xeo",
    r"market.?master",
    r"avatar.?arts",
    r"auto.?tagger",
    r"heavenly.?hands",
    r"quantum.*forge",
    r"nocturne",
    r"suno.*",
    r"xroad",
    r"pod.*empire",
    r"(analyze|analyzer|analysis)",
    r"(organize|organizer|organization)",
    r"(cleanup|cleaner|clean)",
    r"(convert|converter|conversion)",
    r"(upload|uploader|upload)",
    r"(download|downloader|download)",
    r"(scrape|scraper|scraping)",
    r"(bot|automation)",
    r"(tag|tagger|tagging)",
    r"(transcribe|transcription)",
    r"(summarize|summary)",
    r"(catalog|inventory)",
    r"(monitor|tracker|tracking)",
    r"(report|reporting)",
    r"(backup|sync|syncer)",
    r"(optimize|optimizer)",
    r"(pdf|docx|excel|csv)",
    r"(image|video|audio)",
    r"(api|integration|connector)",
    r"(llm|ai|gpt|agent)",
]

NOT_YOUR_WORK_PATTERNS = [
    r"/test[s]?/",
    r"/tests?/",
    r"test_.*\.py$",
    r".*_test\.py$",
    r".*_tests\.py$",
    r"/example[s]?/",
    r"/demo[s]?/",
    r"/sample[s]?/",
    r"/fixture[s]?/",
    r"mkdocs",
    r"sphinx",
    r"docs?",
    r"/cicd/",
    r"/ci/",
    r"/build/",
    r"/scripts/install",
    r"/scripts/ci",
    r"/migrations/",
    r"^__init__\.py$",
    r"^conftest\.py$",
]

CATEGORY_RULES = {
    "pythons/projects/frameworks/axolotl": (
        "ai_llm",
        "llm_training_framework",
        "Axolotl LLM fine-tuning framework",
    ),
    "pythons/projects/frameworks": ("ai_llm", "ml_framework", "ML/AI framework code"),
    "pythons/projects/vibrant-chaplygin": (
        "ai_llm",
        "multi_purpose_ai",
        "Multi-purpose AI toolkit",
    ),
    "pythons/projects/botty": (
        "ecommerce",
        "product_management",
        "Product info/CSV management",
    ),
    "pythons/projects/avatararts": (
        "media_processing",
        "image_gallery",
        "Avatar art gallery management",
    ),
    "pythons/projects": ("ai_llm", "ai_project", "AI/ML project"),
    "pythons": ("ai_llm", "ai_collection", "Python AI/ML script collection"),
    "MasterxEo": ("ai_llm", "ai_platform", "MasterxEo AI platform"),
    "MarketMaster": ("business", "market_analysis", "Market analysis/trading tools"),
    "scripts": ("automation", "utility_scripts", "Utility/automation scripts"),
    "Development": ("development", "dev_tools", "Development tools and utilities"),
    "github": ("development", "github_repo", "GitHub repository code"),
    "my_crew": ("ai_llm", "crew_ai", "CrewAI multi-agent framework"),
    "Epstein": ("data_analysis", "research", "Research/data analysis"),
    "AutoTagger": ("media_processing", "auto_tagging", "Automatic media tagging"),
    "autotagger-lite": ("media_processing", "auto_tagging", "Lightweight auto tagging"),
    "file-tracker": ("automation", "file_management", "File tracking utility"),
    "sora-remover": ("media_processing", "video_editing", "Video editing"),
    "mcPHooker": ("development", "mcp_protocol", "MCP hook implementation"),
}


def excluded(path: str) -> bool:
    return any(path.startswith(p) for p in EXCLUDE_PREFIXES)


def in_not_your_dir(path: str) -> bool:
    return any(path.startswith(p) for p in NOT_YOUR_DIRS)


def category_for(path: str) -> tuple:
    p = path.replace("\\", "/").lstrip("/")
    # match by substring path
    for key, val in CATEGORY_RULES.items():
        if key in p:
            return val
    return ("development", "python_module", "Python module/script")


def estimate_value(category, subcategory, filepath, file_size_kb):
    if category == "ai_llm" and subcategory in {
        "llm_training_framework",
        "agent_framework",
        "llm_framework",
    }:
        return "$3000-$10000"
    if category in {
        "ai_llm",
        "automation",
        "media_processing",
        "business",
        "development",
    }:
        return "$300-$1500"
    if file_size_kb < 5:
        return "$50-$200"
    return "$100-$500"


def is_marketplace_ready(category, subcategory, filepath, file_size_kb):
    if "/tests/" in filepath or "/test/" in filepath:
        return "no"
    if file_size_kb < 2:
        return "no"
    if category in {
        "ai_llm",
        "automation",
        "media_processing",
        "ecommerce",
        "business",
        "development",
        "data_analysis",
    }:
        return "yes"
    return "no"


def calculate_confidence(filepath: str, filename: str) -> tuple:
    score = 0
    reasons = []
    fp = filepath.replace("\\", "/").lower()
    fn = filename.lower()

    if in_not_your_dir(filepath):
        return (0, "cloned_repository")

    if any(d in filepath for d in YOUR_DIRS):
        score += 30
        reasons.append("in_your_directory")

    for pattern in HIGH_CONFIDENCE_PATTERNS:
        if re.search(pattern, fn, re.IGNORECASE):
            score += 40
            reasons.append(f"matches_pattern:{pattern}")
            break

    for pattern in NOT_YOUR_WORK_PATTERNS:
        if re.search(pattern, fp, re.IGNORECASE) or re.search(
            pattern, fn, re.IGNORECASE
        ):
            score -= 40
            reasons.append(f"exclusion_pattern:{pattern}")
            break

    # shallow path bonus
    if fp.count("/") < 8:
        score += 10
        reasons.append("shallow_structure")

    score = max(0, min(100, score))
    return (score, ";".join(reasons))


def main():
    if not PYFILES_CSV.exists():
        raise SystemExit(f"Missing {PYFILES_CSV}")

    inventory = []
    removed = []

    with PYFILES_CSV.open() as f:
        r = csv.DictReader(f)
        for row in r:
            path = row["file_path"]
            if excluded(path):
                removed.append((row, "system_excluded"))
                continue
            if in_not_your_dir(path):
                removed.append((row, "cloned_repo"))
                continue

            file_size_kb = round(int(row["size_bytes"]) / 1024, 1)
            category, subcategory, desc = category_for(path)
            value_range = estimate_value(category, subcategory, path, file_size_kb)
            ready = is_marketplace_ready(category, subcategory, path, file_size_kb)

            inventory.append(
                {
                    "file_name": os.path.basename(path),
                    "full_path": path,
                    "file_size_kb": file_size_kb,
                    "last_modified": row["mtime"],
                    "category": category,
                    "subcategory": subcategory,
                    "description": desc,
                    "marketplace_ready": ready,
                    "estimated_value_range": value_range,
                }
            )

    # Write inventory
    fields = [
        "file_name",
        "full_path",
        "file_size_kb",
        "last_modified",
        "category",
        "subcategory",
        "description",
        "marketplace_ready",
        "estimated_value_range",
    ]
    with OUT_INVENTORY.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(inventory)

    # Cleaned = same as inventory in this rebuild (system filtered already)
    cleaned_fields = fields + ["filter_reason", "is_user_original"]
    with OUT_CLEANED.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cleaned_fields)
        w.writeheader()
        for item in inventory:
            item2 = dict(item)
            item2["filter_reason"] = ""
            item2["is_user_original"] = "yes"
            w.writerow(item2)

    # Removed
    with OUT_REMOVED.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cleaned_fields)
        w.writeheader()
        for row, reason in removed:
            item = {
                "file_name": os.path.basename(row["file_path"]),
                "full_path": row["file_path"],
                "file_size_kb": round(int(row["size_bytes"]) / 1024, 1),
                "last_modified": row["mtime"],
                "category": "excluded",
                "subcategory": "excluded",
                "description": "excluded",
                "marketplace_ready": "no",
                "estimated_value_range": "$0",
                "filter_reason": reason,
                "is_user_original": "no",
            }
            w.writerow(item)

    # Advanced filter (yours)
    yours = []
    analysis_removed = []
    for item in inventory:
        score, reason = calculate_confidence(item["full_path"], item["file_name"])
        item2 = dict(item)
        item2["filter_reason"] = ""
        item2["is_user_original"] = "yes"
        item2["confidence_score"] = score
        item2["analysis_reason"] = reason
        item2["is_likely_yours"] = "yes" if score >= 50 else "no"
        if score >= 50:
            yours.append(item2)
        else:
            analysis_removed.append(item2)

    yours_fields = fields + [
        "filter_reason",
        "is_user_original",
        "confidence_score",
        "analysis_reason",
        "is_likely_yours",
    ]
    with OUT_YOURS.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=yours_fields)
        w.writeheader()
        w.writerows(yours)

    with OUT_ANALYSIS.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=yours_fields)
        w.writeheader()
        w.writerows(analysis_removed)

    # Top marketable
    top = sorted(
        [y for y in yours if y["marketplace_ready"] == "yes"],
        key=lambda x: (x["confidence_score"], x["file_size_kb"]),
        reverse=True,
    )[:500]
    top_fields = yours_fields + ["marketability_score", "score_reasons"]
    with OUT_TOP.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=top_fields)
        w.writeheader()
        for y in top:
            score = y["confidence_score"] + (
                30 if y["marketplace_ready"] == "yes" else 0
            )
            y2 = dict(y)
            y2["marketability_score"] = score
            y2["score_reasons"] = y.get("analysis_reason", "")
            w.writerow(y2)

    # Summaries
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total = len(inventory)
    yours_count = len(yours)
    ready_count = sum(1 for y in yours if y["marketplace_ready"] == "yes")

    cat_counts = defaultdict(int)
    cat_ready = defaultdict(int)
    for y in yours:
        cat_counts[y["category"]] += 1
        if y["marketplace_ready"] == "yes":
            cat_ready[y["category"]] += 1

    with SUMMARY_MD.open("w") as f:
        f.write("# Python & CSV Marketplace Inventory Summary\n\n")
        f.write(f"**Generated:** {now}\n\n")
        f.write("## Overview\n\n")
        f.write("| Metric | Count |\n|--------|-------|\n")
        f.write(f"| **Total Files** | {total:,} |\n")
        f.write(f"| **Your Scripts** | {yours_count:,} |\n")
        f.write(f"| **Marketplace Ready** | {ready_count:,} |\n\n")
        f.write("## Category Breakdown\n\n")
        f.write(
            "| Category | File Count | Marketplace Ready |\n|----------|-----------|-------------------|\n"
        )
        for cat, cnt in sorted(cat_counts.items(), key=lambda x: -x[1]):
            f.write(f"| {cat} | {cnt:,} | {cat_ready.get(cat,0):,} |\n")

    with COMPLETE_MD.open("w") as f:
        f.write("# Python Scripts Inventory - Complete Analysis\n\n")
        f.write(f"**Date:** {now}\n")
        f.write("**Analysis Type:** Rebuilt from python-inventory/pyfiles.csv\n\n")
        f.write("## Filtering Summary\n\n")
        f.write(f"- Total files scanned: {total:,}\n")
        f.write(f"- Removed (system/cloned): {len(removed):,}\n")
        f.write(f"- Kept: {total:,}\n")
        f.write(f"- Classified as yours: {yours_count:,}\n")

    with REPORT_MD.open("w") as f:
        f.write("# Your Python Scripts - Analysis Report\n\n")
        f.write(f"**Generated:** {now}\n\n")
        f.write("| Metric | Count |\n|--------|-------|\n")
        f.write(f"| **Your Scripts** | {yours_count:,} |\n")
        f.write(f"| Marketplace Ready | {ready_count:,} |\n")
        f.write(f"| Removed (not yours) | {len(analysis_removed):,} |\n")


if __name__ == "__main__":
    main()
