#!/usr/bin/env python3
"""
🧵 Fabric Pattern Browser & Generator
Find the right pattern for any task, preview it, and copy to clipboard.
"""

import sys
import subprocess
from pathlib import Path


# Color definitions
class C:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"


PATTERNS_DIR = Path(__file__).parent / "patterns"
STRATEGIES_DIR = Path(__file__).parent / "strategies"
PACKS_DIR = Path(__file__).parent / "category-packs"

# Pattern metadata
PATTERN_META = {
    "extract_wisdom": (
        "Extraction",
        "⭐",
        "Extract ideas, insights, quotes, habits, facts from any content",
    ),
    "create_hormozi_offer": (
        "Business",
        "💰",
        "Create irresistible offers using Alex Hormozi framework",
    ),
    "analyze_prose": (
        "Analysis",
        "✍️",
        "Rate writing on novelty, clarity, prose quality A-F",
    ),
    "humanize": ("Writing", "🤖", "Make AI-generated text sound naturally human"),
    "coding_master": (
        "Development",
        "💻",
        "Explain coding concepts to beginners with perfect clarity",
    ),
    "rate_value": (
        "Rating",
        "⭐",
        "Rate content value (by Daniel Miessler & Jason Haddix)",
    ),
    "find_logical_fallacies": (
        "Analysis",
        "🧠",
        "Complete fallacy encyclopedia - identify argument flaws",
    ),
    "write_hackerone_report": (
        "Security",
        "🔒",
        "Professional bug bounty report generation",
    ),
    "review_code": ("Development", "🔍", "Principal engineer-level code review"),
    "create_prd": (
        "Development",
        "📋",
        "Generate comprehensive Product Requirements Documents",
    ),
    "summarize": (
        "Summarization",
        "📝",
        "Quick content summary (20 words + 10 points + 5 takeaways)",
    ),
    "create_design_document": ("Development", "🏗️", "C4 model design document creation"),
    "analyze_threat_report": (
        "Security",
        "🛡️",
        "Extract insights, trends, stats from threat reports",
    ),
    "create_sigma_rules": ("Security", "📐", "Convert TTPs to Sigma detection rules"),
    "tweet": ("Content", "🐦", "Create engaging tweets with emojis"),
    "write_essay": ("Content", "📄", "Professional essay writing"),
    "improve_writing": ("Writing", "✨", "General writing improvement and refinement"),
    "analyze_paper": (
        "Analysis",
        "📚",
        "Research paper analysis with rigor/quality assessment",
    ),
    "summarize_paper": ("Summarization", "📚", "Academic paper summarization"),
    "create_keynote": ("Content", "🎤", "TED-style keynote presentation creation"),
    "dialog_with_socrates": (
        "Philosophy",
        "🏛️",
        "Socratic method dialogue for deep thinking",
    ),
    "t_find_blindspots": ("Self-Improvement", "🎯", "Find personal blind spots"),
    "t_red_team_thinking": (
        "Self-Improvement",
        "🎯",
        "Red-team your own thinking and models",
    ),
    "extract_business_ideas": (
        "Extraction",
        "💡",
        "Extract and elaborate business ideas",
    ),
    "create_quiz": (
        "Education",
        "🎓",
        "Generate review questions from learning objectives",
    ),
    "create_flash_cards": ("Education", "🎓", "Create study flashcards"),
    "translate": ("Translation", "🌐", "Translate text between any languages"),
    "check_agreement": (
        "Utility",
        "📜",
        "Contract/agreement analysis for issues and gotchas",
    ),
    "create_mermaid_visualization": ("Visualization", "📊", "Create Mermaid diagrams"),
    "analyze_sales_call": ("Business", "💼", "Sales call performance rating 1-10"),
    "prepare_7s_strategy": (
        "Business",
        "💼",
        "McKinsey 7S strategic briefing document",
    ),
}


def get_categories():
    """Scan patterns directory for category folders."""
    categories = {}
    for cat_dir in sorted(PACKS_DIR.iterdir()):
        if cat_dir.is_dir():
            name = cat_dir.name
            patterns = [p.name for p in cat_dir.iterdir() if p.is_dir()]
            categories[name] = patterns
    return categories


def list_patterns(search=None, category=None):
    """List patterns with optional filtering."""
    categories = get_categories()

    if search:
        search = search.lower()

    print(f"\n{C.BOLD}{C.CYAN}🧵 FABRIC PATTERN BROWSER{C.RESET}\n")

    if category:
        cat_key = None
        for k in categories:
            if category.lower() in k.lower():
                cat_key = k
                break
        if cat_key:
            patterns = categories[cat_key]
            print(f"{C.BOLD}Category: {C.GREEN}{cat_key}{C.RESET}\n")
            for i, p in enumerate(sorted(patterns), 1):
                meta = PATTERN_META.get(p, ("Other", "", ""))
                print(
                    f"  {C.YELLOW}{i:3d}.{C.RESET} {C.BOLD}{p}{C.RESET} {meta[1]} {C.DIM}{meta[2]}{C.RESET}"
                )
        else:
            print(f"{C.RED}Category not found. Available:{C.RESET}")
            for k in categories:
                print(f"  - {k}")
    elif search:
        print(f"{C.BOLD}Search results for: {C.GREEN}'{search}'{C.RESET}\n")
        found = 0
        for cat_name, patterns in categories.items():
            matches = [p for p in patterns if search in p.lower()]
            if matches:
                print(f"  {C.BOLD}{cat_name}:{C.RESET}")
                for p in sorted(matches):
                    meta = PATTERN_META.get(p, ("Other", "", ""))
                    print(
                        f"    {C.YELLOW}→{C.RESET} {C.BOLD}{p}{C.RESET} {meta[1]} {C.DIM}{meta[2]}{C.RESET}"
                    )
                    found += 1
        if found == 0:
            # Search all patterns
            all_patterns = []
            for p in PATTERNS_DIR.iterdir():
                if p.is_dir() and search in p.name.lower():
                    all_patterns.append(p.name)
            if all_patterns:
                print(f"  {C.BOLD}All patterns:{C.RESET}")
                for p in sorted(all_patterns):
                    meta = PATTERN_META.get(p, ("Other", "", ""))
                    print(
                        f"    {C.YELLOW}→{C.RESET} {C.BOLD}{p}{C.RESET} {meta[1]} {C.DIM}{meta[2]}{C.RESET}"
                    )
            else:
                print(f"  {C.RED}No patterns found.{C.RESET}")
    else:
        print(f"{C.BOLD}Categories ({len(categories)}):{C.RESET}\n")
        for cat_name, patterns in categories.items():
            print(f"  {C.GREEN}{cat_name}{C.RESET} ({len(patterns)} patterns)")
        print(
            f"\n{C.DIM}Usage: python3 pattern_browser.py [search term] [--category name] --preview name --copy name{C.RESET}"
        )


def preview_pattern(name):
    """Preview a pattern's system.md content."""
    # Search in all directories
    search_dirs = [PATTERNS_DIR] + list(PACKS_DIR.iterdir())

    for d in search_dirs:
        if not d.is_dir():
            continue
        pattern_dir = d / name
        system_md = pattern_dir / "system.md"
        if system_md.exists():
            print(f"\n{C.BOLD}{C.CYAN}📄 Pattern: {C.GREEN}{name}{C.RESET}\n")
            print(f"{C.DIM}{'─' * 60}{C.RESET}")
            content = system_md.read_text()
            # Syntax highlight sections
            for line in content.split("\n"):
                if line.startswith("# "):
                    print(f"{C.BOLD}{C.MAGENTA}{line}{C.RESET}")
                elif line.startswith("##") or line.startswith("###"):
                    print(f"{C.BOLD}{C.BLUE}{line}{C.RESET}")
                elif (
                    line.startswith("- ")
                    or line.startswith("1.")
                    or line.startswith("2.")
                ):
                    print(f"  {C.YELLOW}{line}{C.RESET}")
                elif line.strip() == "":
                    print()
                else:
                    print(f"  {C.WHITE}{line}{C.RESET}")
            print(f"{C.DIM}{'─' * 60}{C.RESET}\n")
            return True

    print(f"{C.RED}Pattern '{name}' not found.{C.RESET}")
    return False


def copy_to_clipboard(name):
    """Copy pattern to clipboard."""
    search_dirs = [PATTERNS_DIR] + list(PACKS_DIR.iterdir())

    for d in search_dirs:
        if not d.is_dir():
            continue
        pattern_dir = d / name
        system_md = pattern_dir / "system.md"
        if system_md.exists():
            content = system_md.read_text()
            try:
                subprocess.run(["pbcopy"], input=content, text=True, check=True)
                print(f"\n{C.GREEN}✅ Pattern '{name}' copied to clipboard!{C.RESET}\n")
                print(
                    f"{C.DIM}Paste it into Claude, ChatGPT, Gemini, or any AI tool.{C.RESET}\n"
                )
            except Exception:
                print(f"{content}")
            return True

    print(f"{C.RED}Pattern '{name}' not found.{C.RESET}")
    return False


def suggest_pattern(task_description):
    """Suggest patterns based on task description."""
    task = task_description.lower()
    suggestions = []

    keywords = {
        "extract_wisdom": [
            "extract",
            "insights",
            "wisdom",
            "ideas",
            "summarize content",
            "analyze content",
        ],
        "summarize": ["summarize", "summary", "brief", "overview", "tl;dr"],
        "review_code": ["review code", "code review", "check code", "analyze code"],
        "improve_writing": [
            "improve writing",
            "edit",
            "rewrite",
            "better writing",
            "fix grammar",
        ],
        "humanize": ["humanize", "make human", "natural", "less ai", "sound human"],
        "create_prd": [
            "prd",
            "product requirements",
            "requirements document",
            "product spec",
        ],
        "create_hormozi_offer": [
            "offer",
            "hormozi",
            "sales offer",
            "irresistible offer",
            "pricing",
        ],
        "write_essay": ["essay", "article", "blog post", "write content"],
        "tweet": ["tweet", "twitter", "social media", "post"],
        "analyze_paper": ["paper", "research", "academic", "study"],
        "find_logical_fallacies": [
            "fallacy",
            "logic",
            "argument",
            "reasoning",
            "debate",
        ],
        "create_design_document": [
            "design doc",
            "architecture",
            "system design",
            "technical design",
        ],
        "create_quiz": ["quiz", "test", "questions", "exam"],
        "translate": ["translate", "translation", "language"],
        "create_flash_cards": ["flashcard", "flash cards", "study cards"],
        "analyze_sales_call": ["sales call", "sales", "pitch review"],
        "write_hackerone_report": [
            "bug bounty",
            "security report",
            "vulnerability report",
            "hackerone",
        ],
    }

    for pattern, keywords in keywords.items():
        for kw in keywords:
            if kw in task:
                meta = PATTERN_META.get(pattern, ("Other", "", ""))
                suggestions.append((pattern, meta))
                break

    if suggestions:
        print(
            f"\n{C.BOLD}{C.CYAN}🎯 Suggested patterns for: '{task_description}'{C.RESET}\n"
        )
        for i, (pattern, meta) in enumerate(suggestions[:5], 1):
            print(
                f"  {C.YELLOW}{i}.{C.RESET} {C.BOLD}{pattern}{C.RESET} {meta[1]} {C.DIM}{meta[2]}{C.RESET}"
            )
            print(
                f"     Preview: {C.CYAN}python3 pattern_browser.py --preview {pattern}{C.RESET}"
            )
            print(
                f"     Copy:    {C.CYAN}python3 pattern_browser.py --copy {pattern}{C.RESET}"
            )
            print()
    else:
        print(
            f"\n{C.YELLOW}No specific match found. Try browsing all patterns:{C.RESET}"
        )
        print(f"  {C.CYAN}python3 pattern_browser.py{C.RESET}\n")


def show_stats():
    """Show usage statistics."""
    total_patterns = sum(1 for p in PATTERNS_DIR.iterdir() if p.is_dir())
    total_strategies = sum(1 for s in STRATEGIES_DIR.iterdir() if s.suffix == ".json")
    categories = get_categories()
    total_pack_patterns = sum(len(p) for p in categories.values())

    print(f"\n{C.BOLD}{C.CYAN}📊 FABRIC TOOLKIT STATISTICS{C.RESET}\n")
    print(f"  Total Patterns:        {C.GREEN}{total_patterns}{C.RESET}")
    print(f"  Reasoning Strategies:  {C.GREEN}{total_strategies}{C.RESET}")
    print(f"  Category Packs:        {C.GREEN}{len(categories)}{C.RESET}")
    print(f"  Patterns in Packs:     {C.GREEN}{total_pack_patterns}{C.RESET}")
    print()

    print(f"  {C.BOLD}Categories:{C.RESET}")
    for cat_name, patterns in sorted(categories.items()):
        bar = "█" * min(len(patterns), 50)
        print(
            f"    {C.YELLOW}{cat_name:30}{C.RESET} {C.GREEN}{bar}{C.RESET} {len(patterns)}"
        )
    print()


def show_help():
    """Show help message."""
    print(
        f"""
{C.BOLD}{C.CYAN}🧵 FABRIC PATTERN BROWSER & GENERATOR{C.RESET}

{C.BOLD}USAGE:{C.RESET}
  python3 pattern_browser.py                          # Browse all categories
  python3 pattern_browser.py <search>                 # Search patterns
  python3 pattern_browser.py --category <name>        # Browse category
  python3 pattern_browser.py --preview <pattern>      # Preview pattern
  python3 pattern_browser.py --copy <pattern>         # Copy to clipboard
  python3 pattern_browser.py --suggest "<task>"       # Suggest patterns
  python3 pattern_browser.py --stats                  # Show statistics
  python3 pattern_browser.py --help                   # This help

{C.BOLD}EXAMPLES:{C.RESET}
  python3 pattern_browser.py wisdom                   # Search for "wisdom"
  python3 pattern_browser.py --category developer     # Browse developer pack
  python3 pattern_browser.py --preview extract_wisdom # Preview pattern
  python3 pattern_browser.py --copy humanize          # Copy to clipboard
  python3 pattern_browser.py --suggest "analyze my code" # Get suggestions

{C.BOLD}TIP:{C.RESET}
  Copy a pattern to clipboard, then paste into any AI tool!
"""
    )


def main():
    if len(sys.argv) < 2:
        show_stats()
        list_patterns()
        return

    args = sys.argv[1:]

    if "--help" in args or "-h" in args:
        show_help()
    elif "--stats" in args:
        show_stats()
    elif "--preview" in args:
        idx = args.index("--preview")
        if idx + 1 < len(args):
            preview_pattern(args[idx + 1])
        else:
            print(f"{C.RED}Usage: --preview <pattern_name>{C.RESET}")
    elif "--copy" in args:
        idx = args.index("--copy")
        if idx + 1 < len(args):
            copy_to_clipboard(args[idx + 1])
        else:
            print(f"{C.RED}Usage: --copy <pattern_name>{C.RESET}")
    elif "--suggest" in args:
        idx = args.index("--suggest")
        if idx + 1 < len(args):
            suggest_pattern(args[idx + 1])
        else:
            print(f'{C.RED}Usage: --suggest "<task description>"{C.RESET}')
    elif "--category" in args:
        idx = args.index("--category")
        if idx + 1 < len(args):
            list_patterns(category=args[idx + 1])
        else:
            print(f"{C.RED}Usage: --category <name>{C.RESET}")
    else:
        list_patterns(search=" ".join(args))


if __name__ == "__main__":
    main()
