#!/usr/bin/env python3
"""
Extract TOP marketable Python scripts for Upwork/Freelance platforms.
Focus on standalone, valuable scripts that can be sold immediately.
"""

import csv
from collections import defaultdict

INPUT_CSV = "/Users/steven/python-marketplace-inventory/YOUR_PYTHON_SCRIPTS.csv"
OUTPUT_CSV = "/Users/steven/python-marketplace-inventory/TOP_MARKETABLE_SCRIPTS.csv"

# Keywords that indicate high market value
HIGH_VALUE_KEYWORDS = [
    "automation",
    "bot",
    "scraper",
    "crawler",
    "transcrib",
    "speech",
    "voice",
    "audio",
    "analyzer",
    "analytics",
    "dashboard",
    "tracking",
    "generator",
    "creator",
    "builder",
    "integration",
    "connector",
    "sync",
    "api",
    "pipeline",
    "workflow",
    "orchestrat",
    "manager",
    "system",
    "platform",
    "engine",
    "framework",
    "service",
    "server",
    "web",
    "website",
    "site",
    "gallery",
    "portfolio",
    "image",
    "photo",
    "video",
    "music",
    "social",
    "instagram",
    "youtube",
    "tiktok",
    "twitter",
    "seo",
    "marketing",
    "content",
    "crm",
    "lead",
    "sales",
    "revenue",
    "ai",
    "llm",
    "gpt",
    "chat",
    "agent",
    "machine learning",
    "deep learning",
    "neural",
    "ecommerce",
    "shop",
    "store",
    "product",
    "database",
    "storage",
    "cloud",
    "upload",
    "download",
    "convert",
    "transform",
    "optimize",
    "enhance",
    "improve",
]


def extract_top_scripts():
    """Extract top marketable scripts."""

    print("🎯 Extracting top marketable scripts...")

    all_scripts = []

    with open(INPUT_CSV, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            all_scripts.append(row)

    print(f"   Total scripts to analyze: {len(all_scripts):,}")

    # Score each script for marketability
    scored_scripts = []

    for script in all_scripts:
        score = 0
        reasons = []

        filename = script["file_name"].lower()
        description = script.get("description", "").lower()
        category = script.get("category", "").lower()
        marketplace_ready = script.get("marketplace_ready", "").lower()
        file_size = float(script.get("file_size_kb", 0))
        confidence = int(script.get("confidence_score", 0))

        # Marketplace ready bonus
        if marketplace_ready == "yes":
            score += 30
            reasons.append("marketplace_ready")

        # File size indicates substance
        if file_size > 10:  # More than 10KB
            score += 20
            reasons.append("substantial_file")
        elif file_size > 5:
            score += 10

        # High confidence it's user's work
        if confidence >= 70:
            score += 20

        # Category value
        if category in ["ai_llm", "automation", "business"]:
            score += 15
            reasons.append("high_value_category")
        elif category in ["media_processing", "data_analysis"]:
            score += 10

        # Keyword matching
        matched_keywords = []
        for keyword in HIGH_VALUE_KEYWORDS:
            if keyword in filename or keyword in description:
                score += 5
                matched_keywords.append(keyword)

        if matched_keywords:
            reasons.append(f'keywords:{",".join(matched_keywords[:5])}')

        # Estimated value
        est_value = script.get("estimated_value_range", "$0-$0")

        scored_scripts.append(
            {
                **script,
                "marketability_score": score,
                "score_reasons": ";".join(reasons),
            }
        )

    # Sort by marketability score
    scored_scripts.sort(key=lambda x: x["marketability_score"], reverse=True)

    # Take top 500
    top_scripts = scored_scripts[:500]

    print("\n✅ Top 500 scripts extracted")
    print(
        f"   Score range: {top_scripts[-1]['marketability_score']} - {top_scripts[0]['marketability_score']}"
    )

    # Write to CSV
    fieldnames = list(top_scripts[0].keys())

    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(top_scripts)

    # Generate summary
    generate_summary(top_scripts)

    return top_scripts


def generate_summary(top_scripts):
    """Generate summary of top scripts."""

    # Category breakdown
    categories = defaultdict(int)
    for script in top_scripts:
        categories[script.get("category", "unknown")] += 1

    # Directory breakdown
    directories = defaultdict(int)
    for script in top_scripts:
        path = script["full_path"]
        parts = path.replace("/Users/steven/", "").split("/")
        if len(parts) > 1:
            directories[parts[0]] += 1

    # Marketplace ready
    marketplace_ready = sum(
        1 for s in top_scripts if s.get("marketplace_ready", "").lower() == "yes"
    )

    # Average score
    avg_score = sum(s["marketability_score"] for s in top_scripts) / len(top_scripts)

    # Print summary
    print("\n" + "=" * 60)
    print("🏆 TOP 500 MARKETABLE SCRIPTS SUMMARY")
    print("=" * 60)

    print("\n📊 Marketability Metrics:")
    print(f"   Average Score: {avg_score:.1f}/100")
    print(
        f"   Marketplace Ready: {marketplace_ready} ({marketplace_ready/len(top_scripts)*100:.1f}%)"
    )

    print("\n📂 Category Breakdown:")
    for cat, count in sorted(categories.items(), key=lambda x: x[1], reverse=True)[:10]:
        print(f"   {cat:30s} {count} scripts")

    print("\n📁 Top Source Directories:")
    for dir_name, count in sorted(
        directories.items(), key=lambda x: x[1], reverse=True
    )[:10]:
        print(f"   {dir_name:30s} {count} scripts")

    print("\n💰 Estimated Value Ranges:")
    value_ranges = defaultdict(int)
    for script in top_scripts:
        value = script.get("estimated_value_range", "Unknown")
        value_ranges[value] += 1

    for value, count in sorted(value_ranges.items(), key=lambda x: x[1], reverse=True)[
        :10
    ]:
        print(f"   {value:30s} {count} scripts")

    print("\n" + "=" * 60)
    print(f"\n✅ Saved to: {OUTPUT_CSV}")
    print("\n🎯 These are your BEST scripts for Upwork/Fiverr!")
    print("=" * 60)


if __name__ == "__main__":
    top_scripts = extract_top_scripts()
