#!/usr/bin/env python3
"""
GitHub Workspace Main Entry Point

This is a minimal entry point for the GitHub workspace.
For specific functionality, navigate to the appropriate project directory.
"""

import sys
from pathlib import Path


def main():
    """Main entry point for the GitHub workspace."""
    workspace_root = Path(__file__).parent

    print("🎯 GitHub Workspace")
    print("=" * 50)
    print(f"Workspace Root: {workspace_root}")
    print("\n📁 Available Projects:")
    print("  • 00_shared_libraries - Shared utilities")
    print("  • 02_media_processing - Media tools")
    print("  • 03_automation_platforms - Automation")
    print("  • 04_content_creation - Content tools")
    print("  • 05_data_management - Data utilities")
    print("  • 06_development_tools - Dev tools")
    print("\n🚀 External Projects:")
    print("  • AvaTarArTs-Suite - AI creative platform")
    print("  • n8n - Workflow automation")
    print("  • aider - AI pair programming")
    print("  • whisper.cpp - Speech recognition")
    print("\n📚 See README.md for detailed information")
    print("📖 See CLAUDE.md for AI assistant guidance")

    return 0


if __name__ == "__main__":
    sys.exit(main())
