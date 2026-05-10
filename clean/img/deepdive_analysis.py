#!/usr/bin/env python3
"""
Deep Dive Analysis Tool for Pictures Directory
Comprehensive analysis with intelligent content-awareness and CSV output
"""

import os
import csv
import math
from pathlib import Path
from collections import defaultdict, Counter
from datetime import datetime
import hashlib
from typing import Dict, List, Optional

# Try to import image analysis libraries
try:
    from PIL import Image
    from PIL.ExifTags import TAGS, GPSTAGS

    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False
    print("⚠️  PIL/Pillow not available - image content analysis will be limited")

try:
    import exifread

    EXIFREAD_AVAILABLE = True
except ImportError:
    EXIFREAD_AVAILABLE = False


class PicturesDeepDive:
    def __init__(
        self, root_path: str, batch_size: int = 100, max_files: Optional[int] = None
    ):
        """
        Initialize deep dive analyzer

        Args:
            root_path: Root directory to analyze
            batch_size: Number of files to process per batch (50-200 recommended)
            max_files: Maximum total files to process (None for unlimited)
        """
        self.root_path = Path(root_path)
        self.batch_size = max(50, min(200, batch_size))  # Clamp between 50-200
        self.max_files = max_files
        self.file_data = []  # Store detailed file information for CSV
        self.stats = {
            "total_files": 0,
            "total_directories": 0,
            "file_types": Counter(),
            "file_sizes": {"total_bytes": 0, "by_type": defaultdict(int)},
            "directories": {},
            "gallery_status": {},
            "duplicates": {
                "by_hash": defaultdict(list),
                "by_name": defaultdict(list),
                "by_size": defaultdict(list),
                "duplicate_groups": [],
                "total_duplicate_files": 0,
                "wasted_space": 0,
            },
            "patterns": {},
            "largest_files": [],
            "depth_analysis": {
                "depths": [],
                "depth_distribution": Counter(),
                "max_depth": 0,
                "min_depth": 0,
                "avg_depth": 0,
                "deepest_paths": [],
                "depth_by_directory": {},
            },
        }
        self.image_extensions = {
            ".jpg",
            ".jpeg",
            ".png",
            ".gif",
            ".webp",
            ".bmp",
            ".tiff",
            ".tif",
            ".psd",
            ".svg",
            ".ico",
            ".heic",
            ".heif",
        }
        self.gallery_indicators = [
            "gallery.json",
            "index.html",
            "gallery_macros.jinja",
            "index_template.jinja",
        ]
        self.hash_chunk_size = 8192
        self.csv_file = None
        self.csv_writer = None
        self.csv_fieldnames = None

    def analyze(self, incremental_csv: bool = True):
        """Run complete deep dive analysis with content-awareness"""
        print("🔍 Starting Deep Dive Analysis with Content-Awareness...")
        print(f"📁 Analyzing: {self.root_path}")
        print("=" * 80)

        # Initialize CSV file for incremental writing
        if incremental_csv:
            self._initialize_csv()

        self._scan_directory_structure_with_content()
        self._analyze_file_types()
        self._analyze_depths()
        self._detect_duplicates()
        self._analyze_galleries()
        self._identify_patterns()
        self._calculate_statistics()

        # Close CSV file if it was opened
        if incremental_csv and self.csv_file:
            csv_path = self._csv_path if hasattr(self, "_csv_path") else None
            self.csv_file.close()
            self.csv_file = None
            self.csv_writer = None
            if csv_path:
                print(f"\n✅ CSV file finalized: {csv_path}")

        print("\n✅ Analysis Complete!")
        return self.stats

    def _analyze_image_content(self, file_path: Path) -> Dict:
        """Advanced intelligent content analysis for image files"""
        content_info = {
            "is_image": False,
            "width": None,
            "height": None,
            "aspect_ratio": None,
            "mode": None,
            "format": None,
            "has_transparency": None,
            "exif_available": False,
            "camera_make": None,
            "camera_model": None,
            "date_taken": None,
            "orientation": None,
            "color_space": None,
            "dominant_colors": None,
            "brightness": None,
            "contrast": None,
            "file_size_mb": None,
            # Advanced analysis fields
            "sharpness_score": None,
            "colorfulness": None,
            "saturation": None,
            "entropy": None,
            "composition_type": None,
            "is_portrait": None,
            "is_landscape": None,
            "is_square": None,
            "color_count": None,
            "visual_complexity": None,
            "quality_score": None,
        }

        if not PIL_AVAILABLE:
            return content_info

        try:
            with Image.open(file_path) as img:
                content_info["is_image"] = True
                content_info["width"] = img.width
                content_info["height"] = img.height
                content_info["aspect_ratio"] = (
                    round(img.width / img.height, 2) if img.height > 0 else None
                )
                content_info["mode"] = img.mode
                content_info["format"] = img.format
                content_info["has_transparency"] = (
                    img.mode in ("RGBA", "LA", "P") and "transparency" in img.info
                )

                # Determine orientation
                if img.width > img.height:
                    content_info["is_landscape"] = True
                    content_info["is_portrait"] = False
                elif img.height > img.width:
                    content_info["is_portrait"] = True
                    content_info["is_landscape"] = False
                else:
                    content_info["is_square"] = True
                    content_info["is_portrait"] = False
                    content_info["is_landscape"] = False

                # Get file size
                try:
                    file_stat = os.stat(file_path)
                    content_info["file_size_mb"] = round(
                        file_stat.st_size / (1024 * 1024), 2
                    )
                except:
                    pass

                # Extract EXIF data
                exif_data = {}
                if hasattr(img, "_getexif") and img._getexif() is not None:
                    exif_data = img._getexif()
                    content_info["exif_available"] = True

                    # Parse EXIF tags
                    for tag_id, value in exif_data.items():
                        tag = TAGS.get(tag_id, tag_id)

                        if tag == "Make":
                            content_info["camera_make"] = str(value)
                        elif tag == "Model":
                            content_info["camera_model"] = str(value)
                        elif tag == "DateTimeOriginal":
                            content_info["date_taken"] = str(value)
                        elif tag == "Orientation":
                            content_info["orientation"] = value
                        elif tag == "ColorSpace":
                            content_info["color_space"] = value

                # Try exifread as fallback
                if not content_info["exif_available"] and EXIFREAD_AVAILABLE:
                    try:
                        with open(file_path, "rb") as f:
                            tags = exifread.process_file(f)
                            if tags:
                                content_info["exif_available"] = True
                                if "EXIF DateTimeOriginal" in tags:
                                    content_info["date_taken"] = str(
                                        tags["EXIF DateTimeOriginal"]
                                    )
                                if "Image Make" in tags:
                                    content_info["camera_make"] = str(
                                        tags["Image Make"]
                                    )
                                if "Image Model" in tags:
                                    content_info["camera_model"] = str(
                                        tags["Image Model"]
                                    )
                    except:
                        pass

                # Advanced image analysis
                try:
                    # Convert to grayscale for analysis
                    gray = img.convert("L")
                    pixels = list(gray.getdata())

                    if pixels:
                        # Calculate average brightness
                        avg_brightness = sum(pixels) / len(pixels)
                        content_info["brightness"] = round(
                            avg_brightness / 255.0 * 100, 1
                        )  # Percentage

                        # Contrast calculation (standard deviation)
                        mean = avg_brightness
                        variance = sum((p - mean) ** 2 for p in pixels) / len(pixels)
                        std_dev = variance**0.5
                        content_info["contrast"] = round(
                            std_dev / 255.0 * 100, 1
                        )  # Percentage

                        # Sharpness estimation (Laplacian variance approximation)
                        # Sample edges to estimate sharpness
                        if img.width > 2 and img.height > 2:
                            sharpness_values = []
                            for y in range(1, min(img.height - 1, 100), 5):
                                for x in range(1, min(img.width - 1, 100), 5):
                                    try:
                                        center = gray.getpixel((x, y))
                                        right = gray.getpixel((x + 1, y))
                                        bottom = gray.getpixel((x, y + 1))
                                        # Laplacian-like edge detection
                                        edge_strength = abs(2 * center - right - bottom)
                                        sharpness_values.append(edge_strength)
                                    except:
                                        pass

                            if sharpness_values:
                                avg_sharpness = sum(sharpness_values) / len(
                                    sharpness_values
                                )
                                content_info["sharpness_score"] = round(
                                    avg_sharpness / 255.0 * 100, 1
                                )

                        # Entropy (information content / visual complexity)
                        pixel_counts = Counter(pixels)
                        total_pixels = len(pixels)
                        entropy = 0
                        for count in pixel_counts.values():
                            if count > 0:
                                prob = count / total_pixels
                                entropy -= prob * math.log2(prob) if prob > 0 else 0
                        # Normalize entropy (0-100 scale, max entropy for 256 levels is ~8 bits)
                        normalized_entropy = (entropy / 8.0) * 100 if entropy > 0 else 0
                        content_info["entropy"] = round(min(normalized_entropy, 100), 1)
                        content_info["visual_complexity"] = round(
                            min(normalized_entropy, 100), 1
                        )
                except:
                    pass

                # Advanced color analysis
                try:
                    if img.mode != "RGB":
                        rgb_img = img.convert("RGB")
                    else:
                        rgb_img = img

                    # Sample pixels (every 8th pixel for better coverage)
                    pixels = []
                    step = max(1, min(8, img.width // 100, img.height // 100))
                    for y in range(0, img.height, step):
                        for x in range(0, img.width, step):
                            try:
                                pixels.append(rgb_img.getpixel((x, y)))
                            except:
                                pass

                    if pixels:
                        # Color analysis
                        color_groups = defaultdict(int)
                        total_saturation = 0
                        total_colorfulness = 0

                        for r, g, b in pixels:
                            # Quantize colors for dominant color detection
                            r_q = (r // 32) * 32
                            g_q = (g // 32) * 32
                            b_q = (b // 32) * 32
                            color_groups[(r_q, g_q, b_q)] += 1

                            # Calculate saturation
                            max_val = max(r, g, b)
                            min_val = min(r, g, b)
                            if max_val > 0:
                                saturation = (max_val - min_val) / max_val
                                total_saturation += saturation

                            # Calculate colorfulness (distance from gray)
                            gray_val = (r + g + b) / 3
                            colorfulness = (
                                (r - gray_val) ** 2
                                + (g - gray_val) ** 2
                                + (b - gray_val) ** 2
                            ) ** 0.5
                            total_colorfulness += colorfulness

                        # Get top 5 dominant colors
                        top_colors = sorted(
                            color_groups.items(), key=lambda x: x[1], reverse=True
                        )[:5]
                        content_info["dominant_colors"] = [
                            f"rgb({c[0][0]},{c[0][1]},{c[0][2]})" for c in top_colors
                        ]
                        content_info["color_count"] = len(color_groups)

                        # Average saturation and colorfulness
                        if pixels:
                            content_info["saturation"] = round(
                                (total_saturation / len(pixels)) * 100, 1
                            )
                            content_info["colorfulness"] = round(
                                (total_colorfulness / len(pixels)) / 255.0 * 100, 1
                            )

                        # Composition analysis
                        aspect = img.width / img.height if img.height > 0 else 1
                        if 0.9 <= aspect <= 1.1:
                            content_info["composition_type"] = "square"
                        elif aspect > 1.5:
                            content_info["composition_type"] = "wide_panorama"
                        elif aspect > 1.2:
                            content_info["composition_type"] = "landscape"
                        elif aspect < 0.67:
                            content_info["composition_type"] = "tall_portrait"
                        elif aspect < 0.8:
                            content_info["composition_type"] = "portrait"
                        else:
                            content_info["composition_type"] = "standard"
                except:
                    pass

                # Calculate overall quality score (0-100)
                try:
                    quality_factors = []

                    # Resolution quality (0-25 points)
                    megapixels = (img.width * img.height) / 1_000_000
                    if megapixels >= 8:
                        quality_factors.append(25)
                    elif megapixels >= 2:
                        quality_factors.append(20)
                    elif megapixels >= 0.5:
                        quality_factors.append(15)
                    else:
                        quality_factors.append(10)

                    # Sharpness quality (0-25 points)
                    if content_info.get("sharpness_score") is not None:
                        sharp = content_info["sharpness_score"]
                        if sharp >= 50:
                            quality_factors.append(25)
                        elif sharp >= 30:
                            quality_factors.append(20)
                        elif sharp >= 15:
                            quality_factors.append(15)
                        else:
                            quality_factors.append(10)
                    else:
                        quality_factors.append(15)  # Default if can't calculate

                    # Color quality (0-25 points)
                    if content_info.get("colorfulness") is not None:
                        color = content_info["colorfulness"]
                        if 20 <= color <= 60:  # Good color range
                            quality_factors.append(25)
                        elif color > 60:
                            quality_factors.append(20)
                        else:
                            quality_factors.append(15)
                    else:
                        quality_factors.append(15)

                    # Technical quality (0-25 points)
                    if content_info.get("exif_available"):
                        quality_factors.append(25)
                    elif content_info.get("file_size_mb", 0) > 1:
                        quality_factors.append(20)
                    else:
                        quality_factors.append(15)

                    content_info["quality_score"] = round(sum(quality_factors), 1)
                except:
                    pass

        except Exception:
            # Not an image or can't be opened
            pass

        return content_info

    def _initialize_csv(self):
        """Initialize CSV file for incremental writing"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        csv_path = self.root_path / f"deepdive_analysis_{timestamp}.csv"
        self._csv_path = csv_path

        # Define CSV columns
        self.csv_fieldnames = [
            "file_path",
            "file_name",
            "directory",
            "depth",
            "file_extension",
            "file_size_bytes",
            "file_size_mb",
            "modified_date",
            "created_date",
            "is_image",
            "has_gallery",
            "gallery_files",
            "image_width",
            "image_height",
            "aspect_ratio",
            "image_mode",
            "image_format",
            "has_transparency",
            "exif_available",
            "camera_make",
            "camera_model",
            "date_taken",
            "orientation",
            "color_space",
            "dominant_colors",
            "brightness",
            "contrast",
            "sharpness_score",
            "colorfulness",
            "saturation",
            "entropy",
            "composition_type",
            "is_portrait",
            "is_landscape",
            "is_square",
            "color_count",
            "visual_complexity",
            "quality_score",
            "is_duplicate",
            "duplicate_group_id",
            "duplicate_count",
            "duplicate_keep",
        ]

        self.csv_file = open(csv_path, "w", newline="", encoding="utf-8")
        self.csv_writer = csv.DictWriter(
            self.csv_file, fieldnames=self.csv_fieldnames, extrasaction="ignore"
        )
        self.csv_writer.writeheader()
        self.csv_file.flush()  # Ensure header is written immediately

        print(f"📝 CSV file initialized: {csv_path}")
        print("   Writing incrementally as batches are processed...")

    def _write_batch_to_csv(self, batch: List[Dict]):
        """Write a batch of file records to CSV"""
        if self.csv_writer and batch:
            for file_record in batch:
                # Ensure all fields are present
                row = {}
                for field in self.csv_fieldnames:
                    row[field] = file_record.get(field, "")
                self.csv_writer.writerow(row)
            self.csv_file.flush()  # Flush after each batch to ensure data is written

    def _scan_directory_structure_with_content(self):
        """Scan directory structure with intelligent content analysis (batch processing)"""
        print("\n📊 Scanning directory structure with content analysis...")
        print(f"   Batch size: {self.batch_size} files per batch")
        if self.max_files:
            print(f"   Max files limit: {self.max_files:,}")

        file_count = 0
        batch_count = 0
        current_batch = []

        for root, dirs, files in os.walk(self.root_path):
            # Skip .git directories
            if ".git" in root:
                continue

            rel_path = os.path.relpath(root, self.root_path)
            if rel_path == ".":
                dir_name = "ROOT"
                depth = 0
            else:
                dir_name = rel_path
                depth = len(Path(rel_path).parts)

            self.stats["total_directories"] += 1
            self.stats["depth_analysis"]["depths"].append(depth)
            self.stats["depth_analysis"]["depth_distribution"][depth] += 1
            self.stats["depth_analysis"]["depth_by_directory"][dir_name] = depth

            if depth > self.stats["depth_analysis"]["max_depth"]:
                self.stats["depth_analysis"]["max_depth"] = depth

            dir_info = {
                "path": rel_path,
                "depth": depth,
                "file_count": len(files),
                "subdir_count": len(dirs),
                "file_types": Counter(),
                "total_size": 0,
                "has_gallery": False,
                "gallery_files": [],
            }

            for file in files:
                file_count += 1
                self.stats["total_files"] += 1
                file_path = Path(root) / file
                full_path = file_path

                try:
                    file_stat = os.stat(full_path)
                    file_size = file_stat.st_size
                    dir_info["total_size"] += file_size
                    self.stats["file_sizes"]["total_bytes"] += file_size

                    ext = file_path.suffix.lower()
                    rel_file_path = (
                        os.path.join(rel_path, file) if rel_path != "." else file
                    )

                    # Calculate file depth (directory depth + 1 for the file)
                    file_depth = depth

                    if ext:
                        dir_info["file_types"][ext] += 1
                        self.stats["file_types"][ext] += 1
                        self.stats["file_sizes"]["by_type"][ext] += file_size

                    # Check for gallery indicators
                    if file in self.gallery_indicators:
                        dir_info["has_gallery"] = True
                        dir_info["gallery_files"].append(file)

                    # Get file metadata
                    mtime = file_stat.st_mtime
                    ctime = file_stat.st_ctime

                    # Initialize file data record
                    file_record = {
                        "file_path": rel_file_path,
                        "full_path": str(full_path),
                        "file_name": file,
                        "directory": rel_path if rel_path != "." else "ROOT",
                        "depth": file_depth,
                        "file_extension": ext or "(no ext)",
                        "file_size_bytes": file_size,
                        "file_size_mb": round(file_size / (1024 * 1024), 2),
                        "modified_date": datetime.fromtimestamp(mtime).isoformat(),
                        "created_date": datetime.fromtimestamp(ctime).isoformat(),
                        "is_image": ext in self.image_extensions,
                        "has_gallery": dir_info["has_gallery"],
                        "gallery_files": (
                            ", ".join(dir_info["gallery_files"])
                            if dir_info["gallery_files"]
                            else ""
                        ),
                    }

                    # Advanced intelligent content analysis for images
                    if ext in self.image_extensions:
                        content_info = self._analyze_image_content(full_path)
                        file_record.update(
                            {
                                "image_width": content_info.get("width"),
                                "image_height": content_info.get("height"),
                                "aspect_ratio": content_info.get("aspect_ratio"),
                                "image_mode": content_info.get("mode"),
                                "image_format": content_info.get("format"),
                                "has_transparency": content_info.get(
                                    "has_transparency"
                                ),
                                "exif_available": content_info.get("exif_available"),
                                "camera_make": content_info.get("camera_make"),
                                "camera_model": content_info.get("camera_model"),
                                "date_taken": content_info.get("date_taken"),
                                "orientation": content_info.get("orientation"),
                                "color_space": content_info.get("color_space"),
                                "dominant_colors": ", ".join(
                                    content_info.get("dominant_colors") or []
                                ),
                                "brightness": content_info.get("brightness"),
                                "contrast": content_info.get("contrast"),
                                # Advanced analysis fields
                                "sharpness_score": content_info.get("sharpness_score"),
                                "colorfulness": content_info.get("colorfulness"),
                                "saturation": content_info.get("saturation"),
                                "entropy": content_info.get("entropy"),
                                "composition_type": content_info.get(
                                    "composition_type"
                                ),
                                "is_portrait": content_info.get("is_portrait"),
                                "is_landscape": content_info.get("is_landscape"),
                                "is_square": content_info.get("is_square"),
                                "color_count": content_info.get("color_count"),
                                "visual_complexity": content_info.get(
                                    "visual_complexity"
                                ),
                                "quality_score": content_info.get("quality_score"),
                            }
                        )
                    else:
                        # Non-image files
                        for key in [
                            "image_width",
                            "image_height",
                            "aspect_ratio",
                            "image_mode",
                            "image_format",
                            "has_transparency",
                            "exif_available",
                            "camera_make",
                            "camera_model",
                            "date_taken",
                            "orientation",
                            "color_space",
                            "dominant_colors",
                            "brightness",
                            "contrast",
                            "sharpness_score",
                            "colorfulness",
                            "saturation",
                            "entropy",
                            "composition_type",
                            "is_portrait",
                            "is_landscape",
                            "is_square",
                            "color_count",
                            "visual_complexity",
                            "quality_score",
                        ]:
                            file_record[key] = None

                    # Add duplicate status (will be updated later)
                    file_record["is_duplicate"] = False
                    file_record["duplicate_group_id"] = None
                    file_record["duplicate_count"] = 0
                    file_record["duplicate_keep"] = None

                    current_batch.append(file_record)

                    # Process batch when it reaches batch_size
                    if len(current_batch) >= self.batch_size:
                        self.file_data.extend(current_batch)
                        # Write batch to CSV incrementally
                        self._write_batch_to_csv(current_batch)
                        batch_count += 1
                        print(
                            f"   Processed batch {batch_count} ({len(self.file_data):,} files total, CSV updated)...",
                            end="\r",
                        )
                        current_batch = []

                        # Check max_files limit after batch processing
                        if self.max_files and len(self.file_data) >= self.max_files:
                            print(
                                f"\n   ⚠️  Reached max files limit ({self.max_files:,})"
                            )
                            break

                except (OSError, PermissionError):
                    pass

            # Break outer loop if max_files reached
            if self.max_files and len(self.file_data) >= self.max_files:
                break

            if dir_info["file_count"] > 0 or dir_info["subdir_count"] > 0:
                self.stats["directories"][dir_name] = dir_info

        # Process remaining files in batch (respecting max_files limit)
        if current_batch:
            if self.max_files:
                remaining = self.max_files - len(self.file_data)
                if remaining > 0:
                    remaining_batch = current_batch[:remaining]
                    self.file_data.extend(remaining_batch)
                    # Write remaining batch to CSV
                    self._write_batch_to_csv(remaining_batch)
                    if len(current_batch) > remaining:
                        print(
                            f"\n   ⚠️  Stopped at max files limit ({self.max_files:,})"
                        )
                else:
                    print(f"\n   ⚠️  Already at max files limit ({self.max_files:,})")
            else:
                self.file_data.extend(current_batch)
                # Write remaining batch to CSV
                self._write_batch_to_csv(current_batch)
            batch_count += 1

        print(
            f"\n   ✅ Scanned {len(self.file_data):,} files in {batch_count} batch(es)"
        )

    def _compute_file_hash(self, file_path, chunk_size=8192):
        """Compute MD5 hash of file in chunks"""
        try:
            hash_md5 = hashlib.md5()
            with open(file_path, "rb") as f:
                while chunk := f.read(chunk_size):
                    hash_md5.update(chunk)
            return hash_md5.hexdigest()
        except (OSError, PermissionError, MemoryError):
            return None

    def _detect_duplicates(self):
        """Detect duplicate files and update file records (batch processing)"""
        print("\n🔍 Detecting duplicates (batch processing)...")

        # Group files by size first
        size_groups = defaultdict(list)
        for file_record in self.file_data:
            size = file_record["file_size_bytes"]
            if size > 0:
                size_groups[size].append(file_record)

        potential_dups = {
            size: files for size, files in size_groups.items() if len(files) > 1
        }
        print(f"   Found {len(potential_dups)} size groups with potential duplicates")

        # Hash files with same size in batches
        hashed_files = {}
        total_to_hash = sum(len(files) for files in potential_dups.values())
        processed = 0
        batch_num = 0

        print(
            f"   Computing hashes for {total_to_hash} potential duplicates (batch size: {self.batch_size})..."
        )

        # Process in batches
        all_files_to_hash = []
        for size, files in potential_dups.items():
            all_files_to_hash.extend(files)

        # Process files in batches
        for i in range(0, len(all_files_to_hash), self.batch_size):
            batch = all_files_to_hash[i : i + self.batch_size]
            batch_num += 1

            for file_record in batch:
                try:
                    file_hash = self._compute_file_hash(file_record["full_path"])
                    if file_hash:
                        if file_hash not in hashed_files:
                            hashed_files[file_hash] = []
                        hashed_files[file_hash].append(file_record)
                        processed += 1
                except:
                    pass

            if batch_num % 10 == 0 or i + self.batch_size >= len(all_files_to_hash):
                print(
                    f"      Processed batch {batch_num} ({processed:,}/{total_to_hash:,} files)...",
                    end="\r",
                )

        print(f"\n   Completed hashing {processed:,} files in {batch_num} batch(es)")

        # Identify duplicate groups
        duplicate_groups = []
        group_id = 0

        for file_hash, files in hashed_files.items():
            if len(files) > 1:
                group_id += 1
                files.sort(key=lambda x: (len(x["file_path"]), x["file_path"]))

                duplicate_size = sum(f["file_size_bytes"] for f in files[1:])
                self.stats["duplicates"]["wasted_space"] += duplicate_size

                # Update file records
                for i, file_record in enumerate(files):
                    file_record["is_duplicate"] = True
                    file_record["duplicate_group_id"] = group_id
                    file_record["duplicate_count"] = len(files)
                    file_record["duplicate_keep"] = i == 0  # Keep first file

                duplicate_groups.append(
                    {
                        "group_id": group_id,
                        "file_count": len(files),
                        "size": files[0]["file_size_bytes"],
                        "wasted_space": duplicate_size,
                        "files": [f["file_path"] for f in files],
                        "recommended_keep": files[0]["file_path"],
                    }
                )

        self.stats["duplicates"]["duplicate_groups"] = duplicate_groups
        self.stats["duplicates"]["total_duplicate_files"] = sum(
            g["file_count"] - 1 for g in duplicate_groups
        )

        print(f"   ✅ Found {len(duplicate_groups)} duplicate groups")
        print(
            f"      Total duplicate files: {self.stats['duplicates']['total_duplicate_files']:,}"
        )
        print(
            f"      Wasted space: {self.stats['duplicates']['wasted_space'] / (1024**3):.2f} GB"
        )

    def _analyze_file_types(self):
        """Analyze file type distribution"""
        print("\n📄 Analyzing file types...")
        total = sum(self.stats["file_types"].values())
        print(f"   Total files: {total:,}")

        image_count = sum(
            count
            for ext, count in self.stats["file_types"].items()
            if ext in self.image_extensions
        )
        print(f"   Image files: {image_count:,} ({image_count/total*100:.1f}%)")

    def _analyze_depths(self):
        """Analyze directory depth structure"""
        print("\n📂 Analyzing directory depths...")

        if not self.stats["depth_analysis"]["depths"]:
            return

        depths = self.stats["depth_analysis"]["depths"]
        self.stats["depth_analysis"]["min_depth"] = min(depths)
        self.stats["depth_analysis"]["max_depth"] = max(depths)
        self.stats["depth_analysis"]["avg_depth"] = (
            sum(depths) / len(depths) if depths else 0
        )

        print(f"   Minimum depth: {self.stats['depth_analysis']['min_depth']}")
        print(f"   Maximum depth: {self.stats['depth_analysis']['max_depth']}")
        print(f"   Average depth: {self.stats['depth_analysis']['avg_depth']:.2f}")

        # Analyze file depths
        file_depths = [f["depth"] for f in self.file_data]
        if file_depths:
            print(f"   File depth range: {min(file_depths)} to {max(file_depths)}")
            print(f"   Average file depth: {sum(file_depths) / len(file_depths):.2f}")

    def _analyze_galleries(self):
        """Analyze gallery status"""
        print("\n🖼️  Analyzing gallery status...")

        gallery_dirs = []
        no_gallery_dirs = []

        for dir_name, dir_info in self.stats["directories"].items():
            image_count = sum(
                count
                for ext, count in dir_info["file_types"].items()
                if ext in self.image_extensions
            )

            if image_count > 0:
                gallery_status = {
                    "directory": dir_name,
                    "image_count": image_count,
                    "has_gallery": dir_info["has_gallery"],
                    "gallery_files": dir_info["gallery_files"],
                    "total_files": dir_info["file_count"],
                    "total_size_mb": dir_info["total_size"] / (1024 * 1024),
                }

                self.stats["gallery_status"][dir_name] = gallery_status

                if dir_info["has_gallery"]:
                    gallery_dirs.append(gallery_status)
                else:
                    no_gallery_dirs.append(gallery_status)

        print(f"   Directories with galleries: {len(gallery_dirs)}")
        print(f"   Directories needing galleries: {len(no_gallery_dirs)}")

    def _identify_patterns(self):
        """Identify naming patterns"""
        print("\n🔍 Identifying patterns...")
        # Pattern identification logic here
        pass

    def _calculate_statistics(self):
        """Calculate summary statistics"""
        print("\n📈 Calculating statistics...")

        total_size_gb = self.stats["file_sizes"]["total_bytes"] / (1024**3)
        total_size_mb = self.stats["file_sizes"]["total_bytes"] / (1024**2)

        self.stats["summary"] = {
            "total_files": self.stats["total_files"],
            "total_directories": self.stats["total_directories"],
            "total_size_gb": round(total_size_gb, 2),
            "total_size_mb": round(total_size_mb, 2),
            "unique_file_types": len(self.stats["file_types"]),
            "max_depth": self.stats["depth_analysis"]["max_depth"],
            "avg_depth": round(self.stats["depth_analysis"]["avg_depth"], 2),
        }

        print(f"   Total size: {total_size_gb:.2f} GB ({total_size_mb:.0f} MB)")

    def generate_csv(self, output_file: str = None):
        """Generate comprehensive CSV report with all file data (or return existing incremental CSV)"""
        # If CSV was written incrementally, return that path
        if hasattr(self, "_csv_path") and self._csv_path.exists():
            print(
                f"\n📝 CSV file already exists (written incrementally): {self._csv_path}"
            )
            print(f"   Total records: {len(self.file_data):,}")
            return self._csv_path

        # Otherwise, generate new CSV (fallback for non-incremental mode)
        if output_file is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = self.root_path / f"deepdive_analysis_{timestamp}.csv"
        else:
            output_file = Path(output_file)

        print(f"\n📝 Generating CSV report: {output_file}")

        # Define CSV columns (including advanced analysis fields)
        fieldnames = [
            "file_path",
            "file_name",
            "directory",
            "depth",
            "file_extension",
            "file_size_bytes",
            "file_size_mb",
            "modified_date",
            "created_date",
            "is_image",
            "has_gallery",
            "gallery_files",
            "image_width",
            "image_height",
            "aspect_ratio",
            "image_mode",
            "image_format",
            "has_transparency",
            "exif_available",
            "camera_make",
            "camera_model",
            "date_taken",
            "orientation",
            "color_space",
            "dominant_colors",
            "brightness",
            "contrast",
            "sharpness_score",
            "colorfulness",
            "saturation",
            "entropy",
            "composition_type",
            "is_portrait",
            "is_landscape",
            "is_square",
            "color_count",
            "visual_complexity",
            "quality_score",
            "is_duplicate",
            "duplicate_group_id",
            "duplicate_count",
            "duplicate_keep",
        ]

        # Write CSV file
        with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.DictWriter(
                csvfile, fieldnames=fieldnames, extrasaction="ignore"
            )
            writer.writeheader()

            for file_record in self.file_data:
                # Ensure all fields are present
                row = {}
                for field in fieldnames:
                    row[field] = file_record.get(field, "")
                writer.writerow(row)

        print(f"✅ CSV report saved: {output_file}")
        print(f"   Total records: {len(self.file_data):,}")
        return output_file


def main():
    import argparse

    parser = argparse.ArgumentParser(
        description="Deep Dive Analysis Tool for Pictures Directory"
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=os.getcwd(),
        help="Directory path to analyze (default: current directory)",
    )
    parser.add_argument(
        "--batch-size",
        type=int,
        default=100,
        help="Number of files to process per batch (50-200, default: 100)",
    )
    parser.add_argument(
        "--max-files",
        type=int,
        default=None,
        help="Maximum number of files to process (default: unlimited)",
    )

    args = parser.parse_args()

    # Clamp batch_size between 50-200
    batch_size = max(50, min(200, args.batch_size))

    analyzer = PicturesDeepDive(
        args.path, batch_size=batch_size, max_files=args.max_files
    )
    # Analyze with incremental CSV writing enabled
    stats = analyzer.analyze(incremental_csv=True)

    # CSV is already written incrementally, just get the path
    csv_file = analyzer.generate_csv()

    print("\n" + "=" * 80)
    print("📊 ANALYSIS COMPLETE")
    print("=" * 80)
    print(f"\n📊 CSV Report: {csv_file}")
    print("\n📈 Summary:")
    print(f"   Total Files: {stats['summary']['total_files']:,}")
    print(f"   Total Size: {stats['summary']['total_size_gb']:.2f} GB")
    print(f"   Max Depth: {stats['summary']['max_depth']} levels")
    print(f"   Avg Depth: {stats['summary']['avg_depth']:.2f} levels")
    if stats["duplicates"]["total_duplicate_files"] > 0:
        wasted_gb = stats["duplicates"]["wasted_space"] / (1024**3)
        print(
            f"   Duplicates: {stats['duplicates']['total_duplicate_files']:,} files ({wasted_gb:.2f} GB wasted)"
        )


if __name__ == "__main__":
    main()
