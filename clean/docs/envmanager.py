#!/usr/bin/env python3
"""
🔑 EnvManager Pro - Interactive API Key Management Dashboard
Beautiful TUI for managing 130+ API keys across 18 categories.
"""

import os
import sys
import subprocess
from pathlib import Path
from datetime import datetime


# ─── Color Palette ───
class C:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    ITALIC = "\033[3m"
    UNDERLINE = "\033[4m"
    BLINK = "\033[5m"

    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"

    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"


# ─── Configuration ───
ENV_D_DIR = Path(os.environ.get("ENV_D_DIR", Path.home() / ".env.d"))
KEY_CATEGORIES = {
    "llm-apis.env": ("🤖", "LLM APIs", "OpenAI, Anthropic, Groq, etc."),
    "github.env": ("🐙", "GitHub", "Personal access tokens"),
    "google-cloud.env": ("☁️", "Google Cloud", "GCP, Vertex AI, etc."),
    "seo-analytics.env": ("📊", "SEO & Analytics", "Ahrefs, SEMrush, etc."),
    "audio-music.env": ("🎵", "Audio & Music", "Suno, ElevenLabs, etc."),
    "automation-workflow.env": ("⚡", "Automation", "Zapier, Make, etc."),
    "chatkit-keys.env": ("💬", "Chat & Communication", "Twilio, SendGrid, etc."),
    "cloud-infrastructure.env": ("🏗️", "Cloud Infrastructure", "AWS, Azure, etc."),
    "documents.env": ("📄", "Documents", "PDF tools, converters, etc."),
    "dev-tools.env": ("🔧", "Dev Tools", "Vercel, Netlify, etc."),
    "monitoring.env": ("👁️", "Monitoring", "Datadog, Sentry, etc."),
    "notifications.env": ("🔔", "Notifications", "Push, email, SMS"),
    "pexels.env": ("🖼️", "Media & Images", "Pexels, Unsplash, etc."),
    "storage.env": ("💾", "Storage", "S3, Cloudinary, etc."),
    "vector-memory.env": ("🧠", "Vector & Memory", "Pinecone, Weaviate, etc."),
    "art-vision.env": ("🎨", "Art & Vision", "Midjourney, DALL-E, etc."),
    "ice-tracker-ftp.env": ("📡", "ICE Tracker", "FTP and data feeds"),
    "costninja.env": ("💰", "Cost & Billing", "Usage tracking, billing"),
}


def clear_screen():
    os.system("clear" if os.name != "nt" else "cls")


def get_box(width, height, title=""):
    """Draw a decorative box."""
    lines = []
    lines.append(f"{C.CYAN}╔{'═' * (width - 2)}╗{C.RESET}")
    if title:
        padding = (width - len(title) - 4) // 2
        lines.append(
            f"{C.CYAN}║{C.RESET} {' ' * padding}{C.BOLD}{C.WHITE}{title}{C.RESET}{' ' * (width - len(title) - padding - 3)}{C.CYAN}║{C.RESET}"
        )
    for _ in range(height - 2):
        lines.append(f"{C.CYAN}║{C.RESET}{' ' * (width - 2)}{C.CYAN}║{C.RESET}")
    lines.append(f"{C.CYAN}╚{'═' * (width - 2)}╝{C.RESET}")
    return "\n".join(lines)


def scan_env_files():
    """Scan all .env files and extract key counts."""
    results = {}
    if not ENV_D_DIR.exists():
        return results

    for env_file in sorted(ENV_D_DIR.glob("*.env")):
        if env_file.name in ["loader.sh", "ecosystem.sh", "aliases.sh"]:
            continue

        content = env_file.read_text()
        keys = []
        for line in content.split("\n"):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key_name = line.split("=")[0].strip()
                key_value = (
                    line.split("=", 1)[1].strip() if len(line.split("=")) > 1 else ""
                )
                if key_value and key_value not in ["", '""', "''"]:
                    keys.append(
                        {
                            "name": key_name,
                            "masked": (
                                key_value[:4] + "•" * (len(key_value) - 4)
                                if len(key_value) > 4
                                else "•" * 4
                            ),
                            "length": len(key_value),
                        }
                    )

        icon, name, desc = KEY_CATEGORIES.get(
            env_file.name, ("📁", env_file.stem.replace("_", " ").title(), "")
        )
        results[env_file.name] = {
            "icon": icon,
            "name": name,
            "description": desc,
            "keys": keys,
            "key_count": len(keys),
            "file": env_file,
        }

    return results


def print_header():
    width = 70
    print(f"\n{C.CYAN}{'─' * width}{C.RESET}")
    print(f"  {C.BOLD}{C.GREEN}🔑 EnvManager Pro{C.RESET} {C.DIM}v2.0{C.RESET}")
    print(f"  {C.DIM}API Key Management System{C.RESET}")
    print(f"{C.CYAN}{'─' * width}{C.RESET}\n")


def print_dashboard(env_data):
    """Print the main dashboard."""
    clear_screen()
    print_header()

    total_keys = sum(d["key_count"] for d in env_data.values())
    total_files = len(env_data)

    # ─── Stats Bar ───
    print(f"  {C.BOLD}📊 OVERVIEW{C.RESET}")
    print(f"  {C.DIM}┌{'─' * 64}┐{C.RESET}")
    print(
        f"  {C.DIM}│{C.RESET}  Files: {C.GREEN}{total_files:3d}{C.RESET}  │  Keys: {C.GREEN}{total_keys:4d}{C.RESET}  │  Last Scan: {C.YELLOW}{datetime.now().strftime('%H:%M:%S')}{C.RESET}  {C.DIM}{' ' * 16}│{C.RESET}"
    )
    print(f"  {C.DIM}└{'─' * 64}┘{C.RESET}\n")

    # ─── Category List ───
    print(f"  {C.BOLD}📁 ENVIRONMENT FILES{C.RESET}\n")

    for i, (filename, data) in enumerate(env_data.items(), 1):
        icon = data["icon"]
        name = data["name"]
        key_count = data["key_count"]
        desc = data["description"]

        # Progress bar
        bar_width = 30
        filled = min(key_count, bar_width)
        bar = "█" * filled + "░" * (bar_width - filled)

        # Color based on key count
        if key_count == 0:
            color = C.RED
        elif key_count < 5:
            color = C.YELLOW
        else:
            color = C.GREEN

        print(
            f"  {C.DIM}{i:2d}.{C.RESET} {icon} {C.BOLD}{name:<25}{C.RESET} {color}{bar}{C.RESET} {C.BOLD}{key_count:3d}{C.RESET} keys"
        )
        if desc:
            print(f"      {C.DIM}{desc}{C.RESET}")
        print()

    # ─── Quick Actions ───
    print(f"\n  {C.BOLD}⚡ QUICK ACTIONS{C.RESET}")
    print(f"  {C.DIM}{'─' * 66}{C.RESET}")
    print(
        f"  {C.YELLOW}[V]{C.RESET}iew keys    {C.YELLOW}[A]{C.RESET}dd key    {C.YELLOW}[R]{C.RESET}otate    {C.YELLOW}[B]{C.RESET}ackup    {C.YELLOW}[S]{C.RESET}ecurity    {C.YELLOW}[Q]{C.RESET}uit"
    )
    print(f"  {C.DIM}{'─' * 66}{C.RESET}\n")


def print_keys_view(filename, data):
    """Print detailed key view for a specific env file."""
    clear_screen()
    print_header()

    icon = data["icon"]
    name = data["name"]
    print(f"  {C.BOLD}{icon} {name}{C.RESET} {C.DIM}— {filename}{C.RESET}\n")
    print(f"  {C.DIM}{'─' * 66}{C.RESET}\n")

    if data["key_count"] == 0:
        print(f"  {C.RED}⚠ No keys found in this file.{C.RESET}\n")
    else:
        print(f"  {C.BOLD}{'#':<4} {'KEY NAME':<40} {'STATUS':<12} {'VALUE'}{C.RESET}")
        print(f"  {C.DIM}{'─' * 66}{C.RESET}")

        for i, key in enumerate(data["keys"], 1):
            status = (
                f"{C.GREEN}✓ Active{C.RESET}"
                if key["length"] > 4
                else f"{C.YELLOW}⚠ Short{C.RESET}"
            )
            print(
                f"  {i:<4} {C.BOLD}{key['name']:<40}{C.RESET} {status:<18} {C.DIM}{key['masked']}{C.RESET}"
            )

    print(f"\n  {C.DIM}{'─' * 66}{C.RESET}")
    print(f"  Press {C.YELLOW}[B]{C.RESET}ack to return to dashboard\n")


def print_security_report(env_data):
    """Print security audit report."""
    clear_screen()
    print_header()

    print(f"  {C.BOLD}🔒 SECURITY AUDIT REPORT{C.RESET}\n")
    print(f"  {C.DIM}{'─' * 66}{C.RESET}\n")

    issues = []
    total_keys = 0

    for filename, data in env_data.items():
        for key in data["keys"]:
            total_keys += 1
            # Check for weak keys
            if key["length"] < 10:
                issues.append(
                    f"  {C.RED}✗{C.RESET} {filename}: {key['name']} is very short ({key['length']} chars)"
                )
            elif key["length"] < 20:
                issues.append(
                    f"  {C.YELLOW}⚠{C.RESET} {filename}: {key['name']} may be weak ({key['length']} chars)"
                )

    print(f"  Total keys scanned: {C.BOLD}{total_keys}{C.RESET}\n")

    if issues:
        print(f"  {C.BOLD}⚠ Issues Found: {len(issues)}{C.RESET}\n")
        for issue in issues[:10]:
            print(f"  {issue}")
        if len(issues) > 10:
            print(f"  {C.DIM}  ... and {len(issues) - 10} more{C.RESET}")
    else:
        print(f"  {C.GREEN}✅ All keys pass minimum security checks!{C.RESET}\n")

    print(f"\n  {C.DIM}{'─' * 66}{C.RESET}")
    print(f"  Press {C.YELLOW}[B]{C.RESET}ack to return to dashboard\n")


def main():
    """Main loop."""
    env_data = scan_env_files()

    if not env_data:
        print(f"{C.RED}Error: .env.d directory not found at {ENV_D_DIR}{C.RESET}")
        sys.exit(1)

    while True:
        print_dashboard(env_data)

        choice = input(f"  {C.BOLD}Command: {C.RESET}").strip().lower()

        if choice in ["q", "quit", "exit"]:
            print(f"\n  {C.GREEN}👋 Goodbye!{C.RESET}\n")
            break
        elif choice in ["s", "security"]:
            print_security_report(env_data)
            input(f"  {C.DIM}Press Enter to continue...{C.RESET}")
        elif choice in ["b", "backup"]:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_dir = Path.home() / ".env.d" / "backups"
            backup_dir.mkdir(exist_ok=True)

            for filename in env_data:
                src = env_data[filename]["file"]
                dst = backup_dir / f"{filename}.{timestamp}.bak"
                subprocess.run(["cp", str(src), str(dst)], capture_output=True)

            print(f"\n  {C.GREEN}✅ Backup created: {backup_dir}{C.RESET}")
            input(f"  {C.DIM}Press Enter to continue...{C.RESET}")
        elif choice.isdigit():
            idx = int(choice)
            filenames = list(env_data.keys())
            if 1 <= idx <= len(filenames):
                print_keys_view(filenames[idx - 1], env_data[filenames[idx - 1]])
                input(f"  {C.DIM}Press Enter to continue...{C.RESET}")
        elif choice in ["v", "view"]:
            # Show all keys summary
            for filename, data in env_data.items():
                if data["key_count"] > 0:
                    print(
                        f"\n  {C.BOLD}{data['icon']} {data['name']} ({data['key_count']} keys){C.RESET}"
                    )
                    for key in data["keys"][:3]:
                        print(f"    {C.DIM}{key['name']:<35}{C.RESET} {key['masked']}")
                    if data["key_count"] > 3:
                        print(
                            f"    {C.DIM}  ... and {data['key_count'] - 3} more{C.RESET}"
                        )
            print(f"\n  {C.DIM}Press Enter to continue...{C.RESET}")
            input()
        else:
            print(f"\n  {C.RED}? Unknown command. Try: V, S, B, 1-18, or Q{C.RESET}\n")
            input(f"  {C.DIM}Press Enter to continue...{C.RESET}")


if __name__ == "__main__":
    main()
