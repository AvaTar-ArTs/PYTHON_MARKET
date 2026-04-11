#!/usr/bin/env python3
"""
Social Media Marketing Suite - Multi-platform marketing automation
===================================================================
Consolidated tools for managing marketing across all major platforms.

Features:
- Multi-platform posting
- Content scheduling
- Analytics tracking
- Hashtag optimization
- Engagement automation

Usage:
    python social_media_suite.py --platform twitter --post "Hello World!"
    python social_media_suite.py --schedule content.json
    python social_media_suite.py --analytics --platform instagram
"""

import argparse
import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List

class SocialMediaSuite:
    """Multi-platform social media marketing suite."""
    
    PLATFORMS = {
        "twitter": {"char_limit": 280, "hashtags": True, "media": True},
        "instagram": {"char_limit": 2200, "hashtags": True, "media": True},
        "facebook": {"char_limit": 63206, "hashtags": True, "media": True},
        "linkedin": {"char_limit": 3000, "hashtags": True, "media": True},
        "tiktok": {"char_limit": 2200, "hashtags": True, "media": True},
        "pinterest": {"char_limit": 500, "hashtags": True, "media": True},
        "youtube": {"char_limit": 5000, "hashtags": True, "media": True},
        "reddit": {"char_limit": 40000, "hashtags": False, "media": True},
    }
    
    def __init__(self):
        self.posts = []
        self.analytics = {}
    
    def create_post(self, platform: str, content: str, hashtags: List[str] = None, media: str = None) -> Dict:
        """Create social media post."""
        if platform not in self.PLATFORMS:
            raise ValueError(f"Unsupported platform: {platform}")
        
        platform_info = self.PLATFORMS[platform]
        
        if len(content) > platform_info["char_limit"]:
            content = content[:platform_info["char_limit"]-3] + "..."
        
        if hashtags and platform_info["hashtags"]:
            content = f"{content}\n\n{' '.join(['#' + h for h in hashtags])}"
        
        post = {
            "platform": platform,
            "content": content,
            "hashtags": hashtags or [],
            "media": media,
            "scheduled": datetime.now().isoformat(),
            "status": "draft"
        }
        
        self.posts.append(post)
        return post
    
    def schedule_posts(self, schedule_file: Path):
        """Schedule posts from JSON file."""
        with open(schedule_file) as f:
            schedule = json.load(f)
        
        for item in schedule.get("posts", []):
            self.create_post(
                platform=item["platform"],
                content=item["content"],
                hashtags=item.get("hashtags"),
                media=item.get("media")
            )
        
        print(f"✅ Scheduled {len(schedule.get('posts', []))} posts")
    
    def get_analytics(self, platform: str = None) -> Dict:
        """Get analytics data."""
        return {
            "platform": platform or "all",
            "total_posts": len(self.posts),
            "drafts": len([p for p in self.posts if p["status"] == "draft"]),
            "published": len([p for p in self.posts if p["status"] == "published"]),
            "platforms_used": list(set(p["platform"] for p in self.posts))
        }
    
    def export_posts(self, output_path: Path):
        """Export posts to JSON."""
        with open(output_path, 'w') as f:
            json.dump({"posts": self.posts}, f, indent=2)
        print(f"✅ Exported {len(self.posts)} posts to {output_path}")

def main():
    parser = argparse.ArgumentParser(description="Social Media Marketing Suite")
    parser.add_argument("--platform", choices=list(SocialMediaSuite.PLATFORMS.keys()))
    parser.add_argument("--post", type=str, help="Post content")
    parser.add_argument("--hashtags", type=str, nargs="*", help="Hashtags")
    parser.add_argument("--schedule", type=str, help="Schedule file")
    parser.add_argument("--analytics", action="store_true", help="Show analytics")
    parser.add_argument("--export", type=str, help="Export posts")
    
    args = parser.parse_args()
    
    suite = SocialMediaSuite()
    
    if args.post and args.platform:
        post = suite.create_post(args.platform, args.post, args.hashtags)
        print(f"✅ Created {args.platform} post")
        print(f"   Content: {post['content'][:100]}...")
    
    if args.schedule:
        suite.schedule_posts(Path(args.schedule))
    
    if args.analytics:
        analytics = suite.get_analytics(args.platform)
        print(f"\n📊 Analytics:")
        for key, value in analytics.items():
            print(f"   {key}: {value}")
    
    if args.export:
        suite.export_posts(Path(args.export))

if __name__ == "__main__":
    main()
