#!/usr/bin/env python3
"""
Automated IMAGE_PRODUCT_MAPPING_V2 Generator
Reads deepdive_analysis CSV and generates product-ready image mappings
"""

import csv
import os
from datetime import datetime
from pathlib import Path


class ImageMappingGenerator:
    def __init__(self, deepdive_csv, output_csv, quality_threshold=80):
        self.deepdive_csv = deepdive_csv
        self.output_csv = output_csv
        self.quality_threshold = quality_threshold
        self.mapping_counter = 1

    def determine_category(self, file_path, directory):
        """Categorize image based on directory and filename"""
        path_lower = file_path.lower()
        dir_lower = directory.lower()

        # Category mapping based on directory structure
        if "etsy" in dir_lower:
            if "animal" in dir_lower or "cat" in path_lower or "dog" in path_lower:
                return ("Stationery", "Stickers", "Animal Cute")
            elif "quote" in dir_lower or "funny" in path_lower:
                return ("Drinkware", "Mugs", "Sarcastic Humor")
            elif "t_shirt" in dir_lower or "shirt" in path_lower:
                return ("Apparel", "T-Shirts", "Graphic Tees")
            elif "holiday" in dir_lower or "christmas" in path_lower:
                return ("Home & Living", "Ornaments", "Holiday Decor")
            else:
                return ("Stationery", "Stickers", "General")

        elif "dalle" in dir_lower:
            if "cyberpunk" in path_lower or "neon" in path_lower:
                return ("Digital Art", "Digital Download", "Cyberpunk Futuristic")
            elif "fantasy" in path_lower or "dragon" in path_lower:
                return ("Digital Art", "Digital Download", "Fantasy Epic")
            else:
                return ("Digital Art", "Digital Download", "AI Generated")

        elif "ideo" in dir_lower:
            if "kawaii" in path_lower or "anime" in path_lower or "chibi" in path_lower:
                return ("Stationery", "Stickers", "Kawaii Chibi")
            elif "xmas" in dir_lower or "christmas" in path_lower:
                return ("Apparel", "T-Shirts", "Holiday Seasonal")
            else:
                return ("Stationery", "Stickers", "Aesthetic")

        elif "leodowns" in dir_lower:
            if "vaporwave" in path_lower:
                return ("Home & Living", "Wall Art", "Vaporwave Retro")
            elif "gaming" in path_lower or "gamer" in path_lower:
                return ("Apparel", "Hoodies", "Gaming Fashion")
            else:
                return ("Digital Art", "Digital Download", "Mixed Style")

        elif "cleanshot" in dir_lower:
            return ("Accessories", "Phone Cases", "Digital Glitch")

        elif "carbons" in dir_lower:
            return ("Digital Art", "Mockups", "Dashboard UI")

        else:
            # Default based on composition_type
            return ("Digital Art", "Digital Download", "General")

    def determine_platform(self, category, subcategory, style_tag):
        """Suggest primary platform based on category and style"""
        if "Stickers" in subcategory:
            return ("Redbubble", "Etsy,TikTok Shop")
        elif "Mug" in subcategory:
            return ("Etsy", "Amazon,Redbubble")
        elif "Hoodie" in subcategory or "T-Shirt" in subcategory:
            if "Gaming" in style_tag or "Kawaii" in style_tag:
                return ("TikTok Shop", "Redbubble,Etsy")
            else:
                return ("Redbubble", "Etsy,Amazon")
        elif "Digital Download" in subcategory:
            return ("Etsy", "Gumroad")
        elif "Phone Case" in subcategory:
            return ("TikTok Shop", "Redbubble,Etsy")
        elif "Wall Art" in subcategory:
            return ("Redbubble", "Etsy,Society6")
        else:
            return ("Etsy", "Redbubble")

    def extract_color_palette(self, dominant_colors):
        """Extract simplified color palette from dominant_colors string"""
        if not dominant_colors or dominant_colors == "":
            return "multicolor"

        # Parse RGB values and determine color names
        colors = []
        if (
            "rgb(255" in dominant_colors
            or "rgb(224" in dominant_colors
            or "rgb(192" in dominant_colors
        ):
            if "0,128" in dominant_colors or "96,192" in dominant_colors:
                colors.append("neon pink")
            if ",224,224)" in dominant_colors or ",224,192)" in dominant_colors:
                colors.append("white")
            if "255,0,128" in dominant_colors:
                colors.append("hot pink")

        if "rgb(0,0,0)" in dominant_colors or "rgb(32,32,32)" in dominant_colors:
            colors.append("black")

        if "rgb(0,255" in dominant_colors or "rgb(0,224" in dominant_colors:
            colors.append("cyan")

        if "rgb(128,0,255)" in dominant_colors or "rgb(96,32,192)" in dominant_colors:
            colors.append("purple")

        if not colors:
            colors.append("multicolor")

        return ",".join(colors[:3])  # Max 3 colors

    def determine_season_relevance(self, file_path, directory):
        """Determine seasonal relevance"""
        path_lower = file_path.lower()
        dir_lower = directory.lower()

        seasons = []
        if (
            "christmas" in path_lower
            or "xmas" in path_lower
            or "santa" in path_lower
            or "holiday" in dir_lower
        ):
            seasons.extend(["Q4", "Nov", "Dec"])
        if "valentine" in path_lower or "love" in path_lower or "heart" in path_lower:
            seasons.extend(["Q1", "Feb"])
        if "halloween" in path_lower or "spooky" in path_lower:
            seasons.extend(["Q4", "Oct"])
        if "gaming" in path_lower or "gamer" in path_lower or "pixel" in path_lower:
            seasons.extend(["Q4", "Q1"])  # Gaming peak seasons

        if not seasons:
            return "all_year"

        return ",".join(list(set(seasons)))

    def generate_seo_alt_text(self, file_name, category, style_tag, color_palette):
        """Generate SEO-friendly alt text"""
        # Remove extension and clean filename
        base_name = Path(file_name).stem
        # Remove UUID patterns and clean up
        base_name = base_name.replace("_", " ").replace("-", " ")

        # Build alt text components
        components = []
        if style_tag:
            components.append(style_tag)
        if category:
            components.append(category.lower())
        if color_palette and color_palette != "multicolor":
            components.append(f"with {color_palette} colors")

        # Combine
        alt_text = " ".join(components)
        if len(alt_text) > 125:
            alt_text = alt_text[:122] + "..."

        return alt_text if alt_text else base_name[:125]

    def process_deepdive_csv(self, max_images=1000):
        """Process deepdive CSV and generate IMAGE_PRODUCT_MAPPING_V2 rows"""
        mappings = []

        print(f"Reading {self.deepdive_csv}...")

        with open(self.deepdive_csv, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)

            for row in reader:
                # Filter criteria
                is_image = row.get("is_image") == "True"
                quality_score_str = row.get("quality_score", "0").strip()
                quality_score = float(quality_score_str) if quality_score_str else 0
                file_size_mb_str = row.get("file_size_mb", "0").strip()
                file_size_mb = float(file_size_mb_str) if file_size_mb_str else 0
                directory = row.get("directory", "")

                # Skip non-images, low quality, thumbnails (gallery covers), and test files
                if not is_image:
                    continue
                if quality_score < self.quality_threshold:
                    continue
                if file_size_mb < 0.01:  # Skip tiny files
                    continue
                if "thumbnail" in directory.lower():
                    continue  # Skip gallery cover images
                if "psd-tools/tests" in directory.lower():
                    continue  # Skip Adobe test files

                # Extract data
                file_path = row.get("file_path", "")
                file_name = row.get("file_name", "")
                image_width = row.get("image_width", "")
                image_height = row.get("image_height", "")
                image_format = row.get("image_format", "")
                dominant_colors = row.get("dominant_colors", "")
                composition_type = row.get("composition_type", "")

                # Generate mapping data
                category, subcategory, style_tag = self.determine_category(
                    file_path, directory
                )
                primary_platform, secondary_platforms = self.determine_platform(
                    category, subcategory, style_tag
                )
                color_palette = self.extract_color_palette(dominant_colors)
                season_relevance = self.determine_season_relevance(file_path, directory)
                seo_alt_text = self.generate_seo_alt_text(
                    file_name, category, style_tag, color_palette
                )

                # Create mapping row
                mapping_id = f"MAP{self.mapping_counter:04d}"
                image_id = f"IMG_{directory[:3].upper()}_{self.mapping_counter:05d}"

                mapping = {
                    "mapping_id": mapping_id,
                    "image_file_path": file_path,
                    "image_file_name": file_name,
                    "image_id": image_id,
                    "directory": directory,
                    "file_size_mb": file_size_mb,
                    "image_width": image_width,
                    "image_height": image_height,
                    "image_format": image_format,
                    "quality_score": quality_score,
                    "product_id": "UNMAPPED",  # Will be mapped manually or via next automation step
                    "usage_type": "available",
                    "platform": primary_platform,
                    "secondary_platforms": secondary_platforms,
                    "listing_status": "pending",
                    "category_tag": category,
                    "subcategory": subcategory,
                    "style_tag": style_tag,
                    "color_palette": color_palette,
                    "season_relevance": season_relevance,
                    "composition_type": composition_type,
                    "seo_alt_text": seo_alt_text,
                    "automation_tagged": "yes",
                    "batch_upload_group": f"BATCH_{datetime.now().strftime('%Y%m%d')}_AUTO",
                }

                mappings.append(mapping)
                self.mapping_counter += 1

                # Limit to max_images
                if len(mappings) >= max_images:
                    break

        print(f"Generated {len(mappings)} image mappings")
        return mappings

    def write_mappings_csv(self, mappings):
        """Write mappings to CSV file"""
        if not mappings:
            print("No mappings to write")
            return

        fieldnames = [
            "mapping_id",
            "image_file_path",
            "image_file_name",
            "image_id",
            "directory",
            "file_size_mb",
            "image_width",
            "image_height",
            "image_format",
            "quality_score",
            "product_id",
            "usage_type",
            "platform",
            "secondary_platforms",
            "listing_status",
            "category_tag",
            "subcategory",
            "style_tag",
            "color_palette",
            "season_relevance",
            "composition_type",
            "seo_alt_text",
            "automation_tagged",
            "batch_upload_group",
        ]

        print(f"Writing to {self.output_csv}...")

        with open(self.output_csv, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(mappings)

        print(f"✅ Successfully wrote {len(mappings)} mappings to {self.output_csv}")

    def generate_stats(self, mappings):
        """Generate statistics about the mappings"""
        if not mappings:
            return

        print("\n📊 Mapping Statistics:")
        print(f"Total images mapped: {len(mappings)}")

        # By directory
        by_dir = {}
        for m in mappings:
            dir_name = m["directory"].split("/")[0]
            by_dir[dir_name] = by_dir.get(dir_name, 0) + 1

        print("\nBy directory:")
        for dir_name, count in sorted(by_dir.items(), key=lambda x: x[1], reverse=True):
            print(f"  {dir_name}: {count} images")

        # By category
        by_category = {}
        for m in mappings:
            cat = m["category_tag"]
            by_category[cat] = by_category.get(cat, 0) + 1

        print("\nBy category:")
        for cat, count in sorted(by_category.items(), key=lambda x: x[1], reverse=True):
            print(f"  {cat}: {count} images")

        # By platform
        by_platform = {}
        for m in mappings:
            plat = m["platform"]
            by_platform[plat] = by_platform.get(plat, 0) + 1

        print("\nBy primary platform:")
        for plat, count in sorted(
            by_platform.items(), key=lambda x: x[1], reverse=True
        ):
            print(f"  {plat}: {count} images")

        # Quality distribution
        quality_ranges = {"80-85": 0, "85-90": 0, "90-95": 0, "95-100": 0, ">100": 0}
        for m in mappings:
            q = float(m["quality_score"])
            if q < 85:
                quality_ranges["80-85"] += 1
            elif q < 90:
                quality_ranges["85-90"] += 1
            elif q < 95:
                quality_ranges["90-95"] += 1
            elif q <= 100:
                quality_ranges["95-100"] += 1
            else:
                quality_ranges[">100"] += 1

        print("\nQuality distribution:")
        for range_name, count in quality_ranges.items():
            print(f"  {range_name}: {count} images")


def main():
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate IMAGE_PRODUCT_MAPPING_V2 from deepdive analysis"
    )
    parser.add_argument(
        "--deepdive",
        default="deepdive_analysis_20260105_014740.csv",
        help="Deepdive CSV file to read",
    )
    parser.add_argument(
        "--output",
        default="IMAGE_PRODUCT_MAPPING_V2_AUTO.csv",
        help="Output CSV file to write",
    )
    parser.add_argument(
        "--quality",
        type=int,
        default=80,
        help="Minimum quality score threshold (default: 80)",
    )
    parser.add_argument(
        "--max-images",
        type=int,
        default=1000,
        help="Maximum number of images to process (default: 1000)",
    )

    args = parser.parse_args()

    # Check if deepdive file exists
    if not os.path.exists(args.deepdive):
        print(f"❌ Error: Deepdive file not found: {args.deepdive}")
        print(
            "Please run deepdive_analysis.py first or specify correct file with --deepdive"
        )
        return 1

    # Generate mappings
    generator = ImageMappingGenerator(args.deepdive, args.output, args.quality)
    mappings = generator.process_deepdive_csv(max_images=args.max_images)
    generator.write_mappings_csv(mappings)
    generator.generate_stats(mappings)

    print("\n✅ Done! Next steps:")
    print(f"1. Review {args.output}")
    print("2. Map UNMAPPED images to product_id in PRODUCT_CATALOG_V2.csv")
    print("3. Update listing_status from 'pending' to 'active' when uploaded")

    return 0


if __name__ == "__main__":
    exit(main())
