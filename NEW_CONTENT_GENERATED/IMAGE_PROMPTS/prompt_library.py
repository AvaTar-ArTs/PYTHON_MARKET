#!/usr/bin/env python3
"""
AI Image Prompt Library - Manage and optimize image generation prompts
======================================================================
Create, organize, and optimize prompts for AI image generators.

Features:
- Prompt templates
- Style presets
- Batch generation
- Prompt optimization
- Export to JSON/CSV

Usage:
    python prompt_library.py --add "A beautiful sunset over mountains" --style landscape
    python prompt_library.py --list
    python prompt_library.py --export prompts.json
"""

import argparse
import json
import random
from pathlib import Path
from typing import Dict, List
from datetime import datetime

class PromptLibrary:
    """Manage AI image generation prompts."""
    
    STYLE_PRESETS = {
        "landscape": "photorealistic, 4k, detailed, natural lighting, professional photography",
        "portrait": "studio lighting, professional portrait, high detail, sharp focus",
        "anime": "anime style, vibrant colors, detailed, manga style, cel shading",
        "fantasy": "fantasy art, magical, ethereal, detailed, dramatic lighting",
        "sci-fi": "science fiction, futuristic, neon, cyberpunk, detailed",
        "abstract": "abstract art, geometric shapes, vibrant colors, modern art",
        "minimalist": "minimalist, clean, simple, elegant, white space",
        "vintage": "vintage style, retro, film grain, aged, nostalgic"
    }
    
    def __init__(self, data_file: Path = Path("prompts.json")):
        self.data_file = data_file
        self.prompts = self._load()
    
    def _load(self) -> Dict:
        """Load prompt library."""
        if self.data_file.exists():
            with open(self.data_file) as f:
                return json.load(f)
        return {"prompts": [], "categories": {}}
    
    def add_prompt(self, text: str, style: str = "", tags: List[str] = None):
        """Add prompt to library."""
        enhanced_prompt = text
        if style and style in self.STYLE_PRESETS:
            enhanced_prompt = f"{text}, {self.STYLE_PRESETS[style]}"
        
        prompt = {
            "id": len(self.prompts.get("prompts", [])) + 1,
            "text": text,
            "enhanced": enhanced_prompt,
            "style": style,
            "tags": tags or [],
            "created": datetime.now().isoformat()
        }
        
        self.prompts.setdefault("prompts", []).append(prompt)
        self._save()
        print(f"✅ Added prompt #{prompt['id']}")
    
    def list_prompts(self, style: str = None, tag: str = None):
        """List prompts in library."""
        prompts = self.prompts.get("prompts", [])
        
        if style:
            prompts = [p for p in prompts if p.get("style") == style]
        if tag:
            prompts = [p for p in prompts if tag in p.get("tags", [])]
        
        print(f"\n📝 Prompt Library ({len(prompts)} prompts):")
        for p in prompts:
            print(f"\n  #{p['id']} [{p.get('style', 'none')}]")
            print(f"  {p['text']}")
            if p['text'] != p['enhanced']:
                print(f"  Enhanced: {p['enhanced']}")
    
    def export(self, output_path: Path, format: str = "json"):
        """Export prompt library."""
        if format == "json":
            with open(output_path, 'w') as f:
                json.dump(self.prompts, f, indent=2)
        elif format == "csv":
            import csv
            with open(output_path, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=['id', 'text', 'enhanced', 'style', 'tags'])
                writer.writeheader()
                for p in self.prompts.get("prompts", []):
                    writer.writerow({**p, 'tags': ','.join(p.get('tags', []))})
        
        print(f"✅ Exported to {output_path}")
    
    def _save(self):
        """Save prompt library."""
        with open(self.data_file, 'w') as f:
            json.dump(self.prompts, f, indent=2)

def main():
    parser = argparse.ArgumentParser(description="AI Image Prompt Library")
    parser.add_argument("--add", type=str, help="Add prompt text")
    parser.add_argument("--style", type=str, choices=list(PromptLibrary.STYLE_PRESETS.keys()))
    parser.add_argument("--tags", type=str, nargs="*", help="Prompt tags")
    parser.add_argument("--list", action="store_true", help="List prompts")
    parser.add_argument("--export", type=str, help="Export library")
    parser.add_argument("--format", choices=["json", "csv"], default="json")
    
    args = parser.parse_args()
    
    library = PromptLibrary()
    
    if args.add:
        library.add_prompt(args.add, args.style, args.tags)
    
    if args.list:
        library.list_prompts(args.style)
    
    if args.export:
        library.export(Path(args.export), args.format)

if __name__ == "__main__":
    main()
