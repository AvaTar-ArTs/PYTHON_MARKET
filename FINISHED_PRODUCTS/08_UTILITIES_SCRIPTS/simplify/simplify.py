"""
Summary of simplify.py

This module is part of the AVATARARTS ecosystem.
For more information about the AVATARARTS project, see the main documentation.
"""

import logging


# Load API keys from ~/.env.d/
from pathlib import Path as PathLib
from dotenv import load_dotenv

env_dir = PathLib.home() / ".env.d"
if env_dir.exists():
    for env_file in env_dir.glob("*.env"):
        load_dotenv(env_file)


logger = logging.getLogger(__name__)


# Constants
CONSTANT_169 = 169
CONSTANT_404 = 404
CONSTANT_944 = 944
CONSTANT_1500 = 1500
CONSTANT_2024 = 2024
CONSTANT_2025 = 2025
CONSTANT_6904 = 6904
CONSTANT_9803 = 9803
CONSTANT_050625 = 50625
CONSTANT_210847 = 210847
CONSTANT_20241013 = 20241013

#!/usr/bin/env python3
"""
Simplify File Organizer - Execution Script
Generated: CONSTANT_2025-10-28 02:24:14
"""

import shutil
from pathlib import Path


def execute_organization():
    """Execute the simplification and organization plan."""
    logger.info("🎯 EXECUTING SIMPLIFICATION & ORGANIZATION")
    logger.info("=" * 60)
    logger.info(
        "SIMPLIFIES filenames by removing junk and keeping only meaningful parts"
    )
    print()

    # Create backup directory
    backup_dir = Path(Path(str(Path.home()) + "/simplify_organizer_backup"))
    backup_dir.mkdir(exist_ok=True)
    logger.info(f"📁 Backup directory: {backup_dir}")

    # Create target directories
    target_dirs = [
        str(Path.home()) + "/Documents/videos",
        str(Path.home()) + "/Documents/markdown",
        str(Path.home()) + "/Documents/images",
        str(Path.home()) + "/Documents/executables",
        str(Path.home()) + "/Documents/archives",
        str(Path.home()) + "/Documents/html",
        str(Path.home()) + "/Documents/json",
        str(Path.home()) + "/Documents/text",
        str(Path.home()) + "/Documents/logs",
        str(Path.home()) + "/Documents/pdf",
        str(Path.home()) + "/Documents/csv",
    ]
    for target_dir in target_dirs:
        Path(target_dir).mkdir(parents=True, exist_ok=True)
        logger.info(f"📁 Created directory: {target_dir}")

    # Python file renames
    python_renames = [
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Quiz22s_1_1 1_from_csv-processor.py"
            ),
            "old_name": "Quiz22s_1_1 1_from_csv-processor.py",
            "new_name": "quiz22s_from.py",
            "reason": "Simplified from 35 to 15 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/auto-stride-tricks.py"
            ),
            "old_name": "auto-stride-tricks.py",
            "new_name": "auto_stride.py",
            "reason": "Simplified from 21 to 14 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/base_from_csv-processor.py"
            ),
            "old_name": "base_from_csv-processor.py",
            "new_name": "base_from.py",
            "reason": "Simplified from 26 to 12 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/analyze-prompt-1.py"
            ),
            "old_name": "analyze-prompt-1.py",
            "new_name": "analyze_prompt.py",
            "reason": "Simplified from 19 to 17 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/archive-file-reader.py"
            ),
            "old_name": "archive-file-reader.py",
            "new_name": "archive.py",
            "reason": "Simplified from 22 to 10 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/download-csv.py"
            ),
            "old_name": "download-csv.py",
            "new_name": "download_csv.py",
            "reason": "General simplification",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/analyze-youtube.py"
            ),
            "old_name": "analyze-youtube.py",
            "new_name": "analyze_youtube.py",
            "reason": "General simplification",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/validate-json-reader.py"
            ),
            "old_name": "validate-json-reader.py",
            "new_name": "validate_json.py",
            "reason": "Simplified from 23 to 16 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/arrayprint_2.py"
            ),
            "old_name": "arrayprint_2.py",
            "new_name": "arrayprint.py",
            "reason": "Simplified from 15 to 13 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram Report Bot2_from_api-development_1.py"
            ),
            "old_name": "Instagram Report Bot2_from_api-development_1.py",
            "new_name": "instagram_report.py",
            "reason": "Simplified from 47 to 19 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/analyze-youtube-reader.py"
            ),
            "old_name": "analyze-youtube-reader.py",
            "new_name": "analyze_youtube.py",
            "reason": "Simplified from 25 to 18 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/analyze-prompt (1) 2_1_2.py"
            ),
            "old_name": "analyze-prompt (1) 2_1_2.py",
            "new_name": "analyze_prompt.py",
            "reason": "Simplified from 27 to 17 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/CONSTANT_169-11.py"
            ),
            "old_name": "CONSTANT_169-11.py",
            "new_name": "CONSTANT_169.py",
            "reason": "Simplified from 9 to 6 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/analyze-file-writer.py"
            ),
            "old_name": "analyze-file-writer.py",
            "new_name": "analyze.py",
            "reason": "Simplified from 22 to 10 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/api_documentation_generator.py"
            ),
            "old_name": "api_documentation_generator.py",
            "new_name": "api.py",
            "reason": "Simplified from 30 to 6 chars",
        },
        {
            "old_path": PosixPath(str(Path.home()) + "/Documents/python/300dpi_1.py"),
            "old_name": "300dpi_1.py",
            "new_name": "300dpi.py",
            "reason": "Simplified from 11 to 9 chars",
        },
        {
            "old_path": PosixPath(str(Path.home()) + "/Documents/python/config.py.py"),
            "old_name": "config.py.py",
            "new_name": "file.py",
            "reason": "Simplified from 12 to 7 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/convert_instagram_from_utilities.py"
            ),
            "old_name": "convert_instagram_from_utilities.py",
            "new_name": "convert_instagram.py",
            "reason": "Simplified from 35 to 20 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/analyze-prompt.py"
            ),
            "old_name": "analyze-prompt.py",
            "new_name": "analyze_prompt.py",
            "reason": "General simplification",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/batch-img_from_image-converter_1.py"
            ),
            "old_name": "batch-img_from_image-converter_1.py",
            "new_name": "batch_img.py",
            "reason": "Simplified from 35 to 12 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/alphabet-html-gall_1.py"
            ),
            "old_name": "alphabet-html-gall_1.py",
            "new_name": "alphabet_gall.py",
            "reason": "Simplified from 23 to 16 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/auto-worker.py"
            ),
            "old_name": "auto-worker.py",
            "new_name": "auto_worker.py",
            "reason": "General simplification",
        },
        {
            "old_path": PosixPath(str(Path.home()) + "/Documents/python/batch-text.py"),
            "old_name": "batch-text.py",
            "new_name": "batch.py",
            "reason": "Simplified from 13 to 8 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/data_test_skew.py"
            ),
            "old_name": "data_test_skew.py",
            "new_name": "skew.py",
            "reason": "Simplified from 17 to 7 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/analyze_text_from_api-development_1.py"
            ),
            "old_name": "analyze_text_from_api-development_1.py",
            "new_name": "analyze_from.py",
            "reason": "Simplified from 38 to 15 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/download-file-util.py"
            ),
            "old_name": "download-file-util.py",
            "new_name": "download.py",
            "reason": "Simplified from 21 to 11 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/YouTube Livestream Botter.py"
            ),
            "old_name": "YouTube Livestream Botter.py",
            "new_name": "youtube_livestream.py",
            "reason": "Simplified from 28 to 21 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/bot_follow_from_video-editor_1.py"
            ),
            "old_name": "bot_follow_from_video-editor_1.py",
            "new_name": "bot_follow.py",
            "reason": "Simplified from 33 to 13 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/analyze-writer.py"
            ),
            "old_name": "analyze-writer.py",
            "new_name": "analyze.py",
            "reason": "Simplified from 17 to 10 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/batch-youtube-writer.py"
            ),
            "old_name": "batch-youtube-writer.py",
            "new_name": "batch_youtube.py",
            "reason": "Simplified from 23 to 16 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/direct_url_helpers_1.py"
            ),
            "old_name": "direct_url_helpers_1.py",
            "new_name": "direct_url.py",
            "reason": "Simplified from 23 to 13 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/bot_delete_from_06_web_scraping_1.py"
            ),
            "old_name": "bot_delete_from_06_web_scraping_1.py",
            "new_name": "bot_delete.py",
            "reason": "Simplified from 36 to 13 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/batch-folder-writer.py"
            ),
            "old_name": "batch-folder-writer.py",
            "new_name": "batch.py",
            "reason": "Simplified from 22 to 8 chars",
        },
        {
            "old_path": PosixPath(str(Path.home()) + "/Documents/python/url-reader.py"),
            "old_name": "url-reader.py",
            "new_name": "url.py",
            "reason": "Simplified from 13 to 6 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/analyze-image-reader.py"
            ),
            "old_name": "analyze-image-reader.py",
            "new_name": "analyze_image.py",
            "reason": "Simplified from 23 to 16 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/data_txt-csv_1.py"
            ),
            "old_name": "data_txt-csv_1.py",
            "new_name": "txt_csv.py",
            "reason": "Simplified from 17 to 10 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/compress-text-reader.py"
            ),
            "old_name": "compress-text-reader.py",
            "new_name": "compress.py",
            "reason": "Simplified from 23 to 11 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/auto-version.py"
            ),
            "old_name": "auto-version.py",
            "new_name": "auto.py",
            "reason": "Simplified from 15 to 7 chars",
        },
        {
            "old_path": PosixPath(str(Path.home()) + "/Documents/python/2.0_1.py"),
            "old_name": "2.0_1.py",
            "new_name": "file.py",
            "reason": "Simplified from 8 to 7 chars",
        },
        {
            "old_path": PosixPath(str(Path.home()) + "/Documents/python/clean-file.py"),
            "old_name": "clean-file.py",
            "new_name": "clean.py",
            "reason": "Simplified from 13 to 8 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/download-image.py"
            ),
            "old_name": "download-image.py",
            "new_name": "download_image.py",
            "reason": "General simplification",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/100sort_from_general-scripts.py"
            ),
            "old_name": "100sort_from_general-scripts.py",
            "new_name": "100sort_from.py",
            "reason": "Simplified from 31 to 15 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/bot_block_1.py"
            ),
            "old_name": "bot_block_1.py",
            "new_name": "bot_block.py",
            "reason": "Simplified from 14 to 12 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/ai_agent_server.py"
            ),
            "old_name": "ai_agent_server.py",
            "new_name": "agent_server.py",
            "reason": "Simplified from 18 to 15 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/bot_support 1_1.py"
            ),
            "old_name": "bot_support 1_1.py",
            "new_name": "bot_support.py",
            "reason": "Simplified from 18 to 14 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/batch-writer.py"
            ),
            "old_name": "batch-writer.py",
            "new_name": "batch.py",
            "reason": "Simplified from 15 to 8 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/direct_send_photo_1.py"
            ),
            "old_name": "direct_send_photo_1.py",
            "new_name": "direct_send.py",
            "reason": "Simplified from 22 to 14 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/50_from_ai-image-generator.py"
            ),
            "old_name": "50_from_ai-image-generator.py",
            "new_name": "from_image.py",
            "reason": "Simplified from 29 to 13 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/TextToSpeech.py"
            ),
            "old_name": "TextToSpeech.py",
            "new_name": "texttospeech.py",
            "reason": "General simplification",
        },
        {
            "old_path": PosixPath(str(Path.home()) + "/Documents/python/file-2.py"),
            "old_name": "file-2.py",
            "new_name": "file.py",
            "reason": "Simplified from 9 to 7 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/download-file.py"
            ),
            "old_name": "download-file.py",
            "new_name": "download.py",
            "reason": "Simplified from 16 to 11 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/archive-file.py"
            ),
            "old_name": "archive-file.py",
            "new_name": "archive.py",
            "reason": "Simplified from 15 to 10 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/convert-instagram.py"
            ),
            "old_name": "convert-instagram.py",
            "new_name": "convert_instagram.py",
            "reason": "General simplification",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/cli.py_02_from_ai-image-generator.py"
            ),
            "old_name": "cli.py_02_from_ai-image-generator.py",
            "new_name": "cli_from.py",
            "reason": "Simplified from 36 to 11 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/analyze-text-reader.py"
            ),
            "old_name": "analyze-text-reader.py",
            "new_name": "analyze.py",
            "reason": "Simplified from 22 to 10 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/analyze-json-writer.py"
            ),
            "old_name": "analyze-json-writer.py",
            "new_name": "analyze_json.py",
            "reason": "Simplified from 22 to 15 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/batch-video.py"
            ),
            "old_name": "batch-video.py",
            "new_name": "batch_video.py",
            "reason": "General simplification",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/collection_from_utilities.py"
            ),
            "old_name": "collection_from_utilities.py",
            "new_name": "collection.py",
            "reason": "Simplified from 28 to 13 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/analyze-text-writer.py"
            ),
            "old_name": "analyze-text-writer.py",
            "new_name": "analyze.py",
            "reason": "Simplified from 22 to 10 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/calculator-mcp.py"
            ),
            "old_name": "calculator-mcp.py",
            "new_name": "calculator_mcp.py",
            "reason": "General simplification",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/convert-json-writer.py"
            ),
            "old_name": "convert-json-writer.py",
            "new_name": "convert_json.py",
            "reason": "Simplified from 22 to 15 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/generate-text.py"
            ),
            "old_name": "generate-text.py",
            "new_name": "generate.py",
            "reason": "Simplified from 16 to 11 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/batch-text-reader.py"
            ),
            "old_name": "batch-text-reader.py",
            "new_name": "batch.py",
            "reason": "Simplified from 20 to 8 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/100sort_3_1 1.py"
            ),
            "old_name": "100sort_3_1 1.py",
            "new_name": "100sort.py",
            "reason": "Simplified from 16 to 10 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/botInstagram_from_ai-text-generator.py"
            ),
            "old_name": "botInstagram_from_ai-text-generator.py",
            "new_name": "botinstagram_from.py",
            "reason": "Simplified from 38 to 20 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/animation_1_from_ai-image-generator.py"
            ),
            "old_name": "animation_1_from_ai-image-generator.py",
            "new_name": "animation_from.py",
            "reason": "Simplified from 38 to 17 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/analyze-csv.py"
            ),
            "old_name": "analyze-csv.py",
            "new_name": "analyze_csv.py",
            "reason": "General simplification",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/content_research_agent.py"
            ),
            "old_name": "content_research_agent.py",
            "new_name": "research_agent.py",
            "reason": "Simplified from 25 to 17 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/extract-instagram-config.py"
            ),
            "old_name": "extract-instagram-config.py",
            "new_name": "extract_instagram.py",
            "reason": "Simplified from 27 to 20 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/basic_follow-unfollow_activity_from_ai-image-generator.py"
            ),
            "old_name": "basic_follow-unfollow_activity_from_ai-image-generator.py",
            "new_name": "basic_follow.py",
            "reason": "Simplified from 57 to 15 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/analyze-csv-reader.py"
            ),
            "old_name": "analyze-csv-reader.py",
            "new_name": "analyze_csv.py",
            "reason": "Simplified from 21 to 14 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/archive-text.py"
            ),
            "old_name": "archive-text.py",
            "new_name": "archive.py",
            "reason": "Simplified from 15 to 10 chars",
        },
        {
            "old_path": PosixPath(str(Path.home()) + "/Documents/python/1.py"),
            "old_name": "1.py",
            "new_name": "file.py",
            "reason": "General simplification",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/analyze-folder.py"
            ),
            "old_name": "analyze-folder.py",
            "new_name": "analyze.py",
            "reason": "Simplified from 17 to 10 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/check_bounding_boxes.py"
            ),
            "old_name": "check_bounding_boxes.py",
            "new_name": "check_bounding.py",
            "reason": "Simplified from 23 to 17 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/SpeechReco_1.py"
            ),
            "old_name": "SpeechReco_1.py",
            "new_name": "speechreco.py",
            "reason": "Simplified from 15 to 13 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/bot_get_1 1.py"
            ),
            "old_name": "bot_get_1 1.py",
            "new_name": "bot_get.py",
            "reason": "Simplified from 14 to 10 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/GenerateTexts_1_2_3.py"
            ),
            "old_name": "GenerateTexts_1_2_3.py",
            "new_name": "generatetexts.py",
            "reason": "Simplified from 22 to 16 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/advanced_miniforge_loader.py"
            ),
            "old_name": "advanced_miniforge_loader.py",
            "new_name": "advanced_miniforge.py",
            "reason": "Simplified from 28 to 21 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/check_bounding_boxes_test.py"
            ),
            "old_name": "check_bounding_boxes_test.py",
            "new_name": "check_bounding.py",
            "reason": "Simplified from 28 to 17 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/conf1_2_3_4_5_6.py"
            ),
            "old_name": "conf1_2_3_4_5_6.py",
            "new_name": "conf1.py",
            "reason": "Simplified from 18 to 8 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/analyze_text_from_bot-automation_1.py"
            ),
            "old_name": "analyze_text_from_bot-automation_1.py",
            "new_name": "analyze_from.py",
            "reason": "Simplified from 37 to 15 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/conf10_from_config.py"
            ),
            "old_name": "conf10_from_config.py",
            "new_name": "conf10.py",
            "reason": "Simplified from 21 to 9 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/egg_link_1_from_api-development.py"
            ),
            "old_name": "egg_link_1_from_api-development.py",
            "new_name": "egg_link.py",
            "reason": "Simplified from 34 to 11 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/compress-youtube-reader.py"
            ),
            "old_name": "compress-youtube-reader.py",
            "new_name": "compress_youtube.py",
            "reason": "Simplified from 26 to 19 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/analyze-folder-reader.py"
            ),
            "old_name": "analyze-folder-reader.py",
            "new_name": "analyze.py",
            "reason": "Simplified from 24 to 10 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/comment_your_feed_from_social-media-automation.py"
            ),
            "old_name": "comment_your_feed_from_social-media-automation.py",
            "new_name": "comment_your.py",
            "reason": "Simplified from 49 to 15 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/bot_cache_1.py"
            ),
            "old_name": "bot_cache_1.py",
            "new_name": "bot_cache.py",
            "reason": "Simplified from 14 to 12 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/analyze-instagram-reader.py"
            ),
            "old_name": "analyze-instagram-reader.py",
            "new_name": "analyze_instagram.py",
            "reason": "Simplified from 27 to 20 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/archive-instagram.py"
            ),
            "old_name": "archive-instagram.py",
            "new_name": "archive_instagram.py",
            "reason": "General simplification",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/create_csv_from_json-leonardo.py"
            ),
            "old_name": "create_csv_from_json-leonardo.py",
            "new_name": "create_csv.py",
            "reason": "Simplified from 32 to 13 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/comment_medias_by_location_from_bot-automation.py"
            ),
            "old_name": "comment_medias_by_location_from_bot-automation.py",
            "new_name": "comment_medias.py",
            "reason": "Simplified from 49 to 17 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/extract-video-reader.py"
            ),
            "old_name": "extract-video-reader.py",
            "new_name": "extract_video.py",
            "reason": "Simplified from 23 to 16 chars",
        },
        {
            "old_path": PosixPath(str(Path.home()) + "/Documents/python/database_1.py"),
            "old_name": "database_1.py",
            "new_name": "database.py",
            "reason": "Simplified from 13 to 11 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/dupes_from_file-organizer_1_2.py"
            ),
            "old_name": "dupes_from_file-organizer_1_2.py",
            "new_name": "dupes_from.py",
            "reason": "Simplified from 32 to 13 chars; Removed 'from' suffix",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/fix_timestamped_files.py"
            ),
            "old_name": "fix_timestamped_files.py",
            "new_name": "fix_timestamped.py",
            "reason": "Simplified from 24 to 18 chars",
        },
        {
            "old_path": PosixPath(str(Path.home()) + "/Documents/python/dalle-html.py"),
            "old_name": "dalle-html.py",
            "new_name": "dalle.py",
            "reason": "Simplified from 13 to 8 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/archive-image.py"
            ),
            "old_name": "archive-image.py",
            "new_name": "archive_image.py",
            "reason": "General simplification",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/merge_backup/analyze-prompt-1.py"
            ),
            "old_name": "analyze-prompt-1.py",
            "new_name": "analyze_prompt.py",
            "reason": "Simplified from 19 to 17 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/merge_backup/analyze-prompt.py"
            ),
            "old_name": "analyze-prompt.py",
            "new_name": "analyze_prompt.py",
            "reason": "General simplification",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/rename/ocr_gpt_renamer.py"
            ),
            "old_name": "ocr_gpt_renamer.py",
            "new_name": "ocr_gpt.py",
            "reason": "Simplified from 18 to 10 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/rename/nanobanana_prompt_analyzer.py"
            ),
            "old_name": "nanobanana_prompt_analyzer.py",
            "new_name": "nanobanana_prompt.py",
            "reason": "Simplified from 29 to 20 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/rename/deep_content_renamer.py"
            ),
            "old_name": "deep_content_renamer.py",
            "new_name": "deep_renamer.py",
            "reason": "Simplified from 23 to 15 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/rename/run_simple_renamer.py"
            ),
            "old_name": "run_simple_renamer.py",
            "new_name": "run_simple.py",
            "reason": "Simplified from 21 to 13 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/rename/content_aware_renamer.py"
            ),
            "old_name": "content_aware_renamer.py",
            "new_name": "aware_renamer.py",
            "reason": "Simplified from 24 to 16 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/rename/run_advanced_cleanup.py"
            ),
            "old_name": "run_advanced_cleanup.py",
            "new_name": "run_advanced.py",
            "reason": "Simplified from 23 to 15 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/rename/advanced_cleanup_renamer.py"
            ),
            "old_name": "advanced_cleanup_renamer.py",
            "new_name": "advanced_cleanup.py",
            "reason": "Simplified from 27 to 19 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/rename/intelligent_file_merger.py"
            ),
            "old_name": "intelligent_file_merger.py",
            "new_name": "intelligent_merger.py",
            "reason": "Simplified from 26 to 21 chars",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/rename/simple_python_renamer.py"
            ),
            "old_name": "simple_python_renamer.py",
            "new_name": "simple_python.py",
            "reason": "Simplified from 24 to 16 chars",
        },
    ]
    logger.info(f"\n🐍 Simplifying {len(python_renames)} Python files...")

    for i, rename in enumerate(python_renames, 1):
        old_path = rename["old_path"]
        new_path = old_path.parent / rename["new_name"]

        logger.info(
            f"   {i}/{len(python_renames)}: {rename['old_name']} → {rename['new_name']}"
        )
        logger.info(f"     Reason: {rename['reason']}")

        try:
            # Create backup
            backup_path = backup_dir / rename["old_name"]
            shutil.copy2(old_path, backup_path)

            # Rename file
            old_path.rename(new_path)
            logger.info("     ✅ Success")
        except Exception as e:
            logger.info(f"     ❌ Error: {e}")

    # File moves
    file_moves = [
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/OLLAMA_QUICKSTART.md"
            ),
            "old_name": "OLLAMA_QUICKSTART.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/ollama_quickstart.md"
            ),
            "new_name": "ollama_quickstart.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/CODEBASE_ANALYSIS.html"
            ),
            "old_name": "CODEBASE_ANALYSIS.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/codebase_analysis.html"
            ),
            "new_name": "codebase_analysis.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/INTELLIGENT_DUPLICATE_MERGING_REPORT.md"
            ),
            "old_name": "INTELLIGENT_DUPLICATE_MERGING_REPORT.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/intelligent.md"
            ),
            "new_name": "intelligent.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/improved_organization_mapping.csv"
            ),
            "old_name": "improved_organization_mapping.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/improved.csv"),
            "new_name": "improved.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/miniforge_environment_report.json"
            ),
            "old_name": "miniforge_environment_report.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/miniforge.json"),
            "new_name": "miniforge.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/CODEBASE_ANALYSIS.md"
            ),
            "old_name": "CODEBASE_ANALYSIS.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/codebase_analysis.md"
            ),
            "new_name": "codebase_analysis.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/PROJECT_PROGRESS_SUMMARY.md"
            ),
            "old_name": "PROJECT_PROGRESS_SUMMARY.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/project_progress.md"
            ),
            "new_name": "project_progress.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/ENVIRONMENT_TOOLS_ORGANIZATION.md"
            ),
            "old_name": "ENVIRONMENT_TOOLS_ORGANIZATION.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/environment_tools.md"
            ),
            "new_name": "environment_tools.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/intelligent_organization_mapping.csv"
            ),
            "old_name": "intelligent_organization_mapping.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/intelligent.csv"),
            "new_name": "intelligent.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/comprehensive_report.md"
            ),
            "old_name": "comprehensive_report.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/comprehensive_report.md"
            ),
            "new_name": "comprehensive_report.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/canva_processing.log"
            ),
            "old_name": "canva_processing.log",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/logs/canva_processing.log"
            ),
            "new_name": "canva_processing.log",
            "extension": ".log",
            "reason": "Move .log file to logs directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/README_ADVANCED_SYSTEM.md"
            ),
            "old_name": "README_ADVANCED_SYSTEM.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/readme_advanced.md"
            ),
            "new_name": "readme_advanced.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/CONSOLIDATION_GUIDE.md"
            ),
            "old_name": "CONSOLIDATION_GUIDE.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/consolidation_guide.md"
            ),
            "new_name": "consolidation_guide.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/README_ADVANCED_INTELLIGENCE.md"
            ),
            "old_name": "README_ADVANCED_INTELLIGENCE.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/readme_advanced.md"
            ),
            "new_name": "readme_advanced.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/filename_recovery_log.json"
            ),
            "old_name": "filename_recovery_log.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/filename_recovery.json"
            ),
            "new_name": "filename_recovery.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(str(Path.home()) + "/Documents/python/README.md"),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/detailed_organization_analysis.csv"
            ),
            "old_name": "detailed_organization_analysis.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/detailed.csv"),
            "new_name": "detailed.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/README_ADVANCED_INTEGRATION.md"
            ),
            "old_name": "README_ADVANCED_INTEGRATION.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/readme_advanced.md"
            ),
            "new_name": "readme_advanced.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/timestamped_files_cleanup_report.md"
            ),
            "old_name": "timestamped_files_cleanup_report.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/timestamped_files.md"
            ),
            "new_name": "timestamped_files.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/ADVANCED_INTELLIGENCE_SUMMARY.md"
            ),
            "old_name": "ADVANCED_INTELLIGENCE_SUMMARY.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/advanced.md"),
            "new_name": "advanced.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(str(Path.home()) + "/Documents/python/fixer.txt"),
            "old_name": "fixer.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/fixer.txt"),
            "new_name": "fixer.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/AutomatedPythonScriptClassificationSystem.html"
            ),
            "old_name": "AutomatedPythonScriptClassificationSystem.html",
            "new_path": PosixPath(
                str(Path.home())
                + "/Documents/html/automatedpythonscriptclassificationsystem.html"
            ),
            "new_name": "automatedpythonscriptclassificationsystem.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/miniforge_environment_report_1.json"
            ),
            "old_name": "miniforge_environment_report_1.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/miniforge.json"),
            "new_name": "miniforge.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/PYTHON_ENVIRONMENT_CLEANUP_SUMMARY.md"
            ),
            "old_name": "PYTHON_ENVIRONMENT_CLEANUP_SUMMARY.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/python_environment.md"
            ),
            "new_name": "python_environment.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/ANALYSIS_GUIDE.md"
            ),
            "old_name": "ANALYSIS_GUIDE.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/analysis_guide.md"
            ),
            "new_name": "analysis_guide.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/INTELLIGENT_ORGANIZATION_STRATEGY.md"
            ),
            "old_name": "INTELLIGENT_ORGANIZATION_STRATEGY.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/intelligent.md"
            ),
            "new_name": "intelligent.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/ADVANCED_MINIFORGE_LOADER_SUMMARY.md"
            ),
            "old_name": "ADVANCED_MINIFORGE_LOADER_SUMMARY.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/advanced_miniforge.md"
            ),
            "new_name": "advanced_miniforge.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/POD-auto/_0.png"
            ),
            "old_name": "_0.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/file.png"),
            "new_name": "file.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Youtube-Gmail-Account-Generator/chromedriver.exe"
            ),
            "old_name": "chromedriver.exe",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/executables/chromedriver.exe"
            ),
            "new_name": "chromedriver.exe",
            "extension": ".exe",
            "reason": "Move .exe file to executables directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/YouTube-Subscriber-Generator-by-VenomX/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/YouTube-Upload-Bot/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/YouTube-Upload-Bot/.eslintrc.json"
            ),
            "old_name": ".eslintrc.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/eslintrc.json"),
            "new_name": "eslintrc.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/Instagram-Bot/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/configuration_8.html"
            ),
            "old_name": "configuration_8.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/configuration.html"
            ),
            "new_name": "configuration.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_Astria_bbd9637158b142248fe8054cbfc_bfc0e990_1.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_Astria_bbd9637158b142248fe8054cbfc_bfc0e990_1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/astria.html"),
            "new_name": "astria.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_Pollinations_8089f69b4ad24247b295d_05c1071d_1.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_Pollinations_8089f69b4ad24247b295d_05c1071d_1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/pollinations.html"
            ),
            "new_name": "pollinations.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_WowTo_944087bcfc3b4b43b863c04b55b4645f.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_WowTo_944087bcfc3b4b43b863c04b55b4645f.html",
            "new_path": PosixPath(
                str(Path.home())
                + "/Documents/html/wowtobcfc3b4b43b863c04b55b4645f.html"
            ),
            "new_name": "wowtobcfc3b4b43b863c04b55b4645f.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_Roll_Art_Die_c82e3395695c428fa41af_4c9739c3d4.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_Roll_Art_Die_c82e3395695c428fa41af_4c9739c3d4.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/roll_art.html"),
            "new_name": "roll_art.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/documentation/documentation.html"
            ),
            "old_name": "documentation.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/file.html"),
            "new_name": "file.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/configuration_4.html"
            ),
            "old_name": "configuration_4.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/configuration.html"
            ),
            "new_name": "configuration.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_.agents_README.md"
            ),
            "old_name": "documentation_.agents_README.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/agents_readme.md"
            ),
            "new_name": "agents_readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_legacy_categories_documentation_bubble-top.txt"
            ),
            "old_name": "documentation_documentation_legacy_categories_documentation_bubble-top.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/legacy_categories.txt"
            ),
            "new_name": "legacy_categories.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_legacy_categories_documentation_Read_Me_.txt"
            ),
            "old_name": "documentation_documentation_legacy_categories_documentation_Read_Me_.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/legacy_categories.txt"
            ),
            "new_name": "legacy_categories.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_3.html"
            ),
            "old_name": "documentation_3.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/file.html"),
            "new_name": "file.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_cloud-ui_1.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_cloud-ui_1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/cloud.html"),
            "new_name": "cloud.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_Startup_1af8b363fd194dc999decb9fd8_d8590ef0_1.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_Startup_1af8b363fd194dc999decb9fd8_d8590ef0_1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/startup.html"),
            "new_name": "startup.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_BlueWillow_282499eb67174509a365ddb_bac0df7c7a.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_BlueWillow_282499eb67174509a365ddb_bac0df7c7a.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/bluewilloweb67174509a365ddb.html"
            ),
            "new_name": "bluewilloweb67174509a365ddb.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_sania-saleh.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_sania-saleh.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/sania_saleh.html"
            ),
            "new_name": "sania_saleh.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_assets_leagueOfLegends_watermark.png"
            ),
            "old_name": "documentation_documentation_assets_leagueOfLegends_watermark.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/assets.png"),
            "new_name": "assets.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/configuration_5.html"
            ),
            "old_name": "configuration_5.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/configuration.html"
            ),
            "new_name": "configuration.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_assets_emojis_face-screaming-in-fear.png"
            ),
            "old_name": "documentation_documentation_assets_emojis_face-screaming-in-fear.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/assets_emojis.png"
            ),
            "new_name": "assets_emojis.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_assets_emojis_flexed-biceps.png"
            ),
            "old_name": "documentation_documentation_assets_emojis_flexed-biceps.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/assets_emojis.png"
            ),
            "new_name": "assets_emojis.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_output_page_3.html"
            ),
            "old_name": "documentation_documentation_output_page_3.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/page.html"),
            "new_name": "page.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_assets_emojis_collision-symbol.png"
            ),
            "old_name": "documentation_documentation_assets_emojis_collision-symbol.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/assets_emojis.png"
            ),
            "new_name": "assets_emojis.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_Writing_d2072c27a50b44838b9b831feb_1feb1c996b.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_Writing_d2072c27a50b44838b9b831feb_1feb1c996b.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/writing.html"),
            "new_name": "writing.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/configuration_9.html"
            ),
            "old_name": "configuration_9.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/configuration.html"
            ),
            "new_name": "configuration.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_output_page_16.html"
            ),
            "old_name": "documentation_documentation_output_page_16.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/page.html"),
            "new_name": "page.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_assets_emojis_flushed-face.png"
            ),
            "old_name": "documentation_documentation_assets_emojis_flushed-face.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/assets_emojis.png"
            ),
            "new_name": "assets_emojis.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/configuration_2.html"
            ),
            "old_name": "configuration_2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/configuration.html"
            ),
            "new_name": "configuration.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_docs_v3.0-migration-guide.md"
            ),
            "old_name": "documentation_documentation_documentation_docs_v3.0-migration-guide.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/migration_guide.md"
            ),
            "new_name": "migration_guide.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_assets_emojis_clapping-hands-sign.png"
            ),
            "old_name": "documentation_documentation_assets_emojis_clapping-hands-sign.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/assets_emojis.png"
            ),
            "new_name": "assets_emojis.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_project_docs_Docs.html"
            ),
            "old_name": "documentation_documentation_documentation_project_docs_Docs.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/project.html"),
            "new_name": "project.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_assets_leagueOfLegends_game_logo.png"
            ),
            "old_name": "documentation_documentation_assets_leagueOfLegends_game_logo.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/assets.png"),
            "new_name": "assets.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_output_page_11.html"
            ),
            "old_name": "documentation_documentation_output_page_11.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/page.html"),
            "new_name": "page.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_docs_ko_extended-autolinks.md"
            ),
            "old_name": "documentation_documentation_docs_ko_extended-autolinks.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/extended_autolinks.md"
            ),
            "new_name": "extended_autolinks.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_docs_ko_custom-html-renderer.md"
            ),
            "old_name": "documentation_documentation_docs_ko_custom-html-renderer.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/renderer.md"),
            "new_name": "renderer.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/documentation/configuration.html"
            ),
            "old_name": "configuration.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/configuration.html"
            ),
            "new_name": "configuration.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_output_page_4.html"
            ),
            "old_name": "documentation_documentation_output_page_4.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/page.html"),
            "new_name": "page.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_Nijijourney_e0353abd208146c0b15171_a13d8477_1.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_Nijijourney_e0353abd208146c0b15171_a13d8477_1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/nijijourney.html"
            ),
            "new_name": "nijijourney.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_Stylized_e8e019b8a76949cd8db57110f_10f238c118.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_Stylized_e8e019b8a76949cd8db57110f_10f238c118.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/stylized.html"),
            "new_name": "stylized.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_assets_emojis_shocked-face-with-exploding-head.png"
            ),
            "old_name": "documentation_documentation_assets_emojis_shocked-face-with-exploding-head.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/assets_emojis.png"
            ),
            "new_name": "assets_emojis.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_Stable_Diffusion_2e61d0b64d2c44c1a_e0002bbd_1.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_Stable_Diffusion_2e61d0b64d2c44c1a_e0002bbd_1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/stable_diffusion.html"
            ),
            "new_name": "stable_diffusion.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_legacy_categories_documentation_organization_summary.txt"
            ),
            "old_name": "documentation_documentation_legacy_categories_documentation_organization_summary.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/legacy_categories.txt"
            ),
            "new_name": "legacy_categories.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_Creative_Reality_Studio_D-ID_5fac5_055db06d98.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_Creative_Reality_Studio_D-ID_5fac5_055db06d98.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/creative_reality.html"
            ),
            "new_name": "creative_reality.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_output_page_10.html"
            ),
            "old_name": "documentation_documentation_output_page_10.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/page.html"),
            "new_name": "page.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_output_page_9.html"
            ),
            "old_name": "documentation_documentation_output_page_9.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/page.html"),
            "new_name": "page.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_assets_emojis_dizzy-face.png"
            ),
            "old_name": "documentation_documentation_assets_emojis_dizzy-face.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/assets_emojis.png"
            ),
            "new_name": "assets_emojis.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_Fliki_7e0ee2ae57d8435793965d8c993286cf.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_Fliki_7e0ee2ae57d8435793965d8c993286cf.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/fliki.html"),
            "new_name": "fliki.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/configuration_3.html"
            ),
            "old_name": "configuration_3.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/configuration.html"
            ),
            "new_name": "configuration.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_assets_templates_template_yt.txt"
            ),
            "old_name": "documentation_documentation_assets_templates_template_yt.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/assets_templates.txt"
            ),
            "new_name": "assets_templates.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_popup.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_popup.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/popup.html"),
            "new_name": "popup.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_assets_emojis_hundred-points-symbol.png"
            ),
            "old_name": "documentation_documentation_assets_emojis_hundred-points-symbol.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/assets_emojis.png"
            ),
            "new_name": "assets_emojis.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_garrett-tolbert.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_garrett-tolbert.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/garrett_tolbert.html"
            ),
            "new_name": "garrett_tolbert.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_Bright_Eye_ddcb96b5c08c41a5810f1be_e4dc8c5f9e.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_Bright_Eye_ddcb96b5c08c41a5810f1be_e4dc8c5f9e.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/bright_eye.html"),
            "new_name": "bright_eye.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_docs_html_HTML_Cleanup_Styling.html"
            ),
            "old_name": "documentation_documentation_docs_html_HTML_Cleanup_Styling.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/cleanup_styling.html"
            ),
            "new_name": "cleanup_styling.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_Opus_6226ad5368a747bcb3d04ea890c43c34.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_Opus_6226ad5368a747bcb3d04ea890c43c34.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/opus.html"),
            "new_name": "opus.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_assets_templates_template_yt_title.txt"
            ),
            "old_name": "documentation_documentation_assets_templates_template_yt_title.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/assets_templates.txt"
            ),
            "new_name": "assets_templates.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_Imgcreator_37c94c07f4394b0a910e7af_f8677502e8.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_Imgcreator_37c94c07f4394b0a910e7af_f8677502e8.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/imgcreator.html"),
            "new_name": "imgcreator.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_output_page_7.html"
            ),
            "old_name": "documentation_documentation_output_page_7.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/page.html"),
            "new_name": "page.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_docs_html_AvaTarArTs_html_Artistic_Bio_Creation.html"
            ),
            "old_name": "documentation_documentation_docs_html_AvaTarArTs_html_Artistic_Bio_Creation.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/avatararts_artistic.html"
            ),
            "new_name": "avatararts_artistic.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_docs_COMMIT_MESSAGE_CONVENTION.md"
            ),
            "old_name": "documentation_documentation_documentation_docs_COMMIT_MESSAGE_CONVENTION.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/commit_message.md"
            ),
            "new_name": "commit_message.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_docs_ko_custom-block.md"
            ),
            "old_name": "documentation_documentation_docs_ko_custom-block.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/block.md"),
            "new_name": "block.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/configuration_1.html"
            ),
            "old_name": "configuration_1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/configuration.html"
            ),
            "new_name": "configuration.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_docs_ko_viewer.md"
            ),
            "old_name": "documentation_documentation_docs_ko_viewer.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/viewer.md"),
            "new_name": "viewer.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_archives_zip_PythonCourse-USE.zip"
            ),
            "old_name": "documentation_documentation_archives_zip_PythonCourse-USE.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/archives_zip.zip"
            ),
            "new_name": "archives_zip.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_docs_ko_widget.md"
            ),
            "old_name": "documentation_documentation_docs_ko_widget.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/widget.md"),
            "new_name": "widget.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_docs_html_COMPLETE_HTML_COMPARISON.html"
            ),
            "old_name": "documentation_documentation_docs_html_COMPLETE_HTML_COMPARISON.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/complete_comparison.html"
            ),
            "new_name": "complete_comparison.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_docs_ko_README.md"
            ),
            "old_name": "documentation_documentation_docs_ko_README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_Wonder_Dynamics_f96a2524e74f437ea5_f4cb048227.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_Wonder_Dynamics_f96a2524e74f437ea5_f4cb048227.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/wonder_dynamics.html"
            ),
            "new_name": "wonder_dynamics.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/pydoc_diagnostics.html"
            ),
            "old_name": "pydoc_diagnostics.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/diagnostics.html"
            ),
            "new_name": "diagnostics.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_assets_emojis_face-with-tears-of-joy.png"
            ),
            "old_name": "documentation_documentation_assets_emojis_face-with-tears-of-joy.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/assets_emojis.png"
            ),
            "new_name": "assets_emojis.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_docs_ko_i18n.md"
            ),
            "old_name": "documentation_documentation_docs_ko_i18n.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/i18n.md"),
            "new_name": "i18n.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_legacy_categories_documentation_duplicates_report.txt"
            ),
            "old_name": "documentation_documentation_legacy_categories_documentation_duplicates_report.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/legacy_categories.txt"
            ),
            "new_name": "legacy_categories.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_output_page_15.html"
            ),
            "old_name": "documentation_documentation_output_page_15.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/page.html"),
            "new_name": "page.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_archives_zip_a-comic.zip"
            ),
            "old_name": "documentation_documentation_archives_zip_a-comic.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/archives_zip.zip"
            ),
            "new_name": "archives_zip.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_docs_ko_getting-started.md"
            ),
            "old_name": "documentation_documentation_docs_ko_getting-started.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/getting_started.md"
            ),
            "new_name": "getting_started.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_project_docs_index.md"
            ),
            "old_name": "documentation_documentation_documentation_project_docs_index.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/project_index.md"
            ),
            "new_name": "project_index.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/configuration_6.html"
            ),
            "old_name": "configuration_6.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/configuration.html"
            ),
            "new_name": "configuration.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_MarbleFlows_0ef3deaaed314d0eb1ea97_781b6bb652.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_MarbleFlows_0ef3deaaed314d0eb1ea97_781b6bb652.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/marbleflows.html"
            ),
            "new_name": "marbleflows.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/configuration_7.html"
            ),
            "old_name": "configuration_7.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/configuration.html"
            ),
            "new_name": "configuration.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_output_page_18.html"
            ),
            "old_name": "documentation_documentation_output_page_18.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/page.html"),
            "new_name": "page.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_Brandmark_2369b0e993784c3aa3c30e7f_c21557cf_1.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_Brandmark_2369b0e993784c3aa3c30e7f_c21557cf_1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/brandmark.html"),
            "new_name": "brandmark.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_james-mulholland.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_james-mulholland.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/james_mulholland.html"
            ),
            "new_name": "james_mulholland.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_docs_html_Album_HTML_Structure_Update.html"
            ),
            "old_name": "documentation_documentation_docs_html_Album_HTML_Structure_Update.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/album_structure.html"
            ),
            "new_name": "album_structure.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_docs_PULL_REQUEST_TEMPLATE.md"
            ),
            "old_name": "documentation_documentation_documentation_docs_PULL_REQUEST_TEMPLATE.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/pull_request.md"
            ),
            "new_name": "pull_request.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/documentation_documentation_documentation_web_resources_Removing_QuickLook_Plugins_and_Res_uickLook_2.html"
            ),
            "old_name": "documentation_documentation_documentation_web_resources_Removing_QuickLook_Plugins_and_Res_uickLook_2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/removing_quicklook.html"
            ),
            "new_name": "removing_quicklook.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/fdupes/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/llm-course-main/2.json"
            ),
            "old_name": "2.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/file.json"),
            "new_name": "file.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/SpotifyMP3/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/YT-AnalyticsDashboard/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/CONTENT_GENERATION/tag-intro.html"
            ),
            "old_name": "tag-intro.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/tag_intro.html"),
            "new_name": "tag_intro.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/ai-music-seo-strategies-for-enhanced-visibility 2.md"
            ),
            "old_name": "ai-music-seo-strategies-for-enhanced-visibility 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/music_seo.md"
            ),
            "new_name": "music_seo.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/content_user-profile.md"
            ),
            "old_name": "content_user-profile.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/user_profile.md"
            ),
            "new_name": "user_profile.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/html-template-for-song-discography-design.html"
            ),
            "old_name": "html-template-for-song-discography-design.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/template_for.html"
            ),
            "new_name": "template_for.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/documentation.html"
            ),
            "old_name": "documentation.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/file.html"),
            "new_name": "file.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/lyrics-driven-image-framework-narrative-progression.html"
            ),
            "old_name": "lyrics-driven-image-framework-narrative-progression.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/lyrics_driven.html"
            ),
            "new_name": "lyrics_driven.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/analyzing-space-news-and-sensationalism-trends.md"
            ),
            "old_name": "analyzing-space-news-and-sensationalism-trends.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/analyzing_space.md"
            ),
            "new_name": "analyzing_space.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/leaked-epstein-emails-reveal-deep-connections 2.md"
            ),
            "old_name": "leaked-epstein-emails-reveal-deep-connections 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/leaked_epstein.md"
            ),
            "new_name": "leaked_epstein.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/ai-powered-powerpoint-generator-code.html"
            ),
            "old_name": "ai-powered-powerpoint-generator-code.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/powered_powerpoint.html"
            ),
            "new_name": "powered_powerpoint.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/templates_search.html"
            ),
            "old_name": "templates_search.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/templates_search.html"
            ),
            "new_name": "templates_search.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/best-iphone-document-and-markdown-apps.html"
            ),
            "old_name": "best-iphone-document-and-markdown-apps.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/best_iphone.html"
            ),
            "new_name": "best_iphone.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/Prompt_6_60daad5a46194f17a64dd6c4f6e9689c.html"
            ),
            "old_name": "Prompt_6_60daad5a46194f17a64dd6c4f6e9689c.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/prompt.html"),
            "new_name": "prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/cosmic-balance-tale-visualized-with-sora.md"
            ),
            "old_name": "cosmic-balance-tale-visualized-with-sora.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/cosmic_balance.md"
            ),
            "new_name": "cosmic_balance.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/career-pathways-with-aa-in-gainesville 2.md"
            ),
            "old_name": "career-pathways-with-aa-in-gainesville 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/career_pathways.md"
            ),
            "new_name": "career_pathways.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/dominion-villains.md"
            ),
            "old_name": "dominion-villains.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/dominion_villains.md"
            ),
            "new_name": "dominion_villains.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/Booth_AI_12ce50861a424d6db0028ed20d6294e3.html"
            ),
            "old_name": "Booth_AI_12ce50861a424d6db0028ed20d6294e3.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/booth.html"),
            "new_name": "booth.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/public_images_default-skin.png"
            ),
            "old_name": "public_images_default-skin.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/public_images.png"
            ),
            "new_name": "public_images.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/Duino_Code_Generator_a1a7b7066bc54_2f5816cd27.html"
            ),
            "old_name": "Duino_Code_Generator_a1a7b7066bc54_2f5816cd27.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/duino_code.html"),
            "new_name": "duino_code.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/tiktok-shop-and-chatgpt-integration-guide 2.md"
            ),
            "old_name": "tiktok-shop-and-chatgpt-integration-guide 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/tiktok_shop.md"
            ),
            "new_name": "tiktok_shop.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/exploring-legendary-devil-fruits-in-one-piece.md"
            ),
            "old_name": "exploring-legendary-devil-fruits-in-one-piece.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/exploring_legendary.md"
            ),
            "new_name": "exploring_legendary.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/blake-lively-ryan-reynolds-drama-CONSTANT_2025 2.md"
            ),
            "old_name": "blake-lively-ryan-reynolds-drama-CONSTANT_2025 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/blake_lively.md"
            ),
            "new_name": "blake_lively.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/analyze-https-suno-com-blackpa.html"
            ),
            "old_name": "analyze-https-suno-com-blackpa.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/analyze_https.html"
            ),
            "new_name": "analyze_https.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/property-analysis-CONSTANT_6904-sw-80th-dr-gainesville 2.md"
            ),
            "old_name": "property-analysis-CONSTANT_6904-sw-80th-dr-gainesville 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/property_analysis.md"
            ),
            "new_name": "property_analysis.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/voyager-1-CONSTANT_2025-resilience-and-interstella_-discovery.html"
            ),
            "old_name": "voyager-1-CONSTANT_2025-resilience-and-interstella_-discovery.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/voyager_2025.html"
            ),
            "new_name": "voyager_2025.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/Prompt_6_19accafe43114bf3afb03fccf71a8ba0.html"
            ),
            "old_name": "Prompt_6_19accafe43114bf3afb03fccf71a8ba0.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/prompt.html"),
            "new_name": "prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/father-s-day-product-analysis-and-recommendations.md"
            ),
            "old_name": "father-s-day-product-analysis-and-recommendations.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/father_day.md"
            ),
            "new_name": "father_day.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/documentation_2.html"
            ),
            "old_name": "documentation_2.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/file.html"),
            "new_name": "file.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/archives_zip_ai-comic-factory-main.zip"
            ),
            "old_name": "archives_zip_ai-comic-factory-main.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/archives_zip.zip"
            ),
            "new_name": "archives_zip.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/cyberpunk-dystopia-visual-storytelling-concepts.md"
            ),
            "old_name": "cyberpunk-dystopia-visual-storytelling-concepts.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/cyberpunk_dystopia.md"
            ),
            "new_name": "cyberpunk_dystopia.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/guide-to-fan-control-rules-for-macbook-pro.html"
            ),
            "old_name": "guide-to-fan-control-rules-for-macbook-pro.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/guide_fan.html"),
            "new_name": "guide_fan.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/itchy-isle-unravels-under-frey-s-shadow.md"
            ),
            "old_name": "itchy-isle-unravels-under-frey-s-shadow.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/itchy_isle.md"
            ),
            "new_name": "itchy_isle.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/invideo-ai-text-to-video-creation-explained.md"
            ),
            "old_name": "invideo-ai-text-to-video-creation-explained.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/invideo_video.md"
            ),
            "new_name": "invideo_video.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/ayahuasca-spiritual-awakening-and-global-_al-mission.html"
            ),
            "old_name": "ayahuasca-spiritual-awakening-and-global-_al-mission.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/ayahuasca_spiritual.html"
            ),
            "new_name": "ayahuasca_spiritual.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/research-report-on-CONSTANT_944-n-mckinley-ave 2.md"
            ),
            "old_name": "research-report-on-CONSTANT_944-n-mckinley-ave 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/research_report.md"
            ),
            "new_name": "research_report.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/css-styles-for-photography-website-design.md"
            ),
            "old_name": "css-styles-for-photography-website-design.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/styles_for.md"
            ),
            "new_name": "styles_for.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/traptalk-s-hip-hop-celebrity-scandal-strategy.md"
            ),
            "old_name": "traptalk-s-hip-hop-celebrity-scandal-strategy.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/traptalk_hip.md"
            ),
            "new_name": "traptalk_hip.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/leaked-epstein-emails-reveal-deep-connections.md"
            ),
            "old_name": "leaked-epstein-emails-reveal-deep-connections.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/leaked_epstein.md"
            ),
            "new_name": "leaked_epstein.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/thought-shapes-character-and-destiny 2.md"
            ),
            "old_name": "thought-shapes-character-and-destiny 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/thought_shapes.md"
            ),
            "new_name": "thought_shapes.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/TwitchCompilationCreator_assets_overlay_thumbnail.png"
            ),
            "old_name": "TwitchCompilationCreator_assets_overlay_thumbnail.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/twitchcompilationcreator.png"
            ),
            "new_name": "twitchcompilationcreator.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/archives_zip_TwitchClipGenerator-main.zip"
            ),
            "old_name": "archives_zip_TwitchClipGenerator-main.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/archives_zip.zip"
            ),
            "new_name": "archives_zip.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/cyberpunk-dystopia-visual-storytelling-concepts 2.md"
            ),
            "old_name": "cyberpunk-dystopia-visual-storytelling-concepts 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/cyberpunk_dystopia.md"
            ),
            "new_name": "cyberpunk_dystopia.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/analyzing-space-news-and-sensationalism-trends 2.md"
            ),
            "old_name": "analyzing-space-news-and-sensationalism-trends 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/analyzing_space.md"
            ),
            "new_name": "analyzing_space.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/welcome-to-quantum-forge-labs.html"
            ),
            "old_name": "welcome-to-quantum-forge-labs.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/welcome_quantum.html"
            ),
            "new_name": "welcome_quantum.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/heartbreak-hope-and-memory-design-concept.html"
            ),
            "old_name": "heartbreak-hope-and-memory-design-concept.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/heartbreak_hope.html"
            ),
            "new_name": "heartbreak_hope.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/projects_03_ai_creative_tools_README.md"
            ),
            "old_name": "projects_03_ai_creative_tools_README.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/projects_creative.md"
            ),
            "new_name": "projects_creative.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/archives_zip_llm-course-main.zip"
            ),
            "old_name": "archives_zip_llm-course-main.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/archives_zip.zip"
            ),
            "new_name": "archives_zip.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/research-report-on-CONSTANT_944-n-mckinley-ave.md"
            ),
            "old_name": "research-report-on-CONSTANT_944-n-mckinley-ave.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/research_report.md"
            ),
            "new_name": "research_report.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/legacy_categories_documentation_typography_cover_image.txt"
            ),
            "old_name": "legacy_categories_documentation_typography_cover_image.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/legacy_categories.txt"
            ),
            "new_name": "legacy_categories.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/dominion-villains.html"
            ),
            "old_name": "dominion-villains.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/dominion_villains.html"
            ),
            "new_name": "dominion_villains.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/documentation_legacy_categories_documentation_CONTEXT_FLUID_COMPARISON.md"
            ),
            "old_name": "documentation_legacy_categories_documentation_CONTEXT_FLUID_COMPARISON.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/legacy_categories.md"
            ),
            "new_name": "legacy_categories.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/analyzing-the-wow-signal-s-numerical-properties.md"
            ),
            "old_name": "analyzing-the-wow-signal-s-numerical-properties.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/analyzing_the.md"
            ),
            "new_name": "analyzing_the.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/pydoc_html_deep_content_analyzer.html"
            ),
            "old_name": "pydoc_html_deep_content_analyzer.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/deep.html"),
            "new_name": "deep.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/tesla-musk-downfall-visual-narrative-series.md"
            ),
            "old_name": "tesla-musk-downfall-visual-narrative-series.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/tesla_musk.md"
            ),
            "new_name": "tesla_musk.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/ai-content-creation-blueprint.md"
            ),
            "old_name": "ai-content-creation-blueprint.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/creation_blueprint.md"
            ),
            "new_name": "creation_blueprint.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/dominion-villains 2.md"
            ),
            "old_name": "dominion-villains 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/dominion_villains.md"
            ),
            "new_name": "dominion_villains.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/epstein-emails-trump-connections-political-scandal.html"
            ),
            "old_name": "epstein-emails-trump-connections-political-scandal.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/epstein_emails.html"
            ),
            "new_name": "epstein_emails.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/assisting-with-data-analysis-and-sorting.md"
            ),
            "old_name": "assisting-with-data-analysis-and-sorting.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/assisting_with.md"
            ),
            "new_name": "assisting_with.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/voyager-1-CONSTANT_2025-resilience-and-interstellar-discovery.md"
            ),
            "old_name": "voyager-1-CONSTANT_2025-resilience-and-interstellar-discovery.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/voyager_2025.md"
            ),
            "new_name": "voyager_2025.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/heartbreak-hope-and-memory-design-concept 2.md"
            ),
            "old_name": "heartbreak-hope-and-memory-design-concept 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/heartbreak_hope.md"
            ),
            "new_name": "heartbreak_hope.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/Prompt_9_31d8360133cd4f7389fa02d9dc2bd4bc.html"
            ),
            "old_name": "Prompt_9_31d8360133cd4f7389fa02d9dc2bd4bc.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/prompt.html"),
            "new_name": "prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/cyberpunk-dystopia-visual-storytelling-co_g-concepts.html"
            ),
            "old_name": "cyberpunk-dystopia-visual-storytelling-co_g-concepts.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/cyberpunk_dystopia.html"
            ),
            "new_name": "cyberpunk_dystopia.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/legacy_categories_urls.txt"
            ),
            "old_name": "legacy_categories_urls.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/legacy_categories.txt"
            ),
            "new_name": "legacy_categories.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/feather-fang-song-analysis-assistance.md"
            ),
            "old_name": "feather-fang-song-analysis-assistance.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/feather_fang.md"
            ),
            "new_name": "feather_fang.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/dr-lawrence-adu-psychiatrist-with-global-_bal-impact.html"
            ),
            "old_name": "dr-lawrence-adu-psychiatrist-with-global-_bal-impact.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/lawrence_adu.html"
            ),
            "new_name": "lawrence_adu.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/analysis-of-dr-joseph-rosado-s-medical-practice.md"
            ),
            "old_name": "analysis-of-dr-joseph-rosado-s-medical-practice.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/analysis_joseph.md"
            ),
            "new_name": "analysis_joseph.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/analyzing-space-news-and-sensationalism-trends.html"
            ),
            "old_name": "analyzing-space-news-and-sensationalism-trends.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/analyzing_space.html"
            ),
            "new_name": "analyzing_space.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/lets-research-and-learn-after.md"
            ),
            "old_name": "lets-research-and-learn-after.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/lets_research.md"
            ),
            "new_name": "lets_research.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/thought-shapes-character-and-destiny.html"
            ),
            "old_name": "thought-shapes-character-and-destiny.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/thought_shapes.html"
            ),
            "new_name": "thought_shapes.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/legacy_categories_gemini_share.pdf"
            ),
            "old_name": "legacy_categories_gemini_share.pdf",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/pdf/legacy_categories.pdf"
            ),
            "new_name": "legacy_categories.pdf",
            "extension": ".pdf",
            "reason": "Move .pdf file to pdf directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/creating-dark-themed-avatar-arts-gallery.md"
            ),
            "old_name": "creating-dark-themed-avatar-arts-gallery.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/creating_dark.md"
            ),
            "new_name": "creating_dark.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/research-report-on-CONSTANT_944-n-mckinley-ave.html"
            ),
            "old_name": "research-report-on-CONSTANT_944-n-mckinley-ave.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/research_report.html"
            ),
            "new_name": "research_report.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/guide-to-fan-control-rules-for-macbook-pro 2.md"
            ),
            "old_name": "guide-to-fan-control-rules-for-macbook-pro 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/guide_fan.md"
            ),
            "new_name": "guide_fan.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/Prompt_47_18a7635ad7064caeaf4dad1c61a2a850.html"
            ),
            "old_name": "Prompt_47_18a7635ad7064caeaf4dad1c61a2a850.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/prompt.html"),
            "new_name": "prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/optimizing-redbubble-submission-for-tesla_la-sticker.md"
            ),
            "old_name": "optimizing-redbubble-submission-for-tesla_la-sticker.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/optimizing_redbubble.md"
            ),
            "new_name": "optimizing_redbubble.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/archives_zip_axolotl-main.zip"
            ),
            "old_name": "archives_zip_axolotl-main.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/archives_zip.zip"
            ),
            "new_name": "archives_zip.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/legacy_categories_documentation_image_data.txt"
            ),
            "old_name": "legacy_categories_documentation_image_data.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/legacy_categories.txt"
            ),
            "new_name": "legacy_categories.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/Free-AI-Font-Generator-ec0f2624eb684ce4ae148f6f6d59bd2b.html"
            ),
            "old_name": "Free-AI-Font-Generator-ec0f2624eb684ce4ae148f6f6d59bd2b.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/free_font.html"),
            "new_name": "free_font.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/documentation_Text_to_Speech_5de7f2db505e45ca973726229d4d8e38_1.html"
            ),
            "old_name": "documentation_Text_to_Speech_5de7f2db505e45ca973726229d4d8e38_1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/speech.html"),
            "new_name": "speech.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/analyze-https-suno-com-blackpa 2.md"
            ),
            "old_name": "analyze-https-suno-com-blackpa 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/analyze_https.md"
            ),
            "new_name": "analyze_https.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/blake-lively-ryan-reynolds-drama-CONSTANT_2025.html"
            ),
            "old_name": "blake-lively-ryan-reynolds-drama-CONSTANT_2025.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/blake_lively.html"
            ),
            "new_name": "blake_lively.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/pydoc_html_content_aware_improver.html"
            ),
            "old_name": "pydoc_html_content_aware_improver.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/aware_improver.html"
            ),
            "new_name": "aware_improver.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/tiktok-shop-and-chatgpt-integration-guide.html"
            ),
            "old_name": "tiktok-shop-and-chatgpt-integration-guide.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/tiktok_shop.html"
            ),
            "new_name": "tiktok_shop.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/enhance-clipboard-manager-actions-page-recommendations.md"
            ),
            "old_name": "enhance-clipboard-manager-actions-page-recommendations.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/enhance_clipboard.md"
            ),
            "new_name": "enhance_clipboard.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/analyze-and-format-http-avatar.md"
            ),
            "old_name": "analyze-and-format-http-avatar.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/analyze_and.md"
            ),
            "new_name": "analyze_and.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/thought-shapes-character-and-destiny.md"
            ),
            "old_name": "thought-shapes-character-and-destiny.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/thought_shapes.md"
            ),
            "new_name": "thought_shapes.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/public_images_default-skin.svg"
            ),
            "old_name": "public_images_default-skin.svg",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/public_images.svg"
            ),
            "new_name": "public_images.svg",
            "extension": ".svg",
            "reason": "Move .svg file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/CONSTANT_404.html"
            ),
            "old_name": "CONSTANT_404.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/CONSTANT_404.html"
            ),
            "new_name": "CONSTANT_404.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/career-pathways-with-aa-in-gainesville.html"
            ),
            "old_name": "career-pathways-with-aa-in-gainesville.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/career_pathways.html"
            ),
            "new_name": "career_pathways.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/best-iphone-document-and-markdown-apps 2.md"
            ),
            "old_name": "best-iphone-document-and-markdown-apps 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/best_iphone.md"
            ),
            "new_name": "best_iphone.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/ai-powered-powerpoint-generator-code 2.md"
            ),
            "old_name": "ai-powered-powerpoint-generator-code 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/powered_powerpoint.md"
            ),
            "new_name": "powered_powerpoint.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/heartbreak-hope-and-memory-design-concept.md"
            ),
            "old_name": "heartbreak-hope-and-memory-design-concept.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/heartbreak_hope.md"
            ),
            "new_name": "heartbreak_hope.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/enhancing-seamless-pattern-background-functionality.md"
            ),
            "old_name": "enhancing-seamless-pattern-background-functionality.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/enhancing_seamless.md"
            ),
            "new_name": "enhancing_seamless.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/getting-started-with-ollama-guide 2.md"
            ),
            "old_name": "getting-started-with-ollama-guide 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/getting_started.md"
            ),
            "new_name": "getting_started.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/etsy-bestseller-research.md"
            ),
            "old_name": "etsy-bestseller-research.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/etsy_bestseller.md"
            ),
            "new_name": "etsy_bestseller.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/leaked-epstein-emails-reveal-deep-connections.html"
            ),
            "old_name": "leaked-epstein-emails-reveal-deep-connections.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/leaked_epstein.html"
            ),
            "new_name": "leaked_epstein.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/analyzing-song-structure-and-composition-_ion-basics.html"
            ),
            "old_name": "analyzing-song-structure-and-composition-_ion-basics.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/analyzing_song.html"
            ),
            "new_name": "analyzing_song.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/Prompt_11_d596c4f2ea1841429641dcccace0f9e5.html"
            ),
            "old_name": "Prompt_11_d596c4f2ea1841429641dcccace0f9e5.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/prompt.html"),
            "new_name": "prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/tiktok-shop-and-chatgpt-integration-guide.md"
            ),
            "old_name": "tiktok-shop-and-chatgpt-integration-guide.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/tiktok_shop.md"
            ),
            "new_name": "tiktok_shop.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/ai-powered-powerpoint-generator-code.md"
            ),
            "old_name": "ai-powered-powerpoint-generator-code.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/powered_powerpoint.md"
            ),
            "new_name": "powered_powerpoint.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/templates_index.html"
            ),
            "old_name": "templates_index.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/templates_index.html"
            ),
            "new_name": "templates_index.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/enhance-clipboard-manager-actions-page-re_mendations.md"
            ),
            "old_name": "enhance-clipboard-manager-actions-page-re_mendations.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/enhance_clipboard.md"
            ),
            "new_name": "enhance_clipboard.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/the-diskutil-repairpermissions-command-has-been-deprecated-and_e-83f0ff23.html"
            ),
            "old_name": "the-diskutil-repairpermissions-command-has-been-deprecated-and_e-83f0ff23.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/the_diskutil.html"
            ),
            "new_name": "the_diskutil.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/html-template-for-song-discography-design 2.md"
            ),
            "old_name": "html-template-for-song-discography-design 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/template_for.md"
            ),
            "new_name": "template_for.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/legacy_categories_TwitchClipGenerator-main_README.md"
            ),
            "old_name": "legacy_categories_TwitchClipGenerator-main_README.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/legacy_categories.md"
            ),
            "new_name": "legacy_categories.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/analysis_results.html"
            ),
            "old_name": "analysis_results.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/analysis_results.html"
            ),
            "new_name": "analysis_results.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/archives_zip_python-chatgpt-export-html.zip"
            ),
            "old_name": "archives_zip_python-chatgpt-export-html.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/archives_zip.zip"
            ),
            "new_name": "archives_zip.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/dr-lawrence-adu-psychiatrist-with-global-impact.md"
            ),
            "old_name": "dr-lawrence-adu-psychiatrist-with-global-impact.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/lawrence_adu.md"
            ),
            "new_name": "lawrence_adu.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/ai-music-seo-strategies-for-enhanced-visibility.html"
            ),
            "old_name": "ai-music-seo-strategies-for-enhanced-visibility.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/music_seo.html"),
            "new_name": "music_seo.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/view-zip-file-contents-without-extracting.md"
            ),
            "old_name": "view-zip-file-contents-without-extracting.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/view_zip.md"),
            "new_name": "view_zip.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/legacy_categories_documentation_Personal-GPT.txt"
            ),
            "old_name": "legacy_categories_documentation_Personal-GPT.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/legacy_categories.txt"
            ),
            "new_name": "legacy_categories.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/disable-macos-gatekeeper-verification-guide.md"
            ),
            "old_name": "disable-macos-gatekeeper-verification-guide.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/disable_macos.md"
            ),
            "new_name": "disable_macos.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/disable-macos-gatekeeper-verification-guide.html"
            ),
            "old_name": "disable-macos-gatekeeper-verification-guide.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/disable_macos.html"
            ),
            "new_name": "disable_macos.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/guide-to-creating-and-optimizing-gifs 2.md"
            ),
            "old_name": "guide-to-creating-and-optimizing-gifs 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/guide_creating.md"
            ),
            "new_name": "guide_creating.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/enhance-clipboard-manager-actions-page-re_mendations.html"
            ),
            "old_name": "enhance-clipboard-manager-actions-page-re_mendations.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/enhance_clipboard.html"
            ),
            "new_name": "enhance_clipboard.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/tesla-trump-trending-topics-CONSTANT_2025 2.md"
            ),
            "old_name": "tesla-trump-trending-topics-CONSTANT_2025 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/tesla_trump.md"
            ),
            "new_name": "tesla_trump.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/career-pathways-with-aa-in-gainesville.md"
            ),
            "old_name": "career-pathways-with-aa-in-gainesville.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/career_pathways.md"
            ),
            "new_name": "career_pathways.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/analyzing-the-wow-signal-s-numerical-prop_properties.html"
            ),
            "old_name": "analyzing-the-wow-signal-s-numerical-prop_properties.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/analyzing_the.html"
            ),
            "new_name": "analyzing_the.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/view-zip-file-contents-without-extracting 2.md"
            ),
            "old_name": "view-zip-file-contents-without-extracting 2.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/view_zip.md"),
            "new_name": "view_zip.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/analyzing-the-wow-signal-s-numerical-properties 2.md"
            ),
            "old_name": "analyzing-the-wow-signal-s-numerical-properties 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/analyzing_the.md"
            ),
            "new_name": "analyzing_the.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/documentation_legacy_categories_documentation_CONTEXT_FLUID_IMPLEMENTATION.md"
            ),
            "old_name": "documentation_legacy_categories_documentation_CONTEXT_FLUID_IMPLEMENTATION.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/legacy_categories.md"
            ),
            "new_name": "legacy_categories.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/exploring-legendary-devil-fruits-in-one-piece 2.md"
            ),
            "old_name": "exploring-legendary-devil-fruits-in-one-piece 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/exploring_legendary.md"
            ),
            "new_name": "exploring_legendary.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/this-is-one-of-the-csvbs.md"
            ),
            "old_name": "this-is-one-of-the-csvbs.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/this_one.md"),
            "new_name": "this_one.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/traptalk-s-hip-hop-celebrity-scandal-strategy 2.md"
            ),
            "old_name": "traptalk-s-hip-hop-celebrity-scandal-strategy 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/traptalk_hip.md"
            ),
            "new_name": "traptalk_hip.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/ayahuasca-spiritual-awakening-and-global-mission 2.md"
            ),
            "old_name": "ayahuasca-spiritual-awakening-and-global-mission 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/ayahuasca_spiritual.md"
            ),
            "new_name": "ayahuasca_spiritual.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/templates_archive.html"
            ),
            "old_name": "templates_archive.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/templates_archive.html"
            ),
            "new_name": "templates_archive.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/CONTENT_GENERATION/tag-docs.html"
            ),
            "old_name": "tag-docs.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/tag.html"),
            "new_name": "tag.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/eco-friendly-tote-bag-design-trends.html"
            ),
            "old_name": "eco-friendly-tote-bag-design-trends.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/eco_friendly.html"
            ),
            "new_name": "eco_friendly.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/redbubble-keyword-analysis-for-profitable-niches.md"
            ),
            "old_name": "redbubble-keyword-analysis-for-profitable-niches.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/redbubble_keyword.md"
            ),
            "new_name": "redbubble_keyword.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/public_images_preloader.gif"
            ),
            "old_name": "public_images_preloader.gif",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/public_images.gif"
            ),
            "new_name": "public_images.gif",
            "extension": ".gif",
            "reason": "Move .gif file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/analyze-https-suno-com-blackpa.md"
            ),
            "old_name": "analyze-https-suno-com-blackpa.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/analyze_https.md"
            ),
            "new_name": "analyze_https.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/analyze-and-format-http-avatar 2.md"
            ),
            "old_name": "analyze-and-format-http-avatar 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/analyze_and.md"
            ),
            "new_name": "analyze_and.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/ayahuasca-spiritual-awakening-and-global-mission.md"
            ),
            "old_name": "ayahuasca-spiritual-awakening-and-global-mission.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/ayahuasca_spiritual.md"
            ),
            "new_name": "ayahuasca_spiritual.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/customizing-ai-conversational-styles-for-enhanced-use.md"
            ),
            "old_name": "customizing-ai-conversational-styles-for-enhanced-use.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/customizing.md"
            ),
            "new_name": "customizing.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/voyager-1-CONSTANT_2025-resilience-and-interstella_-discovery.md"
            ),
            "old_name": "voyager-1-CONSTANT_2025-resilience-and-interstella_-discovery.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/voyager_2025.md"
            ),
            "new_name": "voyager_2025.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/CONTENT_GENERATION/output.html"
            ),
            "old_name": "output.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/file.html"),
            "new_name": "file.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/scarletiriscreation-product-sales-analysis-report.md"
            ),
            "old_name": "scarletiriscreation-product-sales-analysis-report.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/scarletiriscreation.md"
            ),
            "new_name": "scarletiriscreation.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/getting-started-with-ollama-guide.md"
            ),
            "old_name": "getting-started-with-ollama-guide.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/getting_started.md"
            ),
            "new_name": "getting_started.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/itchy-isle-unravels-under-frey-s-shadow.html"
            ),
            "old_name": "itchy-isle-unravels-under-frey-s-shadow.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/itchy_isle.html"),
            "new_name": "itchy_isle.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/best-prompt-camera-skurry 2.md"
            ),
            "old_name": "best-prompt-camera-skurry 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/best_prompt.md"
            ),
            "new_name": "best_prompt.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/property-analysis-CONSTANT_6904-sw-80th-dr-gainesville.md"
            ),
            "old_name": "property-analysis-CONSTANT_6904-sw-80th-dr-gainesville.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/property_analysis.md"
            ),
            "new_name": "property_analysis.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/html-template-for-song-discography-design.md"
            ),
            "old_name": "html-template-for-song-discography-design.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/template_for.md"
            ),
            "new_name": "template_for.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/customizing-ai-conversational-styles-for-enhanced-use 2.md"
            ),
            "old_name": "customizing-ai-conversational-styles-for-enhanced-use 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/customizing.md"
            ),
            "new_name": "customizing.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/archives_zip_openai-agents-python-main.zip"
            ),
            "old_name": "archives_zip_openai-agents-python-main.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/archives_zip.zip"
            ),
            "new_name": "archives_zip.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/forrest-fenn-s-treasure-myth-and-adventure 2.md"
            ),
            "old_name": "forrest-fenn-s-treasure-myth-and-adventure 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/forrest_fenn.md"
            ),
            "new_name": "forrest_fenn.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/lets-research-and-learn-after 2.md"
            ),
            "old_name": "lets-research-and-learn-after 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/lets_research.md"
            ),
            "new_name": "lets_research.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/cosmic-balance-tale-visualized-with-sora 2.md"
            ),
            "old_name": "cosmic-balance-tale-visualized-with-sora 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/cosmic_balance.md"
            ),
            "new_name": "cosmic_balance.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/legacy_categories_html-generator_content_catalog.json"
            ),
            "old_name": "legacy_categories_html-generator_content_catalog.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/legacy_categories.json"
            ),
            "new_name": "legacy_categories.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/tesla-musk-downfall-visual-narrative-series 2.md"
            ),
            "old_name": "tesla-musk-downfall-visual-narrative-series 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/tesla_musk.md"
            ),
            "new_name": "tesla_musk.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/ai-content-creation-blueprint 2.md"
            ),
            "old_name": "ai-content-creation-blueprint 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/creation_blueprint.md"
            ),
            "new_name": "creation_blueprint.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/invideo-ai-text-to-video-creation-explained.html"
            ),
            "old_name": "invideo-ai-text-to-video-creation-explained.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/invideo_video.html"
            ),
            "new_name": "invideo_video.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/analysis-of-i-ve-had-it-podcast-channel.md"
            ),
            "old_name": "analysis-of-i-ve-had-it-podcast-channel.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/analysis_had.md"
            ),
            "new_name": "analysis_had.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/tesla-trump-trending-topics-CONSTANT_2025.md"
            ),
            "old_name": "tesla-trump-trending-topics-CONSTANT_2025.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/tesla_trump.md"
            ),
            "new_name": "tesla_trump.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/templates_404.html"
            ),
            "old_name": "templates_404.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/templates.html"),
            "new_name": "templates.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/forrest-fenn-s-treasure-myth-and-adventure.md"
            ),
            "old_name": "forrest-fenn-s-treasure-myth-and-adventure.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/forrest_fenn.md"
            ),
            "new_name": "forrest_fenn.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/guide-to-creating-and-optimizing-gifs.md"
            ),
            "old_name": "guide-to-creating-and-optimizing-gifs.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/guide_creating.md"
            ),
            "new_name": "guide_creating.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/invideo-ai-text-to-video-creation-explained 2.md"
            ),
            "old_name": "invideo-ai-text-to-video-creation-explained 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/invideo_video.md"
            ),
            "new_name": "invideo_video.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/Image_48402f7286294de6a4c77908da9af95f.html"
            ),
            "old_name": "Image_48402f7286294de6a4c77908da9af95f.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/image.html"),
            "new_name": "image.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/CONTENT_GENERATION/search.html"
            ),
            "old_name": "search.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/search.html"),
            "new_name": "search.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/dr-lawrence-adu-psychiatrist-with-global-impact 2.md"
            ),
            "old_name": "dr-lawrence-adu-psychiatrist-with-global-impact 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/lawrence_adu.md"
            ),
            "new_name": "lawrence_adu.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/guide-to-fan-control-rules-for-macbook-pro.md"
            ),
            "old_name": "guide-to-fan-control-rules-for-macbook-pro.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/guide_fan.md"
            ),
            "new_name": "guide_fan.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/best-iphone-document-and-markdown-apps.md"
            ),
            "old_name": "best-iphone-document-and-markdown-apps.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/best_iphone.md"
            ),
            "new_name": "best_iphone.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/legacy_categories_requirements_from_gemini_story_downloader.txt"
            ),
            "old_name": "legacy_categories_requirements_from_gemini_story_downloader.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/legacy_categories.txt"
            ),
            "new_name": "legacy_categories.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/ai-content-creation-blueprint.html"
            ),
            "old_name": "ai-content-creation-blueprint.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/creation_blueprint.html"
            ),
            "new_name": "creation_blueprint.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/tesla-musk-downfall-visual-narrative-series.html"
            ),
            "old_name": "tesla-musk-downfall-visual-narrative-series.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/tesla_musk.html"),
            "new_name": "tesla_musk.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/projects_01_core_ai_analysis_README.md"
            ),
            "old_name": "projects_01_core_ai_analysis_README.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/projects_core.md"
            ),
            "new_name": "projects_core.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/Prompt_17_732a3e6d266b44899b06866e99761018.html"
            ),
            "old_name": "Prompt_17_732a3e6d266b44899b06866e99761018.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/prompt.html"),
            "new_name": "prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/ai-music-seo-strategies-for-enhanced-visibility.md"
            ),
            "old_name": "ai-music-seo-strategies-for-enhanced-visibility.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/music_seo.md"
            ),
            "new_name": "music_seo.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/analysis-of-surname-chaplinski-s-history-and-modern-context.md"
            ),
            "old_name": "analysis-of-surname-chaplinski-s-history-and-modern-context.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/analysis_surname.md"
            ),
            "new_name": "analysis_surname.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/legacy_categories_documentation_ChatGPT_Conversation.txt"
            ),
            "old_name": "legacy_categories_documentation_ChatGPT_Conversation.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/legacy_categories.txt"
            ),
            "new_name": "legacy_categories.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/lets-research-and-learn-after.html"
            ),
            "old_name": "lets-research-and-learn-after.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/lets_research.html"
            ),
            "new_name": "lets_research.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/enhancing-seamless-pattern-background-fun_ctionality.md"
            ),
            "old_name": "enhancing-seamless-pattern-background-fun_ctionality.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/enhancing_seamless.md"
            ),
            "new_name": "enhancing_seamless.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/templates_base.html"
            ),
            "old_name": "templates_base.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/templates_base.html"
            ),
            "new_name": "templates_base.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/archives_zip_LLM-Engineers-Handbook-main.zip"
            ),
            "old_name": "archives_zip_LLM-Engineers-Handbook-main.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/archives_zip.zip"
            ),
            "new_name": "archives_zip.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/forrest-fenn-s-treasure-myth-and-adventure.html"
            ),
            "old_name": "forrest-fenn-s-treasure-myth-and-adventure.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/forrest_fenn.html"
            ),
            "new_name": "forrest_fenn.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/optimizing-redbubble-submission-for-tesla_la-sticker.html"
            ),
            "old_name": "optimizing-redbubble-submission-for-tesla_la-sticker.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/optimizing_redbubble.html"
            ),
            "new_name": "optimizing_redbubble.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/itchy-isle-unravels-under-frey-s-shadow 2.md"
            ),
            "old_name": "itchy-isle-unravels-under-frey-s-shadow 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/itchy_isle.md"
            ),
            "new_name": "itchy_isle.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/best-prompt-camera-skurry.html"
            ),
            "old_name": "best-prompt-camera-skurry.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/best_prompt.html"
            ),
            "new_name": "best_prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/customizing-ai-conversational-styles-for-enhanced-use.html"
            ),
            "old_name": "customizing-ai-conversational-styles-for-enhanced-use.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/customizing.html"
            ),
            "new_name": "customizing.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/Prompt_7_7acc5850687e4eb1b0505882e4ec8b90.html"
            ),
            "old_name": "Prompt_7_7acc5850687e4eb1b0505882e4ec8b90.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/prompt.html"),
            "new_name": "prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/optimizing-redbubble-submission-for-tesla-sticker.md"
            ),
            "old_name": "optimizing-redbubble-submission-for-tesla-sticker.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/optimizing_redbubble.md"
            ),
            "new_name": "optimizing_redbubble.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/best-prompt-camera-skurry.md"
            ),
            "old_name": "best-prompt-camera-skurry.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/best_prompt.md"
            ),
            "new_name": "best_prompt.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/Aragon-Image_Generation_c3901f456cb5436faec1a0d03937c2a5_1.html"
            ),
            "old_name": "Aragon-Image_Generation_c3901f456cb5436faec1a0d03937c2a5_1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/aragon_image.html"
            ),
            "new_name": "aragon_image.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/eco-friendly-tote-bag-design-trends.md"
            ),
            "old_name": "eco-friendly-tote-bag-design-trends.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/eco_friendly.md"
            ),
            "new_name": "eco_friendly.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/pydoc_html_content_aware_analyzer.html"
            ),
            "old_name": "pydoc_html_content_aware_analyzer.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/aware.html"),
            "new_name": "aware.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/narrative-expansion-for-political-docudrama.html"
            ),
            "old_name": "narrative-expansion-for-political-docudrama.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/narrative_expansion.html"
            ),
            "new_name": "narrative_expansion.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/templates_tag.html"
            ),
            "old_name": "templates_tag.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/templates_tag.html"
            ),
            "new_name": "templates_tag.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/analyze-and-format-http-avatar.html"
            ),
            "old_name": "analyze-and-format-http-avatar.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/analyze_and.html"
            ),
            "new_name": "analyze_and.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/eco-friendly-tote-bag-design-trends 2.md"
            ),
            "old_name": "eco-friendly-tote-bag-design-trends 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/eco_friendly.md"
            ),
            "new_name": "eco_friendly.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/traptalk-s-hip-hop-celebrity-scandal-strategy.html"
            ),
            "old_name": "traptalk-s-hip-hop-celebrity-scandal-strategy.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/traptalk_hip.html"
            ),
            "new_name": "traptalk_hip.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/Prompt_31_474abcddbce34eb08a0672a70e461fb0.html"
            ),
            "old_name": "Prompt_31_474abcddbce34eb08a0672a70e461fb0.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/prompt.html"),
            "new_name": "prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/etsy-bestseller-research 2.md"
            ),
            "old_name": "etsy-bestseller-research 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/etsy_bestseller.md"
            ),
            "new_name": "etsy_bestseller.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/tiktok-store-branding-and-etsy-analysis.md"
            ),
            "old_name": "tiktok-store-branding-and-etsy-analysis.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/tiktok_store.md"
            ),
            "new_name": "tiktok_store.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/view-zip-file-contents-without-extracting.html"
            ),
            "old_name": "view-zip-file-contents-without-extracting.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/view_zip.html"),
            "new_name": "view_zip.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/automating-file-management-with-hazel-and-tag.md"
            ),
            "old_name": "automating-file-management-with-hazel-and-tag.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/automating.md"
            ),
            "new_name": "automating.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/tesla-trump-trending-topics-CONSTANT_2025.html"
            ),
            "old_name": "tesla-trump-trending-topics-CONSTANT_2025.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/tesla_trump.html"
            ),
            "new_name": "tesla_trump.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/guide-to-creating-and-optimizing-gifs.html"
            ),
            "old_name": "guide-to-creating-and-optimizing-gifs.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/guide_creating.html"
            ),
            "new_name": "guide_creating.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/blake-lively-ryan-reynolds-drama-CONSTANT_2025.md"
            ),
            "old_name": "blake-lively-ryan-reynolds-drama-CONSTANT_2025.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/blake_lively.md"
            ),
            "new_name": "blake_lively.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/documentation_Text_Generator_Plugin_cc92518c6dcc44039e12ac4676_7603de5d_1.html"
            ),
            "old_name": "documentation_Text_Generator_Plugin_cc92518c6dcc44039e12ac4676_7603de5d_1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/plugin.html"),
            "new_name": "plugin.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/Prompt_19_b7627aed93384cfc83b2f83850dfbf8d.html"
            ),
            "old_name": "Prompt_19_b7627aed93384cfc83b2f83850dfbf8d.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/prompt.html"),
            "new_name": "prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/DB_FeaturedAITools_3bce05e1eb624c489f357292c69a240c.html"
            ),
            "old_name": "DB_FeaturedAITools_3bce05e1eb624c489f357292c69a240c.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/featuredaitools.html"
            ),
            "new_name": "featuredaitools.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/CONTENT_GENERATION/disable-macos-gatekeeper-verification-guide 2.md"
            ),
            "old_name": "disable-macos-gatekeeper-verification-guide 2.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/disable_macos.md"
            ),
            "new_name": "disable_macos.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Drive-image-link-converter/index.html"
            ),
            "old_name": "index.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/index.html"),
            "new_name": "index.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Drive-image-link-converter/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/sora-video-generator/manifest.json"
            ),
            "old_name": "manifest.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/manifest.json"),
            "new_name": "manifest.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/spicetify-themes/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/spicetify-themes/CONTRIBUTING.md"
            ),
            "old_name": "CONTRIBUTING.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/contributing.md"
            ),
            "new_name": "contributing.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/spicetify-themes/manifest.json"
            ),
            "old_name": "manifest.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/manifest.json"),
            "new_name": "manifest.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/spicetify-themes/install.log"
            ),
            "old_name": "install.log",
            "new_path": PosixPath(str(Path.home()) + "/Documents/logs/file.log"),
            "new_name": "file.log",
            "extension": ".log",
            "reason": "Move .log file to logs directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/YouTube-playlists-to-csv-/sample01.html"
            ),
            "old_name": "sample01.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/sample01.html"),
            "new_name": "sample01.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/YouTube-playlists-to-csv-/sample01.csv"
            ),
            "old_name": "sample01.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/sample01.csv"),
            "new_name": "sample01.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Redbubble-Auto-Uploader-stickers/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/LLM-engineer-handbook-main/LLM-engineer-handbook.md"
            ),
            "old_name": "LLM-engineer-handbook.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/llm_engineer.md"
            ),
            "new_name": "llm_engineer.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/suno-analytics/avatar_arts_discography.html"
            ),
            "old_name": "avatar_arts_discography.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/avatar_arts.html"
            ),
            "new_name": "avatar_arts.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/youtube-uploader-main/1requirements.txt"
            ),
            "old_name": "1requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/1requirements.txt"
            ),
            "new_name": "1requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/YouTube-shorts-generator/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/YouTube-shorts-generator/reddit_login_info.txt"
            ),
            "old_name": "reddit_login_info.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/reddit_login.txt"
            ),
            "new_name": "reddit_login.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/YouTube-shorts-generator/client_secrets.json"
            ),
            "old_name": "client_secrets.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/client_secrets.json"
            ),
            "new_name": "client_secrets.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/youtube-gpt-content-maker/prompts.txt"
            ),
            "old_name": "prompts.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/prompts.txt"),
            "new_name": "prompts.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/sora-storyboard/index.html"
            ),
            "old_name": "index.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/index.html"),
            "new_name": "index.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/AUTOMATION_BOTS/YT-Comment-Bot-master.zip"
            ),
            "old_name": "YT-Comment-Bot-master.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/comment_bot.zip"
            ),
            "new_name": "comment_bot.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/videoGenerator/LICENSE.md"
            ),
            "old_name": "LICENSE.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/license.md"),
            "new_name": "license.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/videoGenerator/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/videoGenerator/config.json"
            ),
            "old_name": "config.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/file.json"),
            "new_name": "file.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/videoGenerator/VID_8.mp4"
            ),
            "old_name": "VID_8.mp4",
            "new_path": PosixPath(str(Path.home()) + "/Documents/videos/vid.mp4"),
            "new_name": "vid.mp4",
            "extension": ".mp4",
            "reason": "Move .mp4 file to videos directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/videoGenerator/readme.md"
            ),
            "old_name": "readme.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/imagen/index.html"
            ),
            "old_name": "index.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/index.html"),
            "new_name": "index.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/imagen/metadata.json"
            ),
            "old_name": "metadata.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/metadata.json"),
            "new_name": "metadata.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/imagen/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/YouTUBE-SUBSCRIBE-GENERATOR-MADE-BY-M3/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/YouTUBE-SUBSCRIBE-GENERATOR-MADE-BY-M3/XovLauncher.exe"
            ),
            "old_name": "XovLauncher.exe",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/executables/xovlauncher.exe"
            ),
            "new_name": "xovlauncher.exe",
            "extension": ".exe",
            "reason": "Move .exe file to executables directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/simplegallery-bin/simplegallery.zip"
            ),
            "old_name": "simplegallery.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/simplegallery.zip"
            ),
            "new_name": "simplegallery.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/simplegallery-bin/d80a032d-cd5a-41b3-9c20-9b17b0ae24d1_Export-30e8675e-1fc7-44a0-CONSTANT_9803-bd2dc465361f.zip"
            ),
            "old_name": "d80a032d-cd5a-41b3-9c20-9b17b0ae24d1_Export-30e8675e-1fc7-44a0-CONSTANT_9803-bd2dc465361f.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/d80a032d_cd5a.zip"
            ),
            "new_name": "d80a032d_cd5a.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/simplegallery-bin/simplegallery-MY-TEMPLATE.zip"
            ),
            "old_name": "simplegallery-MY-TEMPLATE.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/simplegallery.zip"
            ),
            "new_name": "simplegallery.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/simplegallery-bin/clothing.html"
            ),
            "old_name": "clothing.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/clothing.html"),
            "new_name": "clothing.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/simplegallery-bin/simplegallery 2.zip"
            ),
            "old_name": "simplegallery 2.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/simplegallery.zip"
            ),
            "new_name": "simplegallery.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/simplegallery-bin/drinkware.html"
            ),
            "old_name": "drinkware.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/drinkware.html"),
            "new_name": "drinkware.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/simplegallery-bin/Untitled 1e736221d8b280e9b5accc8ca919b365 2.html"
            ),
            "old_name": "Untitled 1e736221d8b280e9b5accc8ca919b365 2.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/untitled.html"),
            "new_name": "untitled.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/simplegallery-bin/simplegallery-CONSTANT_2025-proper.zip"
            ),
            "old_name": "simplegallery-CONSTANT_2025-proper.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/simplegallery_2025.zip"
            ),
            "new_name": "simplegallery_2025.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/.claude/settings.local.json"
            ),
            "old_name": "settings.local.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/local.json"),
            "new_name": "local.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/grouped-gallery/grouped_gallery.html"
            ),
            "old_name": "grouped_gallery.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/grouped_gallery.html"
            ),
            "new_name": "grouped_gallery.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/Youtube/pdf.csv"
            ),
            "old_name": "pdf.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/pdf.csv"),
            "new_name": "pdf.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/Youtube/clientsecret.json"
            ),
            "old_name": "clientsecret.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/clientsecret.json"
            ),
            "new_name": "clientsecret.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/Youtube/yt-upload.csv"
            ),
            "old_name": "yt-upload.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/upload.csv"),
            "new_name": "upload.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/clean-organizer/Archive.zip"
            ),
            "old_name": "Archive.zip",
            "new_path": PosixPath(str(Path.home()) + "/Documents/archives/archive.zip"),
            "new_name": "archive.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/clean-organizer/vids.txt"
            ),
            "old_name": "vids.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/vids.txt"),
            "new_name": "vids.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_search_index.json"
            ),
            "old_name": "doc-generator_output_search_index.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/search_index.json"
            ),
            "new_name": "search_index.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/documentation_web_resources_idnadata_1.html"
            ),
            "old_name": "documentation_web_resources_idnadata_1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/idnadata.html"),
            "new_name": "idnadata.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_analysis-of-surname-chaplinski-s-history-and-modern-context.md"
            ),
            "old_name": "doc-generator_output_analysis-of-surname-chaplinski-s-history-and-modern-context.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/analysis_surname.md"
            ),
            "new_name": "analysis_surname.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_tag-profile.html"
            ),
            "old_name": "doc-generator_output_tag-profile.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/tag_profile.html"
            ),
            "new_name": "tag_profile.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/DATA_UTILITIES/documentation.html"
            ),
            "old_name": "documentation.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/file.html"),
            "new_name": "file.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/html-generator_Install_Homebrew_Python3_files_6d391287ac9e74b2cd16e158331d2382.jpeg"
            ),
            "old_name": "html-generator_Install_Homebrew_Python3_files_6d391287ac9e74b2cd16e158331d2382.jpeg",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/homebrew_python3.jpeg"
            ),
            "new_name": "homebrew_python3.jpeg",
            "extension": ".jpeg",
            "reason": "Move .jpeg file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_this-is-one-of-the-csvbs.html"
            ),
            "old_name": "doc-generator_output_this-is-one-of-the-csvbs.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/this_one.html"),
            "new_name": "this_one.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/pydoc_html_utility_functions.html"
            ),
            "old_name": "pydoc_html_utility_functions.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/utility_functions.html"
            ),
            "new_name": "utility_functions.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/api_documentation.json"
            ),
            "old_name": "api_documentation.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/api.json"),
            "new_name": "api.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/docs_html_Batch_Convert_JSON_to_HTML.html"
            ),
            "old_name": "docs_html_Batch_Convert_JSON_to_HTML.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/batch_convert.html"
            ),
            "new_name": "batch_convert.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_feather-fang-song-analysis-assistance.html"
            ),
            "old_name": "doc-generator_output_feather-fang-song-analysis-assistance.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/feather_fang.html"
            ),
            "new_name": "feather_fang.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_father-s-day-product-analysis-and-recommendations.md"
            ),
            "old_name": "doc-generator_output_father-s-day-product-analysis-and-recommendations.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/father_day.md"
            ),
            "new_name": "father_day.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/documentation_web_resources_package_data.html"
            ),
            "old_name": "documentation_web_resources_package_data.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/file.html"),
            "new_name": "file.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_father-s-day-product-analysis-and-recommendations.html"
            ),
            "old_name": "doc-generator_output_father-s-day-product-analysis-and-recommendations.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/father_day.html"),
            "new_name": "father_day.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_tiktok-store-branding-and-etsy-analysis.md"
            ),
            "old_name": "doc-generator_output_tiktok-store-branding-and-etsy-analysis.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/tiktok_store.md"
            ),
            "new_name": "tiktok_store.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_redbubble-keyword-analysis-for-profitable-niches.md"
            ),
            "old_name": "doc-generator_output_redbubble-keyword-analysis-for-profitable-niches.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/redbubble_keyword.md"
            ),
            "new_name": "redbubble_keyword.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/projects_focused_analysis_output_README.md"
            ),
            "old_name": "projects_focused_analysis_output_README.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/projects_focused.md"
            ),
            "new_name": "projects_focused.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/html-generator_blog-versions_package.json"
            ),
            "old_name": "html-generator_blog-versions_package.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/file.json"),
            "new_name": "file.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_scarletiriscreation-product-sales-analysis-report.html"
            ),
            "old_name": "doc-generator_output_scarletiriscreation-product-sales-analysis-report.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/scarletiriscreation.html"
            ),
            "new_name": "scarletiriscreation.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/analysis_results_1.json"
            ),
            "old_name": "analysis_results_1.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/analysis_results.json"
            ),
            "new_name": "analysis_results.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/documentation_SMART_ORGANIZER_GUIDE.md"
            ),
            "old_name": "documentation_SMART_ORGANIZER_GUIDE.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/smart_organizer.md"
            ),
            "new_name": "smart_organizer.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/documentation_documentation_docs_ko_toolbar.md"
            ),
            "old_name": "documentation_documentation_docs_ko_toolbar.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/toolbar.md"),
            "new_name": "toolbar.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/docs_html_Organize_Mark_HTML_Using_TOC.html"
            ),
            "old_name": "docs_html_Organize_Mark_HTML_Using_TOC.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/organize_mark.html"
            ),
            "new_name": "organize_mark.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories_documentation_ULTIMATE_ORGANIZER_GUIDE.md"
            ),
            "old_name": "legacy_categories_documentation_ULTIMATE_ORGANIZER_GUIDE.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/legacy_categories.md"
            ),
            "new_name": "legacy_categories.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_analysis-of-i-ve-had-it-podcast-channel.md"
            ),
            "old_name": "doc-generator_output_analysis-of-i-ve-had-it-podcast-channel.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/analysis_had.md"
            ),
            "new_name": "analysis_had.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_analysis-of-dr-joseph-rosado-s-medical-practice.html"
            ),
            "old_name": "doc-generator_output_analysis-of-dr-joseph-rosado-s-medical-practice.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/analysis_joseph.html"
            ),
            "new_name": "analysis_joseph.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/html-generator_blog-versions_package-lock.json"
            ),
            "old_name": "html-generator_blog-versions_package-lock.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/lock.json"),
            "new_name": "lock.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_analysis-of-dr-joseph-rosado-s-medical-practice.md"
            ),
            "old_name": "doc-generator_output_analysis-of-dr-joseph-rosado-s-medical-practice.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/analysis_joseph.md"
            ),
            "new_name": "analysis_joseph.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/documentation_web_resources_organize_music_library_merged.html"
            ),
            "old_name": "documentation_web_resources_organize_music_library_merged.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/organize_music.html"
            ),
            "new_name": "organize_music.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories_TwitchCompilationCreator_blocklist.json"
            ),
            "old_name": "legacy_categories_TwitchCompilationCreator_blocklist.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/legacy_categories.json"
            ),
            "new_name": "legacy_categories.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_tiktok-store-branding-and-etsy-analysis.html"
            ),
            "old_name": "doc-generator_output_tiktok-store-branding-and-etsy-analysis.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/tiktok_store.html"
            ),
            "new_name": "tiktok_store.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_analysis-of-surname-chaplinski-s-history-and-modern-context.html"
            ),
            "old_name": "doc-generator_output_analysis-of-surname-chaplinski-s-history-and-modern-context.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/analysis_surname.html"
            ),
            "new_name": "analysis_surname.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_feather-fang-song-analysis-assistance.md"
            ),
            "old_name": "doc-generator_output_feather-fang-song-analysis-assistance.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/feather_fang.md"
            ),
            "new_name": "feather_fang.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_this-is-one-of-the-csvbs.md"
            ),
            "old_name": "doc-generator_output_this-is-one-of-the-csvbs.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/this_one.md"),
            "new_name": "this_one.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_redbubble-keyword-analysis-for-profitable-niches.html"
            ),
            "old_name": "doc-generator_output_redbubble-keyword-analysis-for-profitable-niches.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/redbubble_keyword.html"
            ),
            "new_name": "redbubble_keyword.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/documentation_docs_ANALYSIS_SUMMARY_REPORT.md"
            ),
            "old_name": "documentation_docs_ANALYSIS_SUMMARY_REPORT.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/analysis_summary.md"
            ),
            "new_name": "analysis_summary.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/analysis_results.json"
            ),
            "old_name": "analysis_results.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/analysis_results.json"
            ),
            "new_name": "analysis_results.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories_api-development_CsV.html"
            ),
            "old_name": "legacy_categories_api-development_CsV.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/legacy_categories.html"
            ),
            "new_name": "legacy_categories.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/assets_fortnite_metadata_config.json"
            ),
            "old_name": "assets_fortnite_metadata_config.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/assets_fortnite.json"
            ),
            "new_name": "assets_fortnite.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_scarletiriscreation-product-sales-analysis-report.md"
            ),
            "old_name": "doc-generator_output_scarletiriscreation-product-sales-analysis-report.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/scarletiriscreation.md"
            ),
            "new_name": "scarletiriscreation.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_sean-combs-court-case-legal-analysis.html"
            ),
            "old_name": "doc-generator_output_sean-combs-court-case-legal-analysis.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/sean_combs.html"),
            "new_name": "sean_combs.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/analysis_results_2.json"
            ),
            "old_name": "analysis_results_2.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/analysis_results.json"
            ),
            "new_name": "analysis_results.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_assisting-with-data-analysis-and-sorting.html"
            ),
            "old_name": "doc-generator_output_assisting-with-data-analysis-and-sorting.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/assisting_with.html"
            ),
            "new_name": "assisting_with.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/projects_05_data_management_README.md"
            ),
            "old_name": "projects_05_data_management_README.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/projects_management.md"
            ),
            "new_name": "projects_management.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_redbubble-trend-analysis-for-artists.html"
            ),
            "old_name": "doc-generator_output_redbubble-trend-analysis-for-artists.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/redbubble_trend.html"
            ),
            "new_name": "redbubble_trend.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_analysis-of-i-ve-had-it-podcast-channel.html"
            ),
            "old_name": "doc-generator_output_analysis-of-i-ve-had-it-podcast-channel.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/analysis_had.html"
            ),
            "new_name": "analysis_had.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/documentation_web_resources_uts46data_1.html"
            ),
            "old_name": "documentation_web_resources_uts46data_1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/uts46data.html"),
            "new_name": "uts46data.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/documentation_COMPLETE_HOOKS_CONFIG.json"
            ),
            "old_name": "documentation_COMPLETE_HOOKS_CONFIG.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/complete_hooks.json"
            ),
            "new_name": "complete_hooks.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_user-profile.md"
            ),
            "old_name": "doc-generator_output_user-profile.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/user_profile.md"
            ),
            "new_name": "user_profile.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_automating-file-management-with-hazel-and-tag.html"
            ),
            "old_name": "doc-generator_output_automating-file-management-with-hazel-and-tag.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/automating.html"),
            "new_name": "automating.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_user-profile.html"
            ),
            "old_name": "doc-generator_output_user-profile.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/user_profile.html"
            ),
            "new_name": "user_profile.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_assisting-with-data-analysis-and-sorting.md"
            ),
            "old_name": "doc-generator_output_assisting-with-data-analysis-and-sorting.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/assisting_with.md"
            ),
            "new_name": "assisting_with.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/pydoc_html_master_analysis_and_docs.html"
            ),
            "old_name": "pydoc_html_master_analysis_and_docs.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/master_analysis.html"
            ),
            "new_name": "master_analysis.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/doc-generator_output_automating-file-management-with-hazel-and-tag.md"
            ),
            "old_name": "doc-generator_output_automating-file-management-with-hazel-and-tag.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/automating.md"
            ),
            "new_name": "automating.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/.history/clothing053718.html.html"
            ),
            "old_name": "clothing053718.html.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/clothing053718.html"
            ),
            "new_name": "clothing053718.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/.history/clothing050338.html.html"
            ),
            "old_name": "clothing050338.html.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/clothing050338.html"
            ),
            "new_name": "clothing050338.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/.history/clothing053756.html.html"
            ),
            "old_name": "clothing053756.html.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/clothing053756.html"
            ),
            "new_name": "clothing053756.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/.history/clothing053700.html.html"
            ),
            "old_name": "clothing053700.html.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/clothing053700.html"
            ),
            "new_name": "clothing053700.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/.history/clothing053843.html.html"
            ),
            "old_name": "clothing053843.html.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/clothing053843.html"
            ),
            "new_name": "clothing053843.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/.history/clothing054331.html.html"
            ),
            "old_name": "clothing054331.html.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/clothing054331.html"
            ),
            "new_name": "clothing054331.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/.history/myd045103.html.html"
            ),
            "old_name": "myd045103.html.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/myd045103.html"),
            "new_name": "myd045103.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/.history/clothing053927.html.html"
            ),
            "old_name": "clothing053927.html.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/clothing053927.html"
            ),
            "new_name": "clothing053927.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/.history/clothing050316.html.html"
            ),
            "old_name": "clothing050316.html.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/clothing050316.html"
            ),
            "new_name": "clothing050316.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/.history/clothing050328.html.html"
            ),
            "old_name": "clothing050328.html.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/clothing050328.html"
            ),
            "new_name": "clothing050328.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/.history/clothing054319.html.html"
            ),
            "old_name": "clothing054319.html.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/clothing054319.html"
            ),
            "new_name": "clothing054319.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/.history/clothing053737.html.html"
            ),
            "old_name": "clothing053737.html.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/clothing053737.html"
            ),
            "new_name": "clothing053737.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/.history/clothing054321.html.html"
            ),
            "old_name": "clothing054321.html.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/clothing054321.html"
            ),
            "new_name": "clothing054321.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/.history/clothing053824.html.html"
            ),
            "old_name": "clothing053824.html.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/clothing053824.html"
            ),
            "new_name": "clothing053824.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/.history/clothing053746.html.html"
            ),
            "old_name": "clothing053746.html.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/clothing053746.html"
            ),
            "new_name": "clothing053746.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/.history/clothing053728.html.html"
            ),
            "old_name": "clothing053728.html.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/clothing053728.html"
            ),
            "new_name": "clothing053728.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/number/index.html"
            ),
            "old_name": "index.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/index.html"),
            "new_name": "index.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/clean/index2.html"
            ),
            "old_name": "index2.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/index2.html"),
            "new_name": "index2.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/clean/image_data-05-01-17-50.csv"
            ),
            "old_name": "image_data-05-01-17-50.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/image.csv"),
            "new_name": "image.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/clean/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/clean/image_data-05-01-17-34.csv"
            ),
            "old_name": "image_data-05-01-17-34.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/image.csv"),
            "new_name": "image.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/clean/image_data.txt"
            ),
            "old_name": "image_data.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/image.txt"),
            "new_name": "image.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/clean/audio-10-10-04:41.csv"
            ),
            "old_name": "audio-10-10-04:41.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/audio.csv"),
            "new_name": "audio.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/clean/image_data-05-01-17-38.csv"
            ),
            "old_name": "image_data-05-01-17-38.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/image.csv"),
            "new_name": "image.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/youtube-upload/client_secret.json"
            ),
            "old_name": "client_secret.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/client_secret.json"
            ),
            "new_name": "client_secret.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/youtube-upload/videos.csv"
            ),
            "old_name": "videos.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/videos.csv"),
            "new_name": "videos.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/documentation.html"
            ),
            "old_name": "documentation.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/file.html"),
            "new_name": "file.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/doc-generator_output_css-styles-for-photography-website-design.html"
            ),
            "old_name": "doc-generator_output_css-styles-for-photography-website-design.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/styles_for.html"),
            "new_name": "styles_for.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/doc-generator_output_creating-dark-themed-avatar-arts-gallery.html"
            ),
            "old_name": "doc-generator_output_creating-dark-themed-avatar-arts-gallery.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/creating_dark.html"
            ),
            "new_name": "creating_dark.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/documentation_web_resources_landing_podcast_to_video_v2.html"
            ),
            "old_name": "documentation_web_resources_landing_podcast_to_video_v2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/landing_podcast.html"
            ),
            "new_name": "landing_podcast.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/documentation_web_resources_Video_db935c1350e941c6a187fc7947e4d36c.html"
            ),
            "old_name": "documentation_web_resources_Video_db935c1350e941c6a187fc7947e4d36c.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/video.html"),
            "new_name": "video.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/doc-generator_output_css-styles-for-photography-website-design.md"
            ),
            "old_name": "doc-generator_output_css-styles-for-photography-website-design.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/styles_for.md"
            ),
            "new_name": "styles_for.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/examples_gallery_usa_simple_README.md"
            ),
            "old_name": "examples_gallery_usa_simple_README.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/examples_gallery.md"
            ),
            "new_name": "examples_gallery.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/documentation_1.html"
            ),
            "old_name": "documentation_1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/file.html"),
            "new_name": "file.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/documentation_web_resources_Video_Generator_82efea7a941945388e52aca4125fe0b0.html"
            ),
            "old_name": "documentation_web_resources_Video_Generator_82efea7a941945388e52aca4125fe0b0.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/video.html"),
            "new_name": "video.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/projects_05_audio_video_README.md"
            ),
            "old_name": "projects_05_audio_video_README.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/projects_audio.md"
            ),
            "new_name": "projects_audio.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/doc-generator_output_creating-dark-themed-avatar-arts-gallery.md"
            ),
            "old_name": "doc-generator_output_creating-dark-themed-avatar-arts-gallery.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/creating_dark.md"
            ),
            "new_name": "creating_dark.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/legacy_categories_documentation_ShareAE.com_-_Free_Download_AE_Project_-_Videohive_-_Fooage.txt"
            ),
            "old_name": "legacy_categories_documentation_ShareAE.com_-_Free_Download_AE_Project_-_Videohive_-_Fooage.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/legacy_categories.txt"
            ),
            "new_name": "legacy_categories.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Automatic-Video-Generator-for-youtube/output.mp4"
            ),
            "old_name": "output.mp4",
            "new_path": PosixPath(str(Path.home()) + "/Documents/videos/file.mp4"),
            "new_name": "file.mp4",
            "extension": ".mp4",
            "reason": "Move .mp4 file to videos directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/cross-stitch-pattern-maker/index.html"
            ),
            "old_name": "index.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/index.html"),
            "new_name": "index.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/cross-stitch-pattern-maker/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/fiverr-scraping-api/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/fiverr-scraping-api/arequirements.txt"
            ),
            "old_name": "arequirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/arequirements.txt"
            ),
            "new_name": "arequirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/.lh/ai-chat.ms.json"
            ),
            "old_name": "ai-chat.ms.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/chat.json"),
            "new_name": "chat.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/.lh/pydoc.py.json"
            ),
            "old_name": "pydoc.py.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/file.json"),
            "new_name": "file.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Twitch-TikTok-Youtube-Viewbot/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/rename/SIMPLE_RENAMER_GUIDE.md"
            ),
            "old_name": "SIMPLE_RENAMER_GUIDE.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/simple_renamer.md"
            ),
            "new_name": "simple_renamer.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/rename/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/rename/ANALYSIS_SUMMARY.md"
            ),
            "old_name": "ANALYSIS_SUMMARY.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/analysis_summary.md"
            ),
            "new_name": "analysis_summary.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/YoutubeBot/LICENSE.md"
            ),
            "old_name": "LICENSE.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/license.md"),
            "new_name": "license.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/YouTube-Subscriber-Generator-by-VenomX/VenoxLauncher/.rsrc/version.txt"
            ),
            "old_name": "version.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/file.txt"),
            "new_name": "file.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/YouTube-Upload-Bot/src/json/config.json"
            ),
            "old_name": "config.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/file.json"),
            "new_name": "file.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/igbot/CODE_OF_CONDUCT.md"
            ),
            "old_name": "CODE_OF_CONDUCT.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/code_conduct.md"
            ),
            "new_name": "code_conduct.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/Instagram-Bot/fancybox/bower.json"
            ),
            "old_name": "bower.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/bower.json"),
            "new_name": "bower.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/Instagram-Bot/fancybox/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/Instagram-Bot/spidy/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/Instagram-Bot/rsnapshot/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/rsnapshot/CONTRIBUTING.md"
            ),
            "old_name": "CONTRIBUTING.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/contributing.md"
            ),
            "new_name": "contributing.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/rsync-downloader/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/YouTube-Livestream-Botter/proxys.txt"
            ),
            "old_name": "proxys.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/proxys.txt"),
            "new_name": "proxys.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/PrNdOwN/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/HTML-Embed-youtube-videos-on-webpage/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/Backlinker/urlbacklinks.json"
            ),
            "old_name": "urlbacklinks.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/urlbacklinks.json"
            ),
            "new_name": "urlbacklinks.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/tiktok-generator/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/Tiktok-Trending-Data-Scraper/renovate.json"
            ),
            "old_name": "renovate.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/renovate.json"),
            "new_name": "renovate.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/Tiktok-Trending-Data-Scraper/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/YouTube-Bot/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/automated-yt-channel/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/automated-yt-channel/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/007spam-BOT/users.txt"
            ),
            "old_name": "users.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/users.txt"),
            "new_name": "users.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/007spam-BOT/proxy.txt"
            ),
            "old_name": "proxy.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/proxy.txt"),
            "new_name": "proxy.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/SEO-Link-Building-Rank-in-Google-with-EDU-and-GOV-Backlinks/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/FOSS-Voice-Assistant/src/.vscode/settings.json"
            ),
            "old_name": "settings.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/file.json"),
            "new_name": "file.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/igbot/examples/messages.csv"
            ),
            "old_name": "messages.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/messages.csv"),
            "new_name": "messages.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/igbot/.github/PULL_REQUEST_TEMPLATE.md"
            ),
            "old_name": "PULL_REQUEST_TEMPLATE.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/pull_request.md"
            ),
            "new_name": "pull_request.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/igbot/.github/DONATE_BITCOIN.md"
            ),
            "old_name": "DONATE_BITCOIN.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/donate_bitcoin.md"
            ),
            "new_name": "donate_bitcoin.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/igbot/.github/ISSUE_TEMPLATE/feature_request.md"
            ),
            "old_name": "feature_request.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/feature_request.md"
            ),
            "new_name": "feature_request.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/igbot/.github/ISSUE_TEMPLATE/bug_report.md"
            ),
            "old_name": "bug_report.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/bug_report.md"
            ),
            "new_name": "bug_report.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/igbot/.github/ISSUE_TEMPLATE/question-others.md"
            ),
            "old_name": "question-others.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/question_others.md"
            ),
            "new_name": "question_others.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/fancybox/.github/ISSUE_TEMPLATE/bug_report.md"
            ),
            "old_name": "bug_report.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/bug_report.md"
            ),
            "new_name": "bug_report.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/fancybox/.github/ISSUE_TEMPLATE/question.md"
            ),
            "old_name": "question.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/question.md"),
            "new_name": "question.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/spidy/.github/ISSUE_TEMPLATE/custom.md"
            ),
            "old_name": "custom.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/file.md"),
            "new_name": "file.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/rsnapshot/contrib/branchtree.svg"
            ),
            "old_name": "branchtree.svg",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/branchtree.svg"
            ),
            "new_name": "branchtree.svg",
            "extension": ".svg",
            "reason": "Move .svg file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/rsnapshot/utils/rsnapshotdb/README.txt"
            ),
            "old_name": "README.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/readme.txt"),
            "new_name": "readme.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/YouTube-Viewer/extension/spoof_timezone.zip"
            ),
            "old_name": "spoof_timezone.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/spoof_timezone.zip"
            ),
            "new_name": "spoof_timezone.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/YouTube-Viewer/extension/webrtc_control.zip"
            ),
            "old_name": "webrtc_control.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/webrtc_control.zip"
            ),
            "new_name": "webrtc_control.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/YouTube-Viewer/extension/always_active.zip"
            ),
            "old_name": "always_active.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/always_active.zip"
            ),
            "new_name": "always_active.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/YouTube-Viewer/extension/custom_extension/Readme.md"
            ),
            "old_name": "Readme.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/SEO-Link-Building-Rank-in-Google-with-EDU-and-GOV-Backlinks/CODES/2a. Keyword Research Tool.zip"
            ),
            "old_name": "2a. Keyword Research Tool.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/keyword_research.zip"
            ),
            "new_name": "keyword_research.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/SEO-Link-Building-Rank-in-Google-with-EDU-and-GOV-Backlinks/CODES/Keyword Research Tool/Keyword Tool.exe"
            ),
            "old_name": "Keyword Tool.exe",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/executables/keyword.exe"
            ),
            "new_name": "keyword.exe",
            "extension": ".exe",
            "reason": "Move .exe file to executables directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Instagram-Bot/SEO-Link-Building-Rank-in-Google-with-EDU-and-GOV-Backlinks/CODES/Keyword Research Tool/Keyword Tool User Guide.pdf"
            ),
            "old_name": "Keyword Tool User Guide.pdf",
            "new_path": PosixPath(str(Path.home()) + "/Documents/pdf/keyword_user.pdf"),
            "new_name": "keyword_user.pdf",
            "extension": ".pdf",
            "reason": "Move .pdf file to pdf directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/web_resources/api_env_setup.html"
            ),
            "old_name": "api_env_setup.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/api_env.html"),
            "new_name": "api_env.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/web_resources/load-api-key-from-env-788dc49e.html"
            ),
            "old_name": "load-api-key-from-env-788dc49e.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/load_api.html"),
            "new_name": "load_api.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/.vscode/settings.json"
            ),
            "old_name": "settings.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/file.json"),
            "new_name": "file.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/references/legacy_categories/web-scraper/dotenv-npm-version-https-img-shields-io-npm-v-dotenv-svg-style-flat-square-https-www-npmjs-com-package-dotenv-05fe7da9.html"
            ),
            "old_name": "dotenv-npm-version-https-img-shields-io-npm-v-dotenv-svg-style-flat-square-https-www-npmjs-com-package-dotenv-05fe7da9.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/dotenv_npm.html"),
            "new_name": "dotenv_npm.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/references/legacy_categories/web-scraper/load-api-key-from-env-94544e8f.html"
            ),
            "old_name": "load-api-key-from-env-94544e8f.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/load_api.html"),
            "new_name": "load_api.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/references/legacy_categories/web-scraper/because-even-environment-variables-deserve-a-little-spotlight-aacbd2b1.html"
            ),
            "old_name": "because-even-environment-variables-deserve-a-little-spotlight-aacbd2b1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/because_even.html"
            ),
            "new_name": "because_even.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/legacy_categories/documentation/fix-termenv.txt"
            ),
            "old_name": "fix-termenv.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/fix_termenv.txt"),
            "new_name": "fix_termenv.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/legacy_categories/doc-generator/output/miniconda-environment-for-media-tools-scripts.md"
            ),
            "old_name": "miniconda-environment-for-media-tools-scripts.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/miniconda.md"
            ),
            "new_name": "miniconda.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/legacy_categories/doc-generator/output/miniconda-environment-for-media-tools-scripts.html"
            ),
            "old_name": "miniconda-environment-for-media-tools-scripts.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/miniconda.html"),
            "new_name": "miniconda.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/legacy_categories/doc-generator/content/conversation-miniconda-environment-for-media-tools-scripts.md"
            ),
            "old_name": "conversation-miniconda-environment-for-media-tools-scripts.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/conversation.md"
            ),
            "new_name": "conversation.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/legacy_categories/doc-generator/.lh/requirements.txt.json"
            ),
            "old_name": "requirements.txt.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/requirements_txt.json"
            ),
            "new_name": "requirements_txt.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/legacy_categories/doc-generator/.lh/urls.txt.json"
            ),
            "old_name": "urls.txt.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/urls_txt.json"),
            "new_name": "urls_txt.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/documentation/legacy_categories/doc-generator/.lh/run.sh.json"
            ),
            "old_name": "run.sh.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/run.json"),
            "new_name": "run.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/ygpt/youtube-gpt/.vscode/settings.json"
            ),
            "old_name": "settings.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/file.json"),
            "new_name": "file.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/fdupes/clean/other-07-24-15:58.csv"
            ),
            "old_name": "other-07-24-15:58.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/other.csv"),
            "new_name": "other.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/fdupes/clean/audio-07-24-15:56.csv"
            ),
            "old_name": "audio-07-24-15:56.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/audio.csv"),
            "new_name": "audio.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/llm-course-main/.history/processed_data_1.json"
            ),
            "old_name": "processed_data_1.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/processed.json"),
            "new_name": "processed.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/llm-course-main/.history/processed_data.json"
            ),
            "old_name": "processed_data.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/processed.json"),
            "new_name": "processed.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/llm-course-main/img/colab.svg"
            ),
            "old_name": "colab.svg",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/colab.svg"),
            "new_name": "colab.svg",
            "extension": ".svg",
            "reason": "Move .svg file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/llm-course-main/img/roadmap_engineer.png"
            ),
            "old_name": "roadmap_engineer.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/roadmap_engineer.png"
            ),
            "new_name": "roadmap_engineer.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/llm-course-main/img/roadmap_fundamentals.png"
            ),
            "old_name": "roadmap_fundamentals.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/roadmap_fundamentals.png"
            ),
            "new_name": "roadmap_fundamentals.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/llm-course-main/img/roadmap_scientist.png"
            ),
            "old_name": "roadmap_scientist.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/roadmap_scientist.png"
            ),
            "new_name": "roadmap_scientist.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/Nightlight/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/Dreary/deeper.png"
            ),
            "old_name": "deeper.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/deeper.png"),
            "new_name": "deeper.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/spicetify-themes/Dreary/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/Onepunch/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/SharkBlue/screenshot.png"
            ),
            "old_name": "screenshot.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/screenshot.png"
            ),
            "new_name": "screenshot.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/SharkBlue/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/Sleek/rosepine.png"
            ),
            "old_name": "rosepine.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/rosepine.png"),
            "new_name": "rosepine.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/spicetify-themes/Sleek/psycho.png"
            ),
            "old_name": "psycho.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/psycho.png"),
            "new_name": "psycho.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/spicetify-themes/Sleek/deeper.png"
            ),
            "old_name": "deeper.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/deeper.png"),
            "new_name": "deeper.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/spicetify-themes/Sleek/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/Blossom/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/Default/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/spicetify-themes/Matte/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/Dribbblish/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/StarryNight/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/BurntSienna/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/Turntable/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/spicetify-themes/Flow/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/Onepunch/screenshots/light_ylx.png"
            ),
            "old_name": "light_ylx.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/light_ylx.png"),
            "new_name": "light_ylx.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/Onepunch/screenshots/icons.png"
            ),
            "old_name": "icons.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/icons.png"),
            "new_name": "icons.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/Matte/screenshots/ylx-gray-dark2.png"
            ),
            "old_name": "ylx-gray-dark2.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/ylx_gray.png"),
            "new_name": "ylx_gray.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/Matte/screenshots/ylx-gray-dark3.png"
            ),
            "old_name": "ylx-gray-dark3.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/ylx_gray.png"),
            "new_name": "ylx_gray.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/.github/ISSUE_TEMPLATE/bug_report.md"
            ),
            "old_name": "bug_report.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/bug_report.md"
            ),
            "new_name": "bug_report.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/text/screenshots/RosePineMoon.png"
            ),
            "old_name": "RosePineMoon.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/rosepinemoon.png"
            ),
            "new_name": "rosepinemoon.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/text/screenshots/RosePineDawn.png"
            ),
            "old_name": "RosePineDawn.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/rosepinedawn.png"
            ),
            "new_name": "rosepinedawn.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/text/screenshots/Gruvbox.png"
            ),
            "old_name": "Gruvbox.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/gruvbox.png"),
            "new_name": "gruvbox.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/text/screenshots/winctrl.png"
            ),
            "old_name": "winctrl.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/winctrl.png"),
            "new_name": "winctrl.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/text/screenshots/TokyoNight.png"
            ),
            "old_name": "TokyoNight.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/tokyonight.png"
            ),
            "new_name": "tokyonight.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/text/screenshots/Nord.png"
            ),
            "old_name": "Nord.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/nord.png"),
            "new_name": "nord.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/text/screenshots/Dracula.png"
            ),
            "old_name": "Dracula.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/dracula.png"),
            "new_name": "dracula.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/spicetify-themes/text/screenshots/withoutimg.png"
            ),
            "old_name": "withoutimg.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/withoutimg.png"
            ),
            "new_name": "withoutimg.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/Redbubble-Auto-Uploader-stickers/data/tags.txt"
            ),
            "old_name": "tags.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/tags.txt"),
            "new_name": "tags.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/youtube-uploader-main/src/presets/client_secret.json"
            ),
            "old_name": "client_secret.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/client_secret.json"
            ),
            "new_name": "client_secret.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/AUTOMATION_BOTS/experimental/spam_bot/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/AUTOMATION_BOTS/experimental/botty/Auto-YouTube-Shorts-Maker-master/demo/Demo.mp4"
            ),
            "old_name": "Demo.mp4",
            "new_path": PosixPath(str(Path.home()) + "/Documents/videos/demo.mp4"),
            "new_name": "demo.mp4",
            "extension": ".mp4",
            "reason": "Move .mp4 file to videos directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/AUTOMATION_BOTS/bot_tools/web_tools/html_embed/grid.html"
            ),
            "old_name": "grid.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/grid.html"),
            "new_name": "grid.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/videoGenerator/quotes/usedQuotes.txt"
            ),
            "old_name": "usedQuotes.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/usedquotes.txt"),
            "new_name": "usedquotes.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/videoGenerator/tempFiles/vid.mp4"
            ),
            "old_name": "vid.mp4",
            "new_path": PosixPath(str(Path.home()) + "/Documents/videos/vid.mp4"),
            "new_name": "vid.mp4",
            "extension": ".mp4",
            "reason": "Move .mp4 file to videos directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/videoGenerator/tempFiles/vid 2.mp4"
            ),
            "old_name": "vid 2.mp4",
            "new_path": PosixPath(str(Path.home()) + "/Documents/videos/vid.mp4"),
            "new_name": "vid.mp4",
            "extension": ".mp4",
            "reason": "Move .mp4 file to videos directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/videoGenerator/tempFiles/vid 3.mp4"
            ),
            "old_name": "vid 3.mp4",
            "new_path": PosixPath(str(Path.home()) + "/Documents/videos/vid.mp4"),
            "new_name": "vid.mp4",
            "extension": ".mp4",
            "reason": "Move .mp4 file to videos directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/simplegallery-bin/simplegallery-FINAL/.lh/gallery_init.py.json"
            ),
            "old_name": "gallery_init.py.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/gallery_init.json"
            ),
            "new_name": "gallery_init.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/simplegallery-bin/simplegallery-FINAL/doc/Usage.md"
            ),
            "old_name": "Usage.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/usage.md"),
            "new_name": "usage.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/simplegallery-bin/simplegallery-FINAL/doc/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/simplegallery-bin/simplegallery-FINAL/doc/InstallWithVenv.md"
            ),
            "old_name": "InstallWithVenv.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/installwithvenv.md"
            ),
            "new_name": "installwithvenv.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/simplegallery-bin/simplegallery-FINAL/examples/gallery_usa_simple/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/simplegallery-bin/simplegallery-FINAL/examples/gallery_usa_multi/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/simplegallery-bin/simplegallery-FINAL/examples/gallery_usa_simple/public/index.html"
            ),
            "old_name": "index.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/index.html"),
            "new_name": "index.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/simplegallery-bin/simplegallery-FINAL/examples/gallery_usa_multi/public/index.html"
            ),
            "old_name": "index.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/index.html"),
            "new_name": "index.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/simplegallery-bin/simplegallery-FINAL/.lh/data/templates/gallery_macros.jinja.json"
            ),
            "old_name": "gallery_macros.jinja.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/gallery_macros.json"
            ),
            "new_name": "gallery_macros.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/simplegallery-bin/simplegallery-FINAL/.lh/data/templates/index_template.jinja.json"
            ),
            "old_name": "index_template.jinja.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/index_template.json"
            ),
            "new_name": "index_template.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/simplegallery-bin/simplegallery-app/simple_photo_gallery-1.5.6.dist-info/top_level.txt"
            ),
            "old_name": "top_level.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/top_level.txt"),
            "new_name": "top_level.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/simplegallery-bin/simplegallery-app/simplegallery-FINAL/examples/gallery_usa_simple/images_data.json"
            ),
            "old_name": "images_data.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/images.json"),
            "new_name": "images.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/simplegallery-bin/simplegallery-app/simplegallery-FINAL/examples/gallery_usa_simple/gallery.json"
            ),
            "old_name": "gallery.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/gallery.json"),
            "new_name": "gallery.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/simplegallery-bin/simplegallery-app/simplegallery-FINAL/examples/gallery_usa_multi/gallery.json"
            ),
            "old_name": "gallery.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/gallery.json"),
            "new_name": "gallery.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/clean-organizer/.history/mymock130531.html.html"
            ),
            "old_name": "mymock130531.html.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/mymock130531.html"
            ),
            "new_name": "mymock130531.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/clean-organizer/.history/mymock130520.html.html"
            ),
            "old_name": "mymock130520.html.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/mymock130520.html"
            ),
            "new_name": "mymock130520.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/test_data/test_transcript.json"
            ),
            "old_name": "test_transcript.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/transcript.json"),
            "new_name": "transcript.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/logo_v2.jpg"
            ),
            "old_name": "logo_v2.jpg",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/logo.jpg"),
            "new_name": "logo.jpg",
            "extension": ".jpg",
            "reason": "Move .jpg file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/auto-image-gallery-aNF-P6sGrZ.png"
            ),
            "old_name": "auto-image-gallery-aNF-P6sGrZ.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/auto_image.png"
            ),
            "new_name": "auto_image.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/100sort-_RvrMlzlbL.png"
            ),
            "old_name": "100sort-_RvrMlzlbL.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/100sort_rvrmlzlbl.png"
            ),
            "new_name": "100sort_rvrmlzlbl.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/analyze_img_csv 1-r2fQAQHcF2.png"
            ),
            "old_name": "analyze_img_csv 1-r2fQAQHcF2.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/analyze_img.png"
            ),
            "new_name": "analyze_img.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/img-xkGjbN3QNk.png"
            ),
            "old_name": "img-xkGjbN3QNk.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/img_xkgjbn3qnk.png"
            ),
            "new_name": "img_xkgjbn3qnk.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/8mb (1)-gJBWxr0MQn.png"
            ),
            "old_name": "8mb (1)-gJBWxr0MQn.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/8mb_gjbwxr0mqn.png"
            ),
            "new_name": "8mb_gjbwxr0mqn.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/alphabet-QL43dpqFjF.png"
            ),
            "old_name": "alphabet-QL43dpqFjF.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/alphabet_ql43dpqfjf.png"
            ),
            "new_name": "alphabet_ql43dpqfjf.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/ytube-a-klCv-75R.png"
            ),
            "old_name": "ytube-a-klCv-75R.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/ytube_klcv.png"
            ),
            "new_name": "ytube_klcv.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/50-23PE1O-7oB.png"
            ),
            "old_name": "50-23PE1O-7oB.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/23pe1o_7ob.png"
            ),
            "new_name": "23pe1o_7ob.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/analyze 6-Zd0FkWs73c.png"
            ),
            "old_name": "analyze 6-Zd0FkWs73c.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/analyze_zd0fkws73c.png"
            ),
            "new_name": "analyze_zd0fkws73c.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/analyze-mp3-transcript-prompts-OJBibk8hsg.png"
            ),
            "old_name": "analyze-mp3-transcript-prompts-OJBibk8hsg.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/analyze_mp3.png"
            ),
            "new_name": "analyze_mp3.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/2leomotion-rNCq71QZvK.png"
            ),
            "old_name": "2leomotion-rNCq71QZvK.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/2leomotion.png"
            ),
            "new_name": "2leomotion.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/adown-aX0lnKUX71.png"
            ),
            "old_name": "adown-aX0lnKUX71.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/adown_ax0lnkux71.png"
            ),
            "new_name": "adown_ax0lnkux71.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/generate_speech-nnHqhvNfzC.png"
            ),
            "old_name": "generate_speech-nnHqhvNfzC.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/generate_speech.png"
            ),
            "new_name": "generate_speech.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/img2pdf-itLd9R_yGz.png"
            ),
            "old_name": "img2pdf-itLd9R_yGz.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/img2pdf_itld9r.png"
            ),
            "new_name": "img2pdf_itld9r.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/analyze 1-BP6AbmuqiX.png"
            ),
            "old_name": "analyze 1-BP6AbmuqiX.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/analyze_bp6abmuqix.png"
            ),
            "new_name": "analyze_bp6abmuqix.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/actions-S3fNlLTEvr.png"
            ),
            "old_name": "actions-S3fNlLTEvr.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/actions_s3fnlltevr.png"
            ),
            "new_name": "actions_s3fnlltevr.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/9mb-up-xMatEYyexG.png"
            ),
            "old_name": "9mb-up-xMatEYyexG.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/9mb_xmateyyexg.png"
            ),
            "new_name": "9mb_xmateyyexg.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/analyze 1 1-I2IuQECy5V.png"
            ),
            "old_name": "analyze 1 1-I2IuQECy5V.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/analyze_i2iuqecy5v.png"
            ),
            "new_name": "analyze_i2iuqecy5v.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/adapter-wi_iAfvpjw.png"
            ),
            "old_name": "adapter-wi_iAfvpjw.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/adapter_iafvpjw.png"
            ),
            "new_name": "adapter_iafvpjw.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/9mb-hth9ax4Y3r.png"
            ),
            "old_name": "9mb-hth9ax4Y3r.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/9mb_hth9ax4y3r.png"
            ),
            "new_name": "9mb_hth9ax4y3r.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/mp4-transcript copy-zH7V86Caob.png"
            ),
            "old_name": "mp4-transcript copy-zH7V86Caob.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/mp4_transcript.png"
            ),
            "new_name": "mp4_transcript.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/analyze (1)-OvpJaWJi8_.png"
            ),
            "old_name": "analyze (1)-OvpJaWJi8_.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/analyze_ovpjawji8.png"
            ),
            "new_name": "analyze_ovpjawji8.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/analyze 2-17gJkSyg9c.png"
            ),
            "old_name": "analyze 2-17gJkSyg9c.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/analyze_17gjksyg9c.png"
            ),
            "new_name": "analyze_17gjksyg9c.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/CONSTANT_1500-cutout-orn-process-maAfQBvUOT.png"
            ),
            "old_name": "CONSTANT_1500-cutout-orn-process-maAfQBvUOT.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/1500_cutout.png"
            ),
            "new_name": "1500_cutout.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/9mbs-YuwtAzXR8c.png"
            ),
            "old_name": "9mbs-YuwtAzXR8c.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/9mbs_yuwtazxr8c.png"
            ),
            "new_name": "9mbs_yuwtazxr8c.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/analyze-0djjqhqGRj.png"
            ),
            "old_name": "analyze-0djjqhqGRj.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/analyze_0djjqhqgrj.png"
            ),
            "new_name": "analyze_0djjqhqgrj.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/album_sorter-iEJ-TbjVgL.png"
            ),
            "old_name": "album_sorter-iEJ-TbjVgL.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/album_sorter.png"
            ),
            "new_name": "album_sorter.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/8mb-_tPUqmeRnJ.png"
            ),
            "old_name": "8mb-_tPUqmeRnJ.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/8mb_tpuqmernj.png"
            ),
            "new_name": "8mb_tpuqmernj.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/CONSTANT_2025-vid-PVmRObJ-tJ.png"
            ),
            "old_name": "CONSTANT_2025-vid-PVmRObJ-tJ.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/2025_vid.png"),
            "new_name": "2025_vid.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/generate_album_pages 2-JTpOPz0_ce.png"
            ),
            "old_name": "generate_album_pages 2-JTpOPz0_ce.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/generate_album.png"
            ),
            "new_name": "generate_album.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/300dpi-luAktLQB0g.png"
            ),
            "old_name": "300dpi-luAktLQB0g.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/300dpi_luaktlqb0g.png"
            ),
            "new_name": "300dpi_luaktlqb0g.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/formatter-Pw6Y02lWKu.png"
            ),
            "old_name": "formatter-Pw6Y02lWKu.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/formatter_pw6y02lwku.png"
            ),
            "new_name": "formatter_pw6y02lwku.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/CarbonCards/CONSTANT_169-11-WY3SazOdGt.png"
            ),
            "old_name": "CONSTANT_169-11-WY3SazOdGt.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/169_wy3sazodgt.png"
            ),
            "new_name": "169_wy3sazodgt.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/misc/trashy/music_project/songs_data.csv"
            ),
            "old_name": "songs_data.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/songs.csv"),
            "new_name": "songs.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/misc/trashy/music_project/index.html"
            ),
            "old_name": "index.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/index.html"),
            "new_name": "index.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/misc/trashy/music_project/TrashCats_Branding_and_Music_Project_Plan.html"
            ),
            "old_name": "TrashCats_Branding_and_Music_Project_Plan.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/trashcats_branding.html"
            ),
            "new_name": "trashcats_branding.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/misc/untitled/geckodriver/linux/geckodriver-v0.26.0-linux64.tar.gz"
            ),
            "old_name": "geckodriver-v0.26.0-linux64.tar.gz",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/geckodriver_linux64.gz"
            ),
            "new_name": "geckodriver_linux64.gz",
            "extension": ".gz",
            "reason": "Move .gz file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/misc/untitled/geckodriver/windows/geckodriver-v0.26.0-win64.zip"
            ),
            "old_name": "geckodriver-v0.26.0-win64.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/geckodriver_win64.zip"
            ),
            "new_name": "geckodriver_win64.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/AutoTranscribe/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/reddit-text-extract/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/reddit-text-extract/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/instapy-quickstart/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/tiktok-comment-liker/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/reddit_video_maker/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/leonardo/leonardo-curl-imagegen-2.txt"
            ),
            "old_name": "leonardo-curl-imagegen-2.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/leonardo_curl.txt"
            ),
            "new_name": "leonardo_curl.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/transcribe-keywords/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/transcribe-keywords/update-log-CONSTANT_20241013-CONSTANT_210847.log"
            ),
            "old_name": "update-log-CONSTANT_20241013-CONSTANT_210847.log",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/logs/log_20241013.log"
            ),
            "new_name": "log_20241013.log",
            "extension": ".log",
            "reason": "Move .log file to logs directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/videoGenerator/VID_0.mp4"
            ),
            "old_name": "VID_0.mp4",
            "new_path": PosixPath(str(Path.home()) + "/Documents/videos/vid.mp4"),
            "new_name": "vid.mp4",
            "extension": ".mp4",
            "reason": "Move .mp4 file to videos directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/ai-comic-factory-main/LICENCE.md"
            ),
            "old_name": "LICENCE.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/licence.md"),
            "new_name": "licence.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/ai-comic-factory-main/CONTRIBUTORS.md"
            ),
            "old_name": "CONTRIBUTORS.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/contributors.md"
            ),
            "new_name": "contributors.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/TG-MegaBot/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/TG-MegaBot/app.json"
            ),
            "old_name": "app.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/file.json"),
            "new_name": "file.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/TG-MegaBot/runtime.txt"
            ),
            "old_name": "runtime.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/runtime.txt"),
            "new_name": "runtime.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/redditVideoGenerator/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/Twitch-Best-Of/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/ai-comic-factory/.eslintrc.json"
            ),
            "old_name": ".eslintrc.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/eslintrc.json"),
            "new_name": "eslintrc.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/audio-06-02-20:29.csv"
            ),
            "old_name": "audio-06-02-20:29.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/audio.csv"),
            "new_name": "audio.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/docs-06-02-20:29.csv"
            ),
            "old_name": "docs-06-02-20:29.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/file.csv"),
            "new_name": "file.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/vids-06-02-00:52.csv"
            ),
            "old_name": "vids-06-02-00:52.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/vids.csv"),
            "new_name": "vids.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/image_data-05-30-22-47.csv"
            ),
            "old_name": "image_data-05-30-22-47.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/image.csv"),
            "new_name": "image.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/flexible_analyzed_image_data-05-30-22-47.csv"
            ),
            "old_name": "flexible_analyzed_image_data-05-30-22-47.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/flexible_analyzed.csv"
            ),
            "new_name": "flexible_analyzed.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/script.log"
            ),
            "old_name": "script.log",
            "new_path": PosixPath(str(Path.home()) + "/Documents/logs/file.log"),
            "new_name": "file.log",
            "extension": ".log",
            "reason": "Move .log file to logs directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/image_paths.txt"
            ),
            "old_name": "image_paths.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/image_paths.txt"),
            "new_name": "image_paths.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/image_data.txt"
            ),
            "old_name": "image_data.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/image.txt"),
            "new_name": "image.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/image_data-05-31-00-15.csv"
            ),
            "old_name": "image_data-05-31-00-15.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/image.csv"),
            "new_name": "image.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/vids.txt"
            ),
            "old_name": "vids.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/vids.txt"),
            "new_name": "vids.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/image_data-06-02-01-03.csv"
            ),
            "old_name": "image_data-06-02-01-03.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/image.csv"),
            "new_name": "image.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/docs.txt"
            ),
            "old_name": "docs.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/file.txt"),
            "new_name": "file.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/twitchtube/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/Twitch-TikTok-Youtube-Viewbot/data.txt"
            ),
            "old_name": "data.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/file.txt"),
            "new_name": "file.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/savify/CODE_OF_CONDUCT.md"
            ),
            "old_name": "CODE_OF_CONDUCT.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/code_conduct.md"
            ),
            "new_name": "code_conduct.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/savify/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/savify/requirements_dev.txt"
            ),
            "old_name": "requirements_dev.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements_dev.txt"
            ),
            "new_name": "requirements_dev.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/sorting/copy_log.txt"
            ),
            "old_name": "copy_log.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/log.txt"),
            "new_name": "log.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/sorting/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/sorting/file_operations.log"
            ),
            "old_name": "file_operations.log",
            "new_path": PosixPath(str(Path.home()) + "/Documents/logs/operations.log"),
            "new_name": "operations.log",
            "extension": ".log",
            "reason": "Move .log file to logs directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/sorting/audio-07-11-14:21.csv"
            ),
            "old_name": "audio-07-11-14:21.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/audio.csv"),
            "new_name": "audio.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/redditSentiment/sb.txt"
            ),
            "old_name": "sb.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/file.txt"),
            "new_name": "file.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/redditSentiment/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/botty/Auto-YouTube-Shorts-Maker-master.zip"
            ),
            "old_name": "Auto-YouTube-Shorts-Maker-master.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/auto_youtube.zip"
            ),
            "new_name": "auto_youtube.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/Auto-YouTube-Shorts-Maker/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/photoshop-mockup-automation/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/quiz-talk/quiz329/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/quiz-talk/quiz329/Quiz-3-29-Quiz54.csv"
            ),
            "old_name": "Quiz-3-29-Quiz54.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/quiz_quiz54.csv"),
            "new_name": "quiz_quiz54.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/quiz-talk/Otras/gtriva-Emoji.csv"
            ),
            "old_name": "gtriva-Emoji.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/gtriva_emoji.csv"),
            "new_name": "gtriva_emoji.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/quiz-talk/Otras/spooky riddles.csv"
            ),
            "old_name": "spooky riddles.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/spooky_riddles.csv"
            ),
            "new_name": "spooky_riddles.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/quiz-talk/Otras/Trekkie.csv"
            ),
            "old_name": "Trekkie.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/trekkie.csv"),
            "new_name": "trekkie.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/reddit-text-extract/config/subreddit.txt"
            ),
            "old_name": "subreddit.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/subreddit.txt"),
            "new_name": "subreddit.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dreary/psycho.png"
            ),
            "old_name": "psycho.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/psycho.png"),
            "new_name": "psycho.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dreary/bib.png"
            ),
            "old_name": "bib.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/bib.png"),
            "new_name": "bib.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dreary/golden.png"
            ),
            "old_name": "golden.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/golden.png"),
            "new_name": "golden.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dreary/graytone-blue.png"
            ),
            "old_name": "graytone-blue.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/graytone_blue.png"
            ),
            "new_name": "graytone_blue.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dreary/mono.png"
            ),
            "old_name": "mono.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/mono.png"),
            "new_name": "mono.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Sleek/vantablack.png"
            ),
            "old_name": "vantablack.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/vantablack.png"
            ),
            "new_name": "vantablack.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Sleek/greener.png"
            ),
            "old_name": "greener.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/greener.png"),
            "new_name": "greener.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Sleek/futura.png"
            ),
            "old_name": "futura.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/futura.png"),
            "new_name": "futura.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Sleek/deep.png"
            ),
            "old_name": "deep.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/deep.png"),
            "new_name": "deep.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Sleek/bladerunner.png"
            ),
            "old_name": "bladerunner.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/bladerunner.png"
            ),
            "new_name": "bladerunner.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Sleek/nord.png"
            ),
            "old_name": "nord.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/nord.png"),
            "new_name": "nord.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Sleek/cherry.png"
            ),
            "old_name": "cherry.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/cherry.png"),
            "new_name": "cherry.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Sleek/elementary.png"
            ),
            "old_name": "elementary.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/elementary.png"
            ),
            "new_name": "elementary.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Sleek/dracula.png"
            ),
            "old_name": "dracula.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/dracula.png"),
            "new_name": "dracula.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Sleek/coral.png"
            ),
            "old_name": "coral.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/coral.png"),
            "new_name": "coral.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Sleek/eldritch.png"
            ),
            "old_name": "eldritch.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/eldritch.png"),
            "new_name": "eldritch.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Sleek/wealthy.png"
            ),
            "old_name": "wealthy.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/wealthy.png"),
            "new_name": "wealthy.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Sleek/ultrablack.png"
            ),
            "old_name": "ultrablack.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/ultrablack.png"
            ),
            "new_name": "ultrablack.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Default/ocean.png"
            ),
            "old_name": "ocean.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/ocean.png"),
            "new_name": "ocean.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dribbblish/rosepine.png"
            ),
            "old_name": "rosepine.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/rosepine.png"),
            "new_name": "rosepine.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dribbblish/dark.png"
            ),
            "old_name": "dark.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/dark.png"),
            "new_name": "dark.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dribbblish/beach-sunset.png"
            ),
            "old_name": "beach-sunset.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/beach_sunset.png"
            ),
            "new_name": "beach_sunset.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dribbblish/samurai.png"
            ),
            "old_name": "samurai.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/samurai.png"),
            "new_name": "samurai.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dribbblish/gruvbox.png"
            ),
            "old_name": "gruvbox.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/gruvbox.png"),
            "new_name": "gruvbox.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dribbblish/gruvbox-material-dark.png"
            ),
            "old_name": "gruvbox-material-dark.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/gruvbox_material.png"
            ),
            "new_name": "gruvbox_material.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dribbblish/catppuccin-latte.png"
            ),
            "old_name": "catppuccin-latte.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/catppuccin_latte.png"
            ),
            "new_name": "catppuccin_latte.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dribbblish/base.png"
            ),
            "old_name": "base.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/base.png"),
            "new_name": "base.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dribbblish/windows-shortcut-instruction.png"
            ),
            "old_name": "windows-shortcut-instruction.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/windows_shortcut.png"
            ),
            "new_name": "windows_shortcut.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dribbblish/nord-dark.png"
            ),
            "old_name": "nord-dark.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/nord_dark.png"),
            "new_name": "nord_dark.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dribbblish/catppuccin-mocha.png"
            ),
            "old_name": "catppuccin-mocha.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/catppuccin_mocha.png"
            ),
            "new_name": "catppuccin_mocha.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dribbblish/catppuccin-macchiato.png"
            ),
            "old_name": "catppuccin-macchiato.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/catppuccin_macchiato.png"
            ),
            "new_name": "catppuccin_macchiato.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dribbblish/lunar.png"
            ),
            "old_name": "lunar.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/lunar.png"),
            "new_name": "lunar.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dribbblish/catppuccin-frappe.png"
            ),
            "old_name": "catppuccin-frappe.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/catppuccin_frappe.png"
            ),
            "new_name": "catppuccin_frappe.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dribbblish/white.png"
            ),
            "old_name": "white.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/white.png"),
            "new_name": "white.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dribbblish/nord-light.png"
            ),
            "old_name": "nord-light.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/nord_light.png"
            ),
            "new_name": "nord_light.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/Dribbblish/purple.png"
            ),
            "old_name": "purple.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/purple.png"),
            "new_name": "purple.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/spicetify-themes/BurntSienna/screenshot.png"
            ),
            "old_name": "screenshot.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/screenshot.png"
            ),
            "new_name": "screenshot.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/instapy-quickstart/installation/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/instapy-quickstart/run/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/reddit_video_maker/images/default.jpeg"
            ),
            "old_name": "default.jpeg",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/file.jpeg"),
            "new_name": "file.jpeg",
            "extension": ".jpeg",
            "reason": "Move .jpeg file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/reddit_video_maker/src/list.txt"
            ),
            "old_name": "list.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/list.txt"),
            "new_name": "list.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/leonardo/.lh/process_leonardo.py.json"
            ),
            "old_name": "process_leonardo.py.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/process_leonardo.json"
            ),
            "new_name": "process_leonardo.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/leonardo/.lh/test.html.json"
            ),
            "old_name": "test.html.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/file.json"),
            "new_name": "file.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/leonardo/.lh/leodown.py.json"
            ),
            "old_name": "leodown.py.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/leodown.json"),
            "new_name": "leodown.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/videoGenerator/intro_clip/2_hands_up.mp4"
            ),
            "old_name": "2_hands_up.mp4",
            "new_path": PosixPath(str(Path.home()) + "/Documents/videos/hands.mp4"),
            "new_name": "hands.mp4",
            "extension": ".mp4",
            "reason": "Move .mp4 file to videos directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/videoGenerator/quotes/motivational.txt"
            ),
            "old_name": "motivational.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/motivational.txt"
            ),
            "new_name": "motivational.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/videoGenerator/imageMagicksInstaller/ImageMagick-7.1.0-52-Q16-HDRI-x64-dll.exe"
            ),
            "old_name": "ImageMagick-7.1.0-52-Q16-HDRI-x64-dll.exe",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/executables/imagemagick_q16.exe"
            ),
            "new_name": "imagemagick_q16.exe",
            "extension": ".exe",
            "reason": "Move .exe file to executables directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/redditVideoGenerator/assets/static_transition.mov"
            ),
            "old_name": "static_transition.mov",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/videos/static_transition.mov"
            ),
            "new_name": "static_transition.mov",
            "extension": ".mov",
            "reason": "Move .mov file to videos directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/redditVideoGenerator/assets/logo_appear.mov"
            ),
            "old_name": "logo_appear.mov",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/videos/logo_appear.mov"
            ),
            "new_name": "logo_appear.mov",
            "extension": ".mov",
            "reason": "Move .mov file to videos directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/Twitch-Best-Of/Images/usage.gif"
            ),
            "old_name": "usage.gif",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/usage.gif"),
            "new_name": "usage.gif",
            "extension": ".gif",
            "reason": "Move .gif file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/Twitch-Best-Of/Images/install.gif"
            ),
            "old_name": "install.gif",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/file.gif"),
            "new_name": "file.gif",
            "extension": ".gif",
            "reason": "Move .gif file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/.history/requirements163710.txt.txt"
            ),
            "old_name": "requirements163710.txt.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements163710.txt"
            ),
            "new_name": "requirements163710.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/clean-csv/image_data_cleaned.csv"
            ),
            "old_name": "image_data_cleaned.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/image_cleaned.csv"
            ),
            "new_name": "image_cleaned.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/clean-csv/all_combined.csv"
            ),
            "old_name": "all_combined.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/all_combined.csv"),
            "new_name": "all_combined.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/clean-csv/audio-03-29-17_49-(1).csv"
            ),
            "old_name": "audio-03-29-17_49-(1).csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/audio.csv"),
            "new_name": "audio.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/clean-csv/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/clean-csv/docs-03-29-06-11.csv"
            ),
            "old_name": "docs-03-29-06-11.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/file.csv"),
            "new_name": "file.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/clean-csv/other-03-29-17_52.csv"
            ),
            "old_name": "other-03-29-17_52.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/other.csv"),
            "new_name": "other.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/clean-csv/python-newcho.csv"
            ),
            "old_name": "python-newcho.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/python_newcho.csv"
            ),
            "new_name": "python_newcho.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/clean-csv/output.csv"
            ),
            "old_name": "output.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/file.csv"),
            "new_name": "file.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/clean-csv/docs-03-29-17-49.csv"
            ),
            "old_name": "docs-03-29-17-49.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/file.csv"),
            "new_name": "file.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/clean-csv/docs-03-28-18-52.csv"
            ),
            "old_name": "docs-03-28-18-52.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/file.csv"),
            "new_name": "file.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/clean-csv/other_cleaned.csv"
            ),
            "old_name": "other_cleaned.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/other_cleaned.csv"
            ),
            "new_name": "other_cleaned.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/clean-csv/pr09ns.csv"
            ),
            "old_name": "pr09ns.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/pr09ns.csv"),
            "new_name": "pr09ns.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/clean-csv/vids-03-29-17-53.csv"
            ),
            "old_name": "vids-03-29-17-53.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/vids.csv"),
            "new_name": "vids.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/clean-csv/audio_cleaned.csv"
            ),
            "old_name": "audio_cleaned.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/audio_cleaned.csv"
            ),
            "new_name": "audio_cleaned.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/clean-csv/vids_cleaned.csv"
            ),
            "old_name": "vids_cleaned.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/vids_cleaned.csv"),
            "new_name": "vids_cleaned.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/clean-csv/docs-03-29-19:09.csv"
            ),
            "old_name": "docs-03-29-19:09.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/file.csv"),
            "new_name": "file.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/clean-csv/extracted_song_details.csv"
            ),
            "old_name": "extracted_song_details.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/extracted_song.csv"
            ),
            "new_name": "extracted_song.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/clean-csv/docs_cleaned.csv"
            ),
            "old_name": "docs_cleaned.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/cleaned.csv"),
            "new_name": "cleaned.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/clean-csv/image_data-03-29-17-51-(1).csv"
            ),
            "old_name": "image_data-03-29-17-51-(1).csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/image.csv"),
            "new_name": "image.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/.lh/requirements.txt.json"
            ),
            "old_name": "requirements.txt.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/requirements_txt.json"
            ),
            "new_name": "requirements_txt.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/.lh/sortD.sh.json"
            ),
            "old_name": "sortD.sh.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/sortd.json"),
            "new_name": "sortd.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/clean/og/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/botty/youtube-uploader-main/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/botty/PRINTIFY_API_MUG/input.csv"
            ),
            "old_name": "input.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/input.csv"),
            "new_name": "input.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/botty/PRINTIFY_API_MUG/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/botty/PRINTIFY_API_MUG/readme.txt"
            ),
            "old_name": "readme.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/readme.txt"),
            "new_name": "readme.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/botty/Audio-to-Text-Transcription-and-analysis-using-Pyspark/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/botty/Mockup-Automation-Script-main 2/Mockup-Automation-Script-main.zip"
            ),
            "old_name": "Mockup-Automation-Script-main.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/mockup_automation.zip"
            ),
            "new_name": "mockup_automation.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/external_libraries/manual/photoshop-mockup-automation/photoshop-mockup-automation/readme.md"
            ),
            "old_name": "readme.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/spreadsheet_tools/clean/fill_log.txt"
            ),
            "old_name": "fill_log.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/fill_log.txt"),
            "new_name": "fill_log.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/spreadsheet_tools/clean/prompts_expanded_image_data-05-30-22-21.csv"
            ),
            "old_name": "prompts_expanded_image_data-05-30-22-21.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/prompts_expanded.csv"
            ),
            "new_name": "prompts_expanded.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/spreadsheet_tools/.lh/autofill.py.json"
            ),
            "old_name": "autofill.py.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/autofill.json"),
            "new_name": "autofill.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/database/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/storyboarder_adaptive_setup/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/configuration/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/cli-tool/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/general-scripts/Pictures-05-05-14-18_1.csv"
            ),
            "old_name": "Pictures-05-05-14-18_1.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/pictures.csv"),
            "new_name": "pictures.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/general-scripts/image_data-05-05-10-42.csv"
            ),
            "old_name": "image_data-05-05-10-42.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/image.csv"),
            "new_name": "image.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/general-scripts/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/general-scripts/image_data-05-05-10-58.csv"
            ),
            "old_name": "image_data-05-05-10-58.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/image.csv"),
            "new_name": "image.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/download-all-the-gifs/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/content-generation/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archive/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/url-image-downloader/play.html"
            ),
            "old_name": "play.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/play.html"),
            "new_name": "play.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/web/medium_article.html"
            ),
            "old_name": "medium_article.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/medium_article.html"
            ),
            "new_name": "medium_article.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/web/improved_medium_article.html"
            ),
            "old_name": "improved_medium_article.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/improved_medium.html"
            ),
            "new_name": "improved_medium.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/web/seo_optimized_medium_article.html"
            ),
            "old_name": "seo_optimized_medium_article.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/seo_optimized.html"
            ),
            "new_name": "seo_optimized.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/other/auto-image-bulk-process-bg.pdf"
            ),
            "old_name": "auto-image-bulk-process-bg.pdf",
            "new_path": PosixPath(str(Path.home()) + "/Documents/pdf/auto_image.pdf"),
            "new_name": "auto_image.pdf",
            "extension": ".pdf",
            "reason": "Move .pdf file to pdf directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/other/creative-resize-prompt-setup.pdf"
            ),
            "old_name": "creative-resize-prompt-setup.pdf",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/pdf/creative_resize.pdf"
            ),
            "new_name": "creative_resize.pdf",
            "extension": ".pdf",
            "reason": "Move .pdf file to pdf directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/batch-processor/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data-analyzer/index.html"
            ),
            "old_name": "index.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/index.html"),
            "new_name": "index.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data-analyzer/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data-analyzer/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data-analyzer/Code.html"
            ),
            "old_name": "Code.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/code.html"),
            "new_name": "code.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data-analyzer/README_from_data_management.md"
            ),
            "old_name": "README_from_data_management.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archives/python_blog.zip"
            ),
            "old_name": "python_blog.zip",
            "new_path": PosixPath(str(Path.home()) + "/Documents/archives/python.zip"),
            "new_name": "python.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archives/gemini_storybook_downloader.zip"
            ),
            "old_name": "gemini_storybook_downloader.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/gemini_storybook.zip"
            ),
            "new_name": "gemini_storybook.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archives/PyDocGenerator-main.zip"
            ),
            "old_name": "PyDocGenerator-main.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/pydocgenerator.zip"
            ),
            "new_name": "pydocgenerator.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archives/shorts_service_mvp_v1.zip"
            ),
            "old_name": "shorts_service_mvp_v1.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/shorts_service.zip"
            ),
            "new_name": "shorts_service.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archives/deep-analysis-baks.zip"
            ),
            "old_name": "deep-analysis-baks.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/deep_analysis.zip"
            ),
            "new_name": "deep_analysis.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archives/Redbubble-Bot.zip"
            ),
            "old_name": "Redbubble-Bot.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/redbubble_bot.zip"
            ),
            "new_name": "redbubble_bot.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archives/mediasim.zip"
            ),
            "old_name": "mediasim.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/mediasim.zip"
            ),
            "new_name": "mediasim.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archives/Twitch-Streamer-GPT-main.zip"
            ),
            "old_name": "Twitch-Streamer-GPT-main.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/twitch_streamer.zip"
            ),
            "new_name": "twitch_streamer.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archives/aiavatar.github.io-main.zip"
            ),
            "old_name": "aiavatar.github.io-main.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/aiavatar_github.zip"
            ),
            "new_name": "aiavatar_github.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archives/python_portfolio_upgrade.zip"
            ),
            "old_name": "python_portfolio_upgrade.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/python_portfolio.zip"
            ),
            "new_name": "python_portfolio.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archives/Python-and-OpenAI-main.zip"
            ),
            "old_name": "Python-and-OpenAI-main.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/python_and.zip"
            ),
            "new_name": "python_and.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archives/opus_clip_open_clone.zip"
            ),
            "old_name": "opus_clip_open_clone.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/opus_clip.zip"
            ),
            "new_name": "opus_clip.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archives/disco-mp3-suno.zip"
            ),
            "old_name": "disco-mp3-suno.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/disco_mp3.zip"
            ),
            "new_name": "disco_mp3.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/shared_libraries/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/utilities/txt.html"
            ),
            "old_name": "txt.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/txt.html"),
            "new_name": "txt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/utilities/9.html"
            ),
            "old_name": "9.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/file.html"),
            "new_name": "file.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/utilities/python.html"
            ),
            "old_name": "python.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/python.html"),
            "new_name": "python.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/utilities/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/utilities/this.html"
            ),
            "old_name": "this.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/this.html"),
            "new_name": "this.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/utilities/fil.html"
            ),
            "old_name": "fil.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/fil.html"),
            "new_name": "fil.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/utilities/script.html"
            ),
            "old_name": "script.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/file.html"),
            "new_name": "file.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/utilities/requirements_from_utility.txt"
            ),
            "old_name": "requirements_from_utility.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/logs/file_operations.log"
            ),
            "old_name": "file_operations.log",
            "new_path": PosixPath(str(Path.home()) + "/Documents/logs/operations.log"),
            "new_name": "operations.log",
            "extension": ".log",
            "reason": "Move .log file to logs directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/logs/testdisk.log"
            ),
            "old_name": "testdisk.log",
            "new_path": PosixPath(str(Path.home()) + "/Documents/logs/testdisk.log"),
            "new_name": "testdisk.log",
            "extension": ".log",
            "reason": "Move .log file to logs directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/csv-processor/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/cross-stitch-pattern-maker/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/work/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/file-organizer/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/file-organizer/URLs.html"
            ),
            "old_name": "URLs.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/urls.html"),
            "new_name": "urls.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/file-organizer/requirements_from_file-downloader.txt"
            ),
            "old_name": "requirements_from_file-downloader.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements_from.txt"
            ),
            "new_name": "requirements_from.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/file-organizer/requirements_from_file-uploader.txt"
            ),
            "old_name": "requirements_from_file-uploader.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements_from.txt"
            ),
            "new_name": "requirements_from.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/file-organizer/red.html"
            ),
            "old_name": "red.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/red.html"),
            "new_name": "red.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data-extractor/extract.html"
            ),
            "old_name": "extract.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/extract.html"),
            "new_name": "extract.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/playlist-manager/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/development_tools/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/Redbubble_Product_Trends.csv"
            ),
            "old_name": "Redbubble_Product_Trends.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/redbubble_product.csv"
            ),
            "new_name": "redbubble_product.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/content_based_reorganization_plan.json"
            ),
            "old_name": "content_based_reorganization_plan.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/based_reorganization.json"
            ),
            "new_name": "based_reorganization.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/content_analysis_report.json"
            ),
            "old_name": "content_analysis_report.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/analysis_report.json"
            ),
            "new_name": "analysis_report.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/advanced_file_analysis.csv"
            ),
            "old_name": "advanced_file_analysis.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/advanced_analysis.csv"
            ),
            "new_name": "advanced_analysis.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/advanced_recommendations.csv"
            ),
            "old_name": "advanced_recommendations.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/advanced.csv"),
            "new_name": "advanced.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/intelligent_rename_suggestions.json"
            ),
            "old_name": "intelligent_rename_suggestions.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/intelligent_rename.json"
            ),
            "new_name": "intelligent_rename.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/python_directory_metadata.csv"
            ),
            "old_name": "python_directory_metadata.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/python_directory.csv"
            ),
            "new_name": "python_directory.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/docs-09-09-23:29.csv"
            ),
            "old_name": "docs-09-09-23:29.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/file.csv"),
            "new_name": "file.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/zip_contents_inventory.csv"
            ),
            "old_name": "zip_contents_inventory.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/zip_contents.csv"),
            "new_name": "zip_contents.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/improved_analysis.json"
            ),
            "old_name": "improved_analysis.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/improved_analysis.json"
            ),
            "new_name": "improved_analysis.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/deep_code_analysis.json"
            ),
            "old_name": "deep_code_analysis.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/deep_code.json"),
            "new_name": "deep_code.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/duplicates.csv"
            ),
            "old_name": "duplicates.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/duplicates.csv"),
            "new_name": "duplicates.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/scan_results.csv"
            ),
            "old_name": "scan_results.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/scan_results.csv"),
            "new_name": "scan_results.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/organization_recommendations.csv"
            ),
            "old_name": "organization_recommendations.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/organization.csv"),
            "new_name": "organization.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/conda_env_report.json"
            ),
            "old_name": "conda_env_report.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/conda_env.json"),
            "new_name": "conda_env.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/out_of_place_files_report.csv"
            ),
            "old_name": "out_of_place_files_report.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/out_place.csv"),
            "new_name": "out_place.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/context_fluid_analysis.json"
            ),
            "old_name": "context_fluid_analysis.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/context_fluid.json"
            ),
            "new_name": "context_fluid.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/analysis_results_1.json"
            ),
            "old_name": "analysis_results_1.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/analysis_results.json"
            ),
            "new_name": "analysis_results.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/narrative_prompt_generator_report.json"
            ),
            "old_name": "narrative_prompt_generator_report.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/narrative_prompt.json"
            ),
            "new_name": "narrative_prompt.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/python_directory_detailed_metadata.csv"
            ),
            "old_name": "python_directory_detailed_metadata.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/python_directory.csv"
            ),
            "new_name": "python_directory.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/upscaled_images_log.csv"
            ),
            "old_name": "upscaled_images_log.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/upscaled_images.csv"
            ),
            "new_name": "upscaled_images.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/requirements_analysis.json"
            ),
            "old_name": "requirements_analysis.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/requirements.json"
            ),
            "new_name": "requirements.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/script_classifications_openai.csv"
            ),
            "old_name": "script_classifications_openai.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/classifications.csv"
            ),
            "new_name": "classifications.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/test.csv"
            ),
            "old_name": "test.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/file.csv"),
            "new_name": "file.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/complete_script_map.json"
            ),
            "old_name": "complete_script_map.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/complete_map.json"
            ),
            "new_name": "complete_map.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/client_secret.json"
            ),
            "old_name": "client_secret.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/client_secret.json"
            ),
            "new_name": "client_secret.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/migration_log.json"
            ),
            "old_name": "migration_log.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/migration_log.json"
            ),
            "new_name": "migration_log.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/deep_content_analysis.json"
            ),
            "old_name": "deep_content_analysis.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/deep_analysis.json"
            ),
            "new_name": "deep_analysis.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/Python_dryrun.csv"
            ),
            "old_name": "Python_dryrun.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/python_dryrun.csv"
            ),
            "new_name": "python_dryrun.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/output.csv"
            ),
            "old_name": "output.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/file.csv"),
            "new_name": "file.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/reorganization_log.csv"
            ),
            "old_name": "reorganization_log.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/reorganization_log.csv"
            ),
            "new_name": "reorganization_log.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/priority_files.csv"
            ),
            "old_name": "priority_files.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/priority_files.csv"
            ),
            "new_name": "priority_files.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/implementation_roadmap.json"
            ),
            "old_name": "implementation_roadmap.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/implementation.json"
            ),
            "new_name": "implementation.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/analysis_results.json"
            ),
            "old_name": "analysis_results.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/analysis_results.json"
            ),
            "new_name": "analysis_results.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/intelligent_analysis.json"
            ),
            "old_name": "intelligent_analysis.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/intelligent_analysis.json"
            ),
            "new_name": "intelligent_analysis.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/dual_domain_strategy_report.json"
            ),
            "old_name": "dual_domain_strategy_report.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/dual_domain.json"
            ),
            "new_name": "dual_domain.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/trending_designs.csv"
            ),
            "old_name": "trending_designs.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/trending_designs.csv"
            ),
            "new_name": "trending_designs.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/username_strategies.csv"
            ),
            "old_name": "username_strategies.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/username_strategies.csv"
            ),
            "new_name": "username_strategies.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/smart_organization_plan.csv"
            ),
            "old_name": "smart_organization_plan.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/smart_organization.csv"
            ),
            "new_name": "smart_organization.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/cleanup_plan.json"
            ),
            "old_name": "cleanup_plan.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/cleanup_plan.json"
            ),
            "new_name": "cleanup_plan.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/intelligent_file_analysis.json"
            ),
            "old_name": "intelligent_file_analysis.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/intelligent_analysis.json"
            ),
            "new_name": "intelligent_analysis.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/advanced_content_analysis.json"
            ),
            "old_name": "advanced_content_analysis.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/advanced_analysis.json"
            ),
            "new_name": "advanced_analysis.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/script_classifications.csv"
            ),
            "old_name": "script_classifications.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/classifications.csv"
            ),
            "new_name": "classifications.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/docs-09-09-23:29_1.csv"
            ),
            "old_name": "docs-09-09-23:29_1.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/file.csv"),
            "new_name": "file.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/lerna.json"
            ),
            "old_name": "lerna.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/lerna.json"),
            "new_name": "lerna.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/content_based_migration_report.json"
            ),
            "old_name": "content_based_migration_report.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/based_migration.json"
            ),
            "new_name": "based_migration.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/code_intelligence_analysis.json"
            ),
            "old_name": "code_intelligence_analysis.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/code_intelligence.json"
            ),
            "new_name": "code_intelligence.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/ultra_advanced_analysis.json"
            ),
            "old_name": "ultra_advanced_analysis.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/ultra_advanced.json"
            ),
            "new_name": "ultra_advanced.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/analyzed_images.csv"
            ),
            "old_name": "analyzed_images.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/analyzed_images.csv"
            ),
            "new_name": "analyzed_images.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/moved_files.csv"
            ),
            "old_name": "moved_files.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/moved_files.csv"),
            "new_name": "moved_files.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/python-CONSTANT_050625.csv"
            ),
            "old_name": "python-CONSTANT_050625.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/python_050625.csv"
            ),
            "new_name": "python_050625.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/python.csv"
            ),
            "old_name": "python.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/python.csv"),
            "new_name": "python.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data/redbubble_optimization_report.json"
            ),
            "old_name": "redbubble_optimization_report.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/redbubble.json"),
            "new_name": "redbubble.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archived/organization_report.json"
            ),
            "old_name": "organization_report.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/organization_report.json"
            ),
            "new_name": "organization_report.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archived/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/seo-optimizer/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/seo-optimizer/test.csv"
            ),
            "old_name": "test.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/file.csv"),
            "new_name": "file.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/seo-optimizer/requirements_from_POD-auto.txt"
            ),
            "old_name": "requirements_from_POD-auto.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements_from.txt"
            ),
            "new_name": "requirements_from.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/seo-optimizer/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/apps/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/alfred_workflow/WORKFLOW_README.md"
            ),
            "old_name": "WORKFLOW_README.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/workflow_readme.md"
            ),
            "new_name": "workflow_readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/alfred_workflow/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/alfred_workflow/icon@2x.png"
            ),
            "old_name": "icon@2x.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/icon.png"),
            "new_name": "icon.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/misc/test_export/conversation.md.md"
            ),
            "old_name": "conversation.md.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/conversation.md"
            ),
            "new_name": "conversation.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/misc/test_export/conversation.txt.txt"
            ),
            "old_name": "conversation.txt.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/conversation_txt.txt"
            ),
            "new_name": "conversation_txt.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/misc/test_export/conversation.html.html"
            ),
            "old_name": "conversation.html.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/conversation.html"
            ),
            "new_name": "conversation.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/misc/test_export/conversation.txt_1.txt"
            ),
            "old_name": "conversation.txt_1.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/conversation_txt.txt"
            ),
            "new_name": "conversation_txt.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/misc/test_export/conversation.html_1.html"
            ),
            "old_name": "conversation.html_1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/conversation.html"
            ),
            "new_name": "conversation.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/misc/run/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/storyboarder_adaptive_setup/examples/sections.json"
            ),
            "old_name": "sections.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/sections.json"),
            "new_name": "sections.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/storyboarder_adaptive_setup/examples/tempo.json"
            ),
            "old_name": "tempo.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/tempo.json"),
            "new_name": "tempo.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/storyboarder_adaptive_setup/.lh/Makefile.json"
            ),
            "old_name": "Makefile.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/makefile.json"),
            "new_name": "makefile.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/storyboarder_adaptive_setup/projects/stormchild/stormchild_storyboard.json"
            ),
            "old_name": "stormchild_storyboard.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/stormchild.json"),
            "new_name": "stormchild.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/storyboarder_adaptive_setup/projects/stormchild/stormchild_storyboard.txt"
            ),
            "old_name": "stormchild_storyboard.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/stormchild.txt"),
            "new_name": "stormchild.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/storyboarder_adaptive_setup/projects/stormchild/stormchild_storyboard.csv"
            ),
            "old_name": "stormchild_storyboard.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/stormchild.csv"),
            "new_name": "stormchild.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/general-scripts/ascii/cat1.txt"
            ),
            "old_name": "cat1.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/cat1.txt"),
            "new_name": "cat1.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/general-scripts/ascii/cat3.txt"
            ),
            "old_name": "cat3.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/cat3.txt"),
            "new_name": "cat3.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/general-scripts/ascii/cat2.txt"
            ),
            "old_name": "cat2.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/cat2.txt"),
            "new_name": "cat2.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/general-scripts/ascii/cat6.txt"
            ),
            "old_name": "cat6.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/cat6.txt"),
            "new_name": "cat6.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/general-scripts/ascii/cat5.txt"
            ),
            "old_name": "cat5.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/cat5.txt"),
            "new_name": "cat5.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/general-scripts/ascii/buggy.txt"
            ),
            "old_name": "buggy.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/buggy.txt"),
            "new_name": "buggy.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/general-scripts/ascii/cat4.txt"
            ),
            "old_name": "cat4.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/cat4.txt"),
            "new_name": "cat4.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/general-scripts/config/settings.json"
            ),
            "old_name": "settings.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/file.json"),
            "new_name": "file.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/general-scripts/config/exclusions.json"
            ),
            "old_name": "exclusions.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/exclusions.json"),
            "new_name": "exclusions.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/general-scripts/music_project/songs_data.csv"
            ),
            "old_name": "songs_data.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/songs.csv"),
            "new_name": "songs.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/general-scripts/question/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/general-scripts/clean/image_data.txt"
            ),
            "old_name": "image_data.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/image.txt"),
            "new_name": "image.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/download-all-the-gifs/config/giphy.json"
            ),
            "old_name": "giphy.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/giphy.json"),
            "new_name": "giphy.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archive/docs/CODE_BROWSER_GUIDE.md"
            ),
            "old_name": "CODE_BROWSER_GUIDE.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/code_browser.md"
            ),
            "new_name": "code_browser.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archive/docs/FINAL_ORGANIZATION_SUMMARY.md"
            ),
            "old_name": "FINAL_ORGANIZATION_SUMMARY.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/organization_summary.md"
            ),
            "new_name": "organization_summary.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archive/docs/reorganization_plan.md"
            ),
            "old_name": "reorganization_plan.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/reorganization_plan.md"
            ),
            "new_name": "reorganization_plan.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archive/docs/DOCUMENTATION_SUMMARY.md"
            ),
            "old_name": "DOCUMENTATION_SUMMARY.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/summary.md"),
            "new_name": "summary.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archive/docs/project_analysis_report.md"
            ),
            "old_name": "project_analysis_report.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/project_analysis.md"
            ),
            "new_name": "project_analysis.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archive/docs/DOCUMENTATION_SETUP_GUIDE.md"
            ),
            "old_name": "DOCUMENTATION_SETUP_GUIDE.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/guide.md"),
            "new_name": "guide.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archive/docs/COMPREHENSIVE_README.md"
            ),
            "old_name": "COMPREHENSIVE_README.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/comprehensive_readme.md"
            ),
            "new_name": "comprehensive_readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archive/docs/xAI-Setup-Guide.md"
            ),
            "old_name": "xAI-Setup-Guide.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/xai_guide.md"
            ),
            "new_name": "xai_guide.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archive/docs/INTELLIGENT_SETUP_ANALYSIS.md"
            ),
            "old_name": "INTELLIGENT_SETUP_ANALYSIS.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/intelligent_analysis.md"
            ),
            "new_name": "intelligent_analysis.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archive/docs/README_MEDIUM_AUTOMATION.md"
            ),
            "old_name": "README_MEDIUM_AUTOMATION.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/readme_medium.md"
            ),
            "new_name": "readme_medium.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archive/docs/AGENTS.md"
            ),
            "old_name": "AGENTS.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/agents.md"),
            "new_name": "agents.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archive/docs/NAVIGATION_GUIDE.md"
            ),
            "old_name": "NAVIGATION_GUIDE.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/navigation_guide.md"
            ),
            "new_name": "navigation_guide.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archive/docs/FORMATTING_IMPROVEMENTS.md"
            ),
            "old_name": "FORMATTING_IMPROVEMENTS.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/formatting.md"
            ),
            "new_name": "formatting.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archive/docs/CONTENT_BASED_ORGANIZATION_SUMMARY.md"
            ),
            "old_name": "CONTENT_BASED_ORGANIZATION_SUMMARY.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/based_organization.md"
            ),
            "new_name": "based_organization.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/Assets.xcassets/icon-play.imageset/Contents.json"
            ),
            "old_name": "Contents.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/contents.json"),
            "new_name": "contents.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/Assets.xcassets/source_wrap_hint.imageset/Contents.json"
            ),
            "old_name": "Contents.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/contents.json"),
            "new_name": "contents.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/Assets.xcassets/AppIcon.appiconset/Contents.json"
            ),
            "old_name": "Contents.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/contents.json"),
            "new_name": "contents.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/Assets.xcassets/icon-chess.imageset/Contents.json"
            ),
            "old_name": "Contents.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/contents.json"),
            "new_name": "contents.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/old_dirs/reddit-text-extract/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/old_dirs/learning/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/old_dirs/installation/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/old_dirs/intelligent_articles/intelligent_article.html"
            ),
            "old_name": "intelligent_article.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/intelligent_article.html"
            ),
            "new_name": "intelligent_article.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/old_dirs/intelligent_articles/intelligent_analysis.json"
            ),
            "old_name": "intelligent_analysis.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/intelligent_analysis.json"
            ),
            "new_name": "intelligent_analysis.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/old_dirs/intelligent_articles/intelligent_summary.csv"
            ),
            "old_name": "intelligent_summary.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/intelligent_summary.csv"
            ),
            "new_name": "intelligent_summary.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/old_dirs/logs/jupyter.log"
            ),
            "old_name": "jupyter.log",
            "new_path": PosixPath(str(Path.home()) + "/Documents/logs/jupyter.log"),
            "new_name": "jupyter.log",
            "extension": ".log",
            "reason": "Move .log file to logs directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/old_dirs/Reddit-Tiktok-Video-Bot/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/old_dirs/Reddit-Tiktok-Video-Bot/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/old_dirs/medium_articles/medium_article.html"
            ),
            "old_name": "medium_article.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/medium_article.html"
            ),
            "new_name": "medium_article.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/old_dirs/medium_articles/article_data.json"
            ),
            "old_name": "article_data.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/article.json"),
            "new_name": "article.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/old_dirs/medium_articles/article_metrics.csv"
            ),
            "old_name": "article_metrics.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/article_metrics.csv"
            ),
            "new_name": "article_metrics.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/old_dirs/medium_articles/formatted_article_data.json"
            ),
            "old_name": "formatted_article_data.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/formatted_article.json"
            ),
            "new_name": "formatted_article.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/old_dirs/medium_articles/formatted_medium_article.html"
            ),
            "old_name": "formatted_medium_article.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/formatted_medium.html"
            ),
            "new_name": "formatted_medium.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/old_dirs/medium_articles/formatted_article_metrics.csv"
            ),
            "old_name": "formatted_article_metrics.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/formatted_article.csv"
            ),
            "new_name": "formatted_article.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/old_dirs/ISSUE_TEMPLATE/bug_report.md"
            ),
            "old_name": "bug_report.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/bug_report.md"
            ),
            "new_name": "bug_report.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/old_dirs/ISSUE_TEMPLATE/custom.md"
            ),
            "old_name": "custom.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/file.md"),
            "new_name": "file.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/old_dirs/ISSUE_TEMPLATE/question-others.md"
            ),
            "old_name": "question-others.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/question_others.md"
            ),
            "new_name": "question_others.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/old_dirs/ISSUE_TEMPLATE/question.md"
            ),
            "old_name": "question.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/question.md"),
            "new_name": "question.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/old_dirs/photoshop-mockup-automation/readme.md"
            ),
            "old_name": "readme.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data-analyzer/analyzer_prompt-trans/README_FIX.md"
            ),
            "old_name": "README_FIX.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/readme_fix.md"
            ),
            "new_name": "readme_fix.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data-analyzer/refresh_keys_tool/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data-analyzer/functional_analysis/functional_files.csv"
            ),
            "old_name": "functional_files.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/functional_files.csv"
            ),
            "new_name": "functional_files.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data-analyzer/functional_analysis/functional_summary.csv"
            ),
            "old_name": "functional_summary.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/functional_summary.csv"
            ),
            "new_name": "functional_summary.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data-analyzer/functional_analysis/functional_analysis.json"
            ),
            "old_name": "functional_analysis.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/functional_analysis.json"
            ),
            "new_name": "functional_analysis.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data-analyzer/core_ai_analysis/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data-analyzer/data/files_data.json"
            ),
            "old_name": "files_data.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/files.json"),
            "new_name": "files.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data-analyzer/comparison_analysis/comparison_analysis.json"
            ),
            "old_name": "comparison_analysis.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/comparison_analysis.json"
            ),
            "new_name": "comparison_analysis.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data-analyzer/comparison_analysis/comparison_summary.csv"
            ),
            "old_name": "comparison_summary.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/comparison_summary.csv"
            ),
            "new_name": "comparison_summary.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/data-analyzer/comparison_analysis/detailed_comparison_report.html"
            ),
            "old_name": "detailed_comparison_report.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/detailed_comparison.html"
            ),
            "new_name": "detailed_comparison.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/utilities/03_utilities/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/utilities/03_utilities/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/utilities/06_utilities/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/archived/08_archived/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/legacy_categories/apps/editor/tuidoc.config.json"
            ),
            "old_name": "tuidoc.config.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/tuidoc.json"),
            "new_name": "tuidoc.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/json_tools/carbons/carbon-now-d9CesFCEy5.png"
            ),
            "old_name": "carbon-now-d9CesFCEy5.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/carbon_now.png"
            ),
            "new_name": "carbon_now.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/json_tools/carbons/carbon-now-53kvVbA6A-.png"
            ),
            "old_name": "carbon-now-53kvVbA6A-.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/carbon_now.png"
            ),
            "new_name": "carbon_now.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/dev_tools/editors/tui_editor/docs/v3.0-migration-guide-ko.md"
            ),
            "old_name": "v3.0-migration-guide-ko.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/migration_guide.md"
            ),
            "new_name": "migration_guide.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/web_tools/gif_downloader/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/data_analyzers/analysis_artifacts/reorganization_map.csv.csv"
            ),
            "old_name": "reorganization_map.csv.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/reorganization_map.csv"
            ),
            "new_name": "reorganization_map.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/data_analyzers/analysis_artifacts/processed_data_1.json"
            ),
            "old_name": "processed_data_1.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/processed.json"),
            "new_name": "processed.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/data_analyzers/analysis_artifacts/context_fluid_map.csv.csv"
            ),
            "old_name": "context_fluid_map.csv.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/context_fluid.csv"
            ),
            "new_name": "context_fluid.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/data_analyzers/analysis_artifacts/analysis_results.json"
            ),
            "old_name": "analysis_results.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/analysis_results.json"
            ),
            "new_name": "analysis_results.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/data_analyzers/analysis_artifacts/processed_data.json"
            ),
            "old_name": "processed_data.json",
            "new_path": PosixPath(str(Path.home()) + "/Documents/json/processed.json"),
            "new_name": "processed.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/file_organizers/file_organization/tools/prompt_pipeline/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/file_organizers/file_organization/tools/voice_assistant/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/file_organizers/file_organization/tools/opus_clip/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/file_organizers/file_organization/tools/opus_clip/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/file_organizers/file_organization/legacy_categories/ai-text-generator/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/file_organizers/file_organization/legacy_categories/ai-text-generator/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/file_organizers/file_organization/legacy_categories/ai-image-generator/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/file_organizers/file_organization/legacy_categories/ai-image-generator/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/file_organizers/file_organization/legacy_categories/ai-chatbot/AI-CLI-Quick-Reference.md"
            ),
            "old_name": "AI-CLI-Quick-Reference.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/cli_quick.md"
            ),
            "new_name": "cli_quick.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/file_organizers/file_organization/legacy_categories/ai-chatbot/api_env_setup_2_1 1.html"
            ),
            "old_name": "api_env_setup_2_1 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/api_env.html"),
            "new_name": "api_env.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/file_organizers/file_organization/legacy_categories/ai-chatbot/Ai-cLi.zip"
            ),
            "old_name": "Ai-cLi.zip",
            "new_path": PosixPath(str(Path.home()) + "/Documents/archives/cli.zip"),
            "new_name": "cli.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/file_organizers/file_organization/legacy_categories/ai-chatbot/AI-CLI-README.md"
            ),
            "old_name": "AI-CLI-README.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/cli_readme.md"
            ),
            "new_name": "cli_readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/file_organizers/file_organization/legacy_categories/ai-chatbot/api-selector.html"
            ),
            "old_name": "api-selector.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/api_selector.html"
            ),
            "new_name": "api_selector.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/DATA_UTILITIES/file_organizers/file_organization/legacy_categories/ai-chatbot/api-key-setup.html"
            ),
            "old_name": "api-key-setup.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/api_key.html"),
            "new_name": "api_key.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/clean/og/config.py.md/config.html"
            ),
            "old_name": "config.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/file.html"),
            "new_name": "file.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/gallery/simple_gallery/waLL-art.md"
            ),
            "old_name": "waLL-art.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/wall_art.md"),
            "new_name": "wall_art.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/image-resizer/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/Drive-image-link-converter/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/video-downloader/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/video-downloader/yt-dlp.md"
            ),
            "old_name": "yt-dlp.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/dlp.md"),
            "new_name": "dlp.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/video-downloader/youtube-audio-playlist-ui.zip"
            ),
            "old_name": "youtube-audio-playlist-ui.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/youtube_audio.zip"
            ),
            "new_name": "youtube_audio.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/video-downloader/README_from_Tiktok-Trending-Data-Scraper.md"
            ),
            "old_name": "README_from_Tiktok-Trending-Data-Scraper.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/readme_from.md"
            ),
            "new_name": "readme_from.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/video-downloader/YouTubeBulkUpload-v0.3.4-Windows-GUI-Example.png"
            ),
            "old_name": "YouTubeBulkUpload-v0.3.4-Windows-GUI-Example.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/youtubebulkupload.png"
            ),
            "new_name": "youtubebulkupload.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/video-downloader/Yt-AutoUpload - Auto.csv"
            ),
            "old_name": "Yt-AutoUpload - Auto.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/autoupload_auto.csv"
            ),
            "new_name": "autoupload_auto.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/audio-converter/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/image-converter/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/upscaler/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/upscaler/requirements_from_upscale-python.txt"
            ),
            "old_name": "requirements_from_upscale-python.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements_from.txt"
            ),
            "new_name": "requirements_from.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/video-generator/LICENSE.md"
            ),
            "old_name": "LICENSE.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/license.md"),
            "new_name": "license.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/video-generator/requirements_from_redditVideoGenerator.txt"
            ),
            "old_name": "requirements_from_redditVideoGenerator.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/video-generator/README_from_tiktok-generator.md"
            ),
            "old_name": "README_from_tiktok-generator.md",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/markdown/readme_from.md"
            ),
            "new_name": "readme_from.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/video-generator/readme.md"
            ),
            "old_name": "readme.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/video-generator/requirements_from_Automatic-Video-Generator-for-youtube.txt"
            ),
            "old_name": "requirements_from_Automatic-Video-Generator-for-youtube.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements_from.txt"
            ),
            "new_name": "requirements_from.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/video-generator/requirements_from_RedditVideoMakerBot-master.txt"
            ),
            "old_name": "requirements_from_RedditVideoMakerBot-master.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements_from.txt"
            ),
            "new_name": "requirements_from.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/video-generator/client_secrets.json"
            ),
            "old_name": "client_secrets.json",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/json/client_secrets.json"
            ),
            "new_name": "client_secrets.json",
            "extension": ".json",
            "reason": "Move .json file to json directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/images/k.png"
            ),
            "old_name": "k.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/file.png"),
            "new_name": "file.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/images/carbon copy.png"
            ),
            "old_name": "carbon copy.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/carbon.png"),
            "new_name": "carbon.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/images/carbon.png"
            ),
            "old_name": "carbon.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/carbon.png"),
            "new_name": "carbon.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/images/Darker.png"
            ),
            "old_name": "Darker.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/darker.png"),
            "new_name": "darker.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/images/carbon (2).png"
            ),
            "old_name": "carbon (2).png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/carbon.png"),
            "new_name": "carbon.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/images/300dpi_carbon (2).png"
            ),
            "old_name": "300dpi_carbon (2).png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/300dpi_carbon.png"
            ),
            "new_name": "300dpi_carbon.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/images/300dpi_carbon (1).png"
            ),
            "old_name": "300dpi_carbon (1).png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/300dpi_carbon.png"
            ),
            "new_name": "300dpi_carbon.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/images/carbon (1).png"
            ),
            "old_name": "carbon (1).png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/carbon.png"),
            "new_name": "carbon.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/images/300dpi_myDark.png"
            ),
            "old_name": "300dpi_myDark.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/300dpi_mydark.png"
            ),
            "new_name": "300dpi_mydark.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/images/contact_sheet.jpg"
            ),
            "old_name": "contact_sheet.jpg",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/contact_sheet.jpg"
            ),
            "new_name": "contact_sheet.jpg",
            "extension": ".jpg",
            "reason": "Move .jpg file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/images/300dpi_300dpi_carbon.png"
            ),
            "old_name": "300dpi_300dpi_carbon.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/300dpi_300dpi.png"
            ),
            "new_name": "300dpi_300dpi.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/images/myDark.png"
            ),
            "old_name": "myDark.png",
            "new_path": PosixPath(str(Path.home()) + "/Documents/images/mydark.png"),
            "new_name": "mydark.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/images/carbon_just_black_quiz20.png"
            ),
            "old_name": "carbon_just_black_quiz20.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/carbon_just.png"
            ),
            "new_name": "carbon_just.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/text-to-speech/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/video-converter/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/AI2image 4c6dcee00ae54c398701ccbdedadeea1 1.html"
            ),
            "old_name": "AI2image 4c6dcee00ae54c398701ccbdedadeea1 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/ai2image.html"),
            "new_name": "ai2image.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Prompt 30 63fe27160f484af895bf6b97c93b91dc.html"
            ),
            "old_name": "Prompt 30 63fe27160f484af895bf6b97c93b91dc.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/prompt.html"),
            "new_name": "prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Untitled 15336221d8b281fb9a20e089e5c86ed6.html"
            ),
            "old_name": "Untitled 15336221d8b281fb9a20e089e5c86ed6.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/untitled.html"),
            "new_name": "untitled.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Social Media Assistant 5419a9be371843a99bc176e5c2279c1b.html"
            ),
            "old_name": "Social Media Assistant 5419a9be371843a99bc176e5c2279c1b.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/social_media.html"
            ),
            "new_name": "social_media.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Libraire 94413d2e35454453a88281092a354db7 1.html"
            ),
            "old_name": "Libraire 94413d2e35454453a88281092a354db7 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/libraire.html"),
            "new_name": "libraire.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Arti pics f58b4cb05ce5433a9d439dc9880a0caa 1.html"
            ),
            "old_name": "Arti pics f58b4cb05ce5433a9d439dc9880a0caa 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/arti_pics.html"),
            "new_name": "arti_pics.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/typo-6 1.html"
            ),
            "old_name": "typo-6 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/typo.html"),
            "new_name": "typo.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/The-Art-of-Midjourney-AI-cb0ee2a8f5d84d86a985f8906d637ccc.html"
            ),
            "old_name": "The-Art-of-Midjourney-AI-cb0ee2a8f5d84d86a985f8906d637ccc.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/the_art.html"),
            "new_name": "the_art.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Fantasy-Enchanted-Forest-Digital-Papers-Graphic-by-67a0f94d51b14773a838ad2135728582.html"
            ),
            "old_name": "Fantasy-Enchanted-Forest-Digital-Papers-Graphic-by-67a0f94d51b14773a838ad2135728582.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/fantasy_enchanted.html"
            ),
            "new_name": "fantasy_enchanted.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/meal_request 2.html"
            ),
            "old_name": "meal_request 2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/meal_request.html"
            ),
            "new_name": "meal_request.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Nostalgia Photo 0bcce19532ff4a97aa77c105df7aed2e 1.html"
            ),
            "old_name": "Nostalgia Photo 0bcce19532ff4a97aa77c105df7aed2e 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/nostalgia_photo.html"
            ),
            "new_name": "nostalgia_photo.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/refind-img-generation 2.html"
            ),
            "old_name": "refind-img-generation 2.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/refind_img.html"),
            "new_name": "refind_img.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/DaLLe-NewPrompt 2.html"
            ),
            "old_name": "DaLLe-NewPrompt 2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/dalle_newprompt.html"
            ),
            "new_name": "dalle_newprompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Fun Tools e46d44efa2eb488987e7511103b97870.html"
            ),
            "old_name": "Fun Tools e46d44efa2eb488987e7511103b97870.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/fun_tools.html"),
            "new_name": "fun_tools.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Palette 15936221d8b2813786cdec9c1a06a448.html"
            ),
            "old_name": "Palette 15936221d8b2813786cdec9c1a06a448.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/palette.html"),
            "new_name": "palette.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Nostalgia Photo 2a9f9d86a2fd41e68fab940bacdc6ce8.html"
            ),
            "old_name": "Nostalgia Photo 2a9f9d86a2fd41e68fab940bacdc6ce8.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/nostalgia_photo.html"
            ),
            "new_name": "nostalgia_photo.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/betterContentScriptPopup.html"
            ),
            "old_name": "betterContentScriptPopup.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/bettercontentscriptpopup.html"
            ),
            "new_name": "bettercontentscriptpopup.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Topaz Photo AI 13b8381d9908461c98268c197ca699b2 1.html"
            ),
            "old_name": "Topaz Photo AI 13b8381d9908461c98268c197ca699b2 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/topaz_photo.html"
            ),
            "new_name": "topaz_photo.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Untitled 15336221d8b281c498d8d07c4f15d47a.html"
            ),
            "old_name": "Untitled 15336221d8b281c498d8d07c4f15d47a.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/untitled.html"),
            "new_name": "untitled.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/OneTabShared tabs ba2dbf7b50a14268bb9293376ad52ef3.html"
            ),
            "old_name": "OneTabShared tabs ba2dbf7b50a14268bb9293376ad52ef3.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/onetabshared_tabs.html"
            ),
            "new_name": "onetabshared_tabs.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/deep-analysis-seo-improvements.html"
            ),
            "old_name": "deep-analysis-seo-improvements.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/deep_analysis.html"
            ),
            "new_name": "deep_analysis.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/disco6.html"
            ),
            "old_name": "disco6.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/disco6.html"),
            "new_name": "disco6.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Mod1ITEServerInstructions 1.html"
            ),
            "old_name": "Mod1ITEServerInstructions 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/mod1iteserverinstructions.html"
            ),
            "new_name": "mod1iteserverinstructions.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Raccoon Image Prompts (3) 16f36221d8b281bc9950e1cc3669fcb2.html"
            ),
            "old_name": "Raccoon Image Prompts (3) 16f36221d8b281bc9950e1cc3669fcb2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/raccoon_image.html"
            ),
            "new_name": "raccoon_image.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/tips 10.html"
            ),
            "old_name": "tips 10.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/tips.html"),
            "new_name": "tips.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Best-AI-Tools-7cf54c1fdd3149b6a868a84f74403450.html"
            ),
            "old_name": "Best-AI-Tools-7cf54c1fdd3149b6a868a84f74403450.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/best_tools.html"),
            "new_name": "best_tools.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Radiant Photo e496d6f155c148c9b7bf5b389eea827a 1.html"
            ),
            "old_name": "Radiant Photo e496d6f155c148c9b7bf5b389eea827a 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/radiant_photo.html"
            ),
            "new_name": "radiant_photo.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Image Editing 682d6f8e245348068be4de155a243c3f 1.html"
            ),
            "old_name": "Image Editing 682d6f8e245348068be4de155a243c3f 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/image_editing.html"
            ),
            "new_name": "image_editing.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/DallE-2 055150857ef9442fb2570185792286ad.html"
            ),
            "old_name": "DallE-2 055150857ef9442fb2570185792286ad.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/dalle.html"),
            "new_name": "dalle.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/dark 1.html"
            ),
            "old_name": "dark 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/dark.html"),
            "new_name": "dark.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/index2_vibrant.html"
            ),
            "old_name": "index2_vibrant.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/index2_vibrant.html"
            ),
            "new_name": "index2_vibrant.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Midjourney Prompt Organizer for Notion Graphic by  979ac0ba2b9543d3ba74352ed0ae1a34.html"
            ),
            "old_name": "Midjourney Prompt Organizer for Notion Graphic by  979ac0ba2b9543d3ba74352ed0ae1a34.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/midjourney_prompt.html"
            ),
            "new_name": "midjourney_prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/I’m Not a Grinch, I’m Just Selectively Festive Gra dd033029b23943b9a625aeac470618c2.html"
            ),
            "old_name": "I’m Not a Grinch, I’m Just Selectively Festive Gra dd033029b23943b9a625aeac470618c2.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/not_grinch.html"),
            "new_name": "not_grinch.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/formy.html"
            ),
            "old_name": "formy.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/formy.html"),
            "new_name": "formy.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/email 1.html"
            ),
            "old_name": "email 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/email.html"),
            "new_name": "email.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/ave this Text 1 Select Text or Image from above 2  10136221d8b28169be6af1c0e8315fbf.html"
            ),
            "old_name": "ave this Text 1 Select Text or Image from above 2  10136221d8b28169be6af1c0e8315fbf.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/ave_this.html"),
            "new_name": "ave_this.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/cover2.html"
            ),
            "old_name": "cover2.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/cover2.html"),
            "new_name": "cover2.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/index_3_column 13.html"
            ),
            "old_name": "index_3_column 13.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/index_column.html"
            ),
            "new_name": "index_column.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Untitled 15136221d8b2805e8007c60cbeeb9347.html"
            ),
            "old_name": "Untitled 15136221d8b2805e8007c60cbeeb9347.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/untitled.html"),
            "new_name": "untitled.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/xray 1.html"
            ),
            "old_name": "xray 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/xray.html"),
            "new_name": "xray.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Untitled 15136221d8b280ef8339f5f0e185f4c3.html"
            ),
            "old_name": "Untitled 15136221d8b280ef8339f5f0e185f4c3.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/untitled.html"),
            "new_name": "untitled.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/File-Juicer---Extract-or-Recover-Photos-from-Files-17f4e55fc7434df88bd8f1f030e33e80.html"
            ),
            "old_name": "File-Juicer---Extract-or-Recover-Photos-from-Files-17f4e55fc7434df88bd8f1f030e33e80.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/juicer_extract.html"
            ),
            "new_name": "juicer_extract.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/form.html"
            ),
            "old_name": "form.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/form.html"),
            "new_name": "form.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Funny Christmas SVG Quotes Bundle Graphic by Regul f56fa1546a2e4b14a98558eeca99a469.html"
            ),
            "old_name": "Funny Christmas SVG Quotes Bundle Graphic by Regul f56fa1546a2e4b14a98558eeca99a469.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/funny_christmas.html"
            ),
            "new_name": "funny_christmas.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Mysterious Dancer 25637733ae8d4c06af0b0089ecbfa916.html"
            ),
            "old_name": "Mysterious Dancer 25637733ae8d4c06af0b0089ecbfa916.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/mysterious_dancer.html"
            ),
            "new_name": "mysterious_dancer.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/- Debunking the Mayan Calendar Myths A comprehensi 15336221d8b281ad99e3cc6dc2e09ecf.html"
            ),
            "old_name": "- Debunking the Mayan Calendar Myths A comprehensi 15336221d8b281ad99e3cc6dc2e09ecf.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/debunking_the.html"
            ),
            "new_name": "debunking_the.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/snaps 2.html"
            ),
            "old_name": "snaps 2.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/snaps.html"),
            "new_name": "snaps.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/drop.html"
            ),
            "old_name": "drop.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/drop.html"),
            "new_name": "drop.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/character_portraits.html"
            ),
            "old_name": "character_portraits.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/character_portraits.html"
            ),
            "new_name": "character_portraits.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/typo-dalle.html"
            ),
            "old_name": "typo-dalle.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/typo_dalle.html"),
            "new_name": "typo_dalle.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/discography 1.html"
            ),
            "old_name": "discography 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/discography.html"
            ),
            "new_name": "discography.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/discography-test 1.html"
            ),
            "old_name": "discography-test 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/discography.html"
            ),
            "new_name": "discography.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Palette 15936221d8b2815a8bc6f681f8e7ace5.html"
            ),
            "old_name": "Palette 15936221d8b2815a8bc6f681f8e7ace5.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/palette.html"),
            "new_name": "palette.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Your Notion Notes 4e9eca4b802941ceb26ab9d39d7b35a0 1.html"
            ),
            "old_name": "Your Notion Notes 4e9eca4b802941ceb26ab9d39d7b35a0 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/your_notion.html"
            ),
            "new_name": "your_notion.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Unrealme 7a99c508ed2843228c0ecfcdd58ac362 1.html"
            ),
            "old_name": "Unrealme 7a99c508ed2843228c0ecfcdd58ac362 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/unrealme.html"),
            "new_name": "unrealme.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Funny Sarcastic Mug Sublimation Bundle Graphic by  36f981b342f149bcaa00a1cd6c48f62c.html"
            ),
            "old_name": "Funny Sarcastic Mug Sublimation Bundle Graphic by  36f981b342f149bcaa00a1cd6c48f62c.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/funny_sarcastic.html"
            ),
            "new_name": "funny_sarcastic.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/OS fb15e24924d146e8bb8351c872492755.html"
            ),
            "old_name": "OS fb15e24924d146e8bb8351c872492755.html",
            "new_path": PosixPath(
                str(Path.home())
                + "/Documents/html/fb15e24924d146e8bb8351c872492755.html"
            ),
            "new_name": "fb15e24924d146e8bb8351c872492755.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/gallery 4.html"
            ),
            "old_name": "gallery 4.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/gallery.html"),
            "new_name": "gallery.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/YouTube Shorts Content GeneratorTrashCat Origin 17036221d8b281eb9bd8f91deb651988.html"
            ),
            "old_name": "YouTube Shorts Content GeneratorTrashCat Origin 17036221d8b281eb9bd8f91deb651988.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/youtube_shorts.html"
            ),
            "new_name": "youtube_shorts.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/avatar_arts_music_analytics_hub.html"
            ),
            "old_name": "avatar_arts_music_analytics_hub.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/avatar_arts.html"
            ),
            "new_name": "avatar_arts.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Stock AI 9b0fdb4497aa4beca7d1047e6e53ceef.html"
            ),
            "old_name": "Stock AI 9b0fdb4497aa4beca7d1047e6e53ceef.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/stock.html"),
            "new_name": "stock.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/QuickTools by Picsart b28007a26ac34511b9e775941a9b740c.html"
            ),
            "old_name": "QuickTools by Picsart b28007a26ac34511b9e775941a9b740c.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/quicktools_picsart.html"
            ),
            "new_name": "quicktools_picsart.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Funny Gingerbread Nurse Christmas PNG Graphic by T 95cfecd23cef437285d717242e660937.html"
            ),
            "old_name": "Funny Gingerbread Nurse Christmas PNG Graphic by T 95cfecd23cef437285d717242e660937.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/funny_gingerbread.html"
            ),
            "new_name": "funny_gingerbread.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Your Saved Images(NotionNotes) 10136221d8b281f6a4cef1cfafa579f5 1.html"
            ),
            "old_name": "Your Saved Images(NotionNotes) 10136221d8b281f6a4cef1cfafa579f5 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/your_saved.html"),
            "new_name": "your_saved.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/bio.html"
            ),
            "old_name": "bio.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/bio.html"),
            "new_name": "bio.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Christmas Bundle Png,Merry Christmas Png Graphic b 59e8199e7f5849138e19a83627dacbb9.html"
            ),
            "old_name": "Christmas Bundle Png,Merry Christmas Png Graphic b 59e8199e7f5849138e19a83627dacbb9.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/christmas_bundle.html"
            ),
            "new_name": "christmas_bundle.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/art 2.html"
            ),
            "old_name": "art 2.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/art.html"),
            "new_name": "art.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Untitled 15136221d8b280e98916cc28011401a0.html"
            ),
            "old_name": "Untitled 15136221d8b280e98916cc28011401a0.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/untitled.html"),
            "new_name": "untitled.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Stable Diffusion Reimagine 15936221d8b281b0ae48dafd21594599.html"
            ),
            "old_name": "Stable Diffusion Reimagine 15936221d8b281b0ae48dafd21594599.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/stable_diffusion.html"
            ),
            "new_name": "stable_diffusion.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/gear 1.html"
            ),
            "old_name": "gear 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/gear.html"),
            "new_name": "gear.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/index2_enhanced.html"
            ),
            "old_name": "index2_enhanced.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/index2_enhanced.html"
            ),
            "new_name": "index2_enhanced.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Green Screen AI 0844b6dd784549e2a3e285636b88f0a9 1.html"
            ),
            "old_name": "Green Screen AI 0844b6dd784549e2a3e285636b88f0a9 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/green_screen.html"
            ),
            "new_name": "green_screen.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/NVIDIA Canvas 15936221d8b28129a5f2c1646361e153.html"
            ),
            "old_name": "NVIDIA Canvas 15936221d8b28129a5f2c1646361e153.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/nvidia_canvas.html"
            ),
            "new_name": "nvidia_canvas.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Video Tools 15936221d8b2817b8074e69cd969f4c7.html"
            ),
            "old_name": "Video Tools 15936221d8b2817b8074e69cd969f4c7.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/video_tools.html"
            ),
            "new_name": "video_tools.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/HairstyleAI e704799aca014ebb9d7a4d8794b52312 1.html"
            ),
            "old_name": "HairstyleAI e704799aca014ebb9d7a4d8794b52312 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/hairstyleai.html"
            ),
            "new_name": "hairstyleai.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Listings — MyDesigns io c876749600594e278fa35edf026061cb.html"
            ),
            "old_name": "Listings — MyDesigns io c876749600594e278fa35edf026061cb.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/listings_mydesigns.html"
            ),
            "new_name": "listings_mydesigns.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/me 3.html"
            ),
            "old_name": "me 3.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/file.html"),
            "new_name": "file.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/pdf 1.html"
            ),
            "old_name": "pdf 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/pdf.html"),
            "new_name": "pdf.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Customizable Ornaments Printify 884275252ad14d00b77a26e7436d5099.html"
            ),
            "old_name": "Customizable Ornaments Printify 884275252ad14d00b77a26e7436d5099.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/customizable.html"
            ),
            "new_name": "customizable.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Canva Text to Image 01d4e65e4ae3494a8a186091ac330878 1.html"
            ),
            "old_name": "Canva Text to Image 01d4e65e4ae3494a8a186091ac330878 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/canva_image.html"
            ),
            "new_name": "canva_image.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Nyx 5412bdf7641e4bdd9ee36fbd453fcc20.html"
            ),
            "old_name": "Nyx 5412bdf7641e4bdd9ee36fbd453fcc20.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/nyx.html"),
            "new_name": "nyx.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/photoshop-shortcuts.html"
            ),
            "old_name": "photoshop-shortcuts.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/photoshop_shortcuts.html"
            ),
            "new_name": "photoshop_shortcuts.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Anti-Valentine's_Raccoon_Designs2 2.html"
            ),
            "old_name": "Anti-Valentine's_Raccoon_Designs2 2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/anti_valentine.html"
            ),
            "new_name": "anti_valentine.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Perfectly Clear Video 1f0c92c1fab8448489e53eb20191b48a 1.html"
            ),
            "old_name": "Perfectly Clear Video 1f0c92c1fab8448489e53eb20191b48a 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/perfectly_clear.html"
            ),
            "new_name": "perfectly_clear.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/L1 d370314bc19e4462b8d1c53d2ae88fa5.html"
            ),
            "old_name": "L1 d370314bc19e4462b8d1c53d2ae88fa5.html",
            "new_path": PosixPath(
                str(Path.home())
                + "/Documents/html/d370314bc19e4462b8d1c53d2ae88fa5.html"
            ),
            "new_name": "d370314bc19e4462b8d1c53d2ae88fa5.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/notion101.html"
            ),
            "old_name": "notion101.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/notion101.html"),
            "new_name": "notion101.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/FFmpeg_MP4_to_MP3_Conversion.html"
            ),
            "old_name": "FFmpeg_MP4_to_MP3_Conversion.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/ffmpeg_mp4.html"),
            "new_name": "ffmpeg_mp4.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Palette fm 7d9515e8eff544e0ace90c20de5186fb.html"
            ),
            "old_name": "Palette fm 7d9515e8eff544e0ace90c20de5186fb.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/palette.html"),
            "new_name": "palette.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Lychee Spherical Chair 659767259896459eb02d08d6e917b869.html"
            ),
            "old_name": "Lychee Spherical Chair 659767259896459eb02d08d6e917b869.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/lychee_spherical.html"
            ),
            "new_name": "lychee_spherical.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Updated_Narrative_Script_with_New_Section_2 2.html"
            ),
            "old_name": "Updated_Narrative_Script_with_New_Section_2 2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/updated_narrative.html"
            ),
            "new_name": "updated_narrative.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/L3 8a340750421045d3a389cf39a7d45e90.html"
            ),
            "old_name": "L3 8a340750421045d3a389cf39a7d45e90.html",
            "new_path": PosixPath(
                str(Path.home())
                + "/Documents/html/8a340750421045d3a389cf39a7d45e90.html"
            ),
            "new_name": "8a340750421045d3a389cf39a7d45e90.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/calories 7.html"
            ),
            "old_name": "calories 7.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/calories.html"),
            "new_name": "calories.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/PhotoAI 544d5a5c7909446cb7878cc3d03b5b97.html"
            ),
            "old_name": "PhotoAI 544d5a5c7909446cb7878cc3d03b5b97.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/photoai.html"),
            "new_name": "photoai.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Personalized Christmas Ball Ornament Glossy with G 68ac4fe9d17b4f2bbc60ef8275976602.html"
            ),
            "old_name": "Personalized Christmas Ball Ornament Glossy with G 68ac4fe9d17b4f2bbc60ef8275976602.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/personalized.html"
            ),
            "new_name": "personalized.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Image Tools 15936221d8b281ba8732fffc846ae604.html"
            ),
            "old_name": "Image Tools 15936221d8b281ba8732fffc846ae604.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/image_tools.html"
            ),
            "new_name": "image_tools.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Image Cleaner 15936221d8b28118b46dd39273fb843c.html"
            ),
            "old_name": "Image Cleaner 15936221d8b28118b46dd39273fb843c.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/image_cleaner.html"
            ),
            "new_name": "image_cleaner.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Prompt 62 a4bd3e7b01564907b5f7e2bd24bef854.html"
            ),
            "old_name": "Prompt 62 a4bd3e7b01564907b5f7e2bd24bef854.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/prompt.html"),
            "new_name": "prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/vid.html"
            ),
            "old_name": "vid.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/vid.html"),
            "new_name": "vid.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Awesome_Prompts.html"
            ),
            "old_name": "Awesome_Prompts.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/awesome_prompts.html"
            ),
            "new_name": "awesome_prompts.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/gall.html"
            ),
            "old_name": "gall.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/gall.html"),
            "new_name": "gall.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/RestorePhotos 2ebf4b38518d4b0bb92bfe293bac6fb6 1.html"
            ),
            "old_name": "RestorePhotos 2ebf4b38518d4b0bb92bfe293bac6fb6 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/restorephotos.html"
            ),
            "new_name": "restorephotos.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Home Ornaments for Decoration Printify 293342d6a95545aa94313e9acda9bfae.html"
            ),
            "old_name": "Home Ornaments for Decoration Printify 293342d6a95545aa94313e9acda9bfae.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/home_ornaments.html"
            ),
            "new_name": "home_ornaments.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Narrative_Image_Generation_Guide_for_DALL-E_Usage_(YouTube_Shorts_Version)_In_each_image_generation_request_using_D 1.html"
            ),
            "old_name": "Narrative_Image_Generation_Guide_for_DALL-E_Usage_(YouTube_Shorts_Version)_In_each_image_generation_request_using_D 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/narrative_image.html"
            ),
            "new_name": "narrative_image.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Detect GPT 0bb42991d2bb49cf86f9c344d76cfea8 1.html"
            ),
            "old_name": "Detect GPT 0bb42991d2bb49cf86f9c344d76cfea8 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/detect_gpt.html"),
            "new_name": "detect_gpt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Sarcastic Face 3D Mug Wrap Bundle Graphic by Panda 1a62630a8a1e454da6843ef5a06dc6b9.html"
            ),
            "old_name": "Sarcastic Face 3D Mug Wrap Bundle Graphic by Panda 1a62630a8a1e454da6843ef5a06dc6b9.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/sarcastic_face.html"
            ),
            "new_name": "sarcastic_face.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/netlify.html"
            ),
            "old_name": "netlify.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/netlify.html"),
            "new_name": "netlify.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/leo-archive.html"
            ),
            "old_name": "leo-archive.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/leo_archive.html"
            ),
            "new_name": "leo_archive.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/transcriptions 1.html"
            ),
            "old_name": "transcriptions 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/transcriptions.html"
            ),
            "new_name": "transcriptions.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/CrownCRATES afb73b2226af4cd790260af466c92a54.html"
            ),
            "old_name": "CrownCRATES afb73b2226af4cd790260af466c92a54.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/crowncrates.html"
            ),
            "new_name": "crowncrates.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/PictoDream 18e592b0523e495ba29f000dbe6a77d8.html"
            ),
            "old_name": "PictoDream 18e592b0523e495ba29f000dbe6a77d8.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/pictodream.html"),
            "new_name": "pictodream.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/inProgress 2.html"
            ),
            "old_name": "inProgress 2.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/inprogress.html"),
            "new_name": "inprogress.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Prompt 65 6475e3a23fef4fcaaf8ba2f42a9e4a98.html"
            ),
            "old_name": "Prompt 65 6475e3a23fef4fcaaf8ba2f42a9e4a98.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/prompt.html"),
            "new_name": "prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Title_Art_Prompts_Summary.html"
            ),
            "old_name": "Title_Art_Prompts_Summary.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/art_prompts.html"
            ),
            "new_name": "art_prompts.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Art ce13b3da5c1540269788c6c096a2480c.html"
            ),
            "old_name": "Art ce13b3da5c1540269788c6c096a2480c.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/art.html"),
            "new_name": "art.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Domain Deployment Guide.html"
            ),
            "old_name": "Domain Deployment Guide.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/domain_deployment.html"
            ),
            "new_name": "domain_deployment.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/StockImg AI 971dafca80ed4984bccced700d598269.html"
            ),
            "old_name": "StockImg AI 971dafca80ed4984bccced700d598269.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/stockimg.html"),
            "new_name": "stockimg.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Image Generator bed0f44d07454df1ac703f3a3b987f59.html"
            ),
            "old_name": "Image Generator bed0f44d07454df1ac703f3a3b987f59.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/image.html"),
            "new_name": "image.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Creative FabricaYour number #1 source for premi ef05dd6dc2dc4132abe9c65359201c11.html"
            ),
            "old_name": "Creative FabricaYour number #1 source for premi ef05dd6dc2dc4132abe9c65359201c11.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/creative_fabricayour.html"
            ),
            "new_name": "creative_fabricayour.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Tattoos AI 8ce95e2da0a74faaa02b53841f142b0c.html"
            ),
            "old_name": "Tattoos AI 8ce95e2da0a74faaa02b53841f142b0c.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/tattoos.html"),
            "new_name": "tattoos.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/AI Content-Master 15936221d8b280b5b989ea8b721de4e6.html"
            ),
            "old_name": "AI Content-Master 15936221d8b280b5b989ea8b721de4e6.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/master.html"),
            "new_name": "master.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Beb ai fd762197fc8a4d37a0af2bceca9c0bb6.html"
            ),
            "old_name": "Beb ai fd762197fc8a4d37a0af2bceca9c0bb6.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/beb.html"),
            "new_name": "beb.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Creative-Fabrica---Your-number-#1-source-for-premi-36219abd356c42bfbad5cd7fc111a0c5.html"
            ),
            "old_name": "Creative-Fabrica---Your-number-#1-source-for-premi-36219abd356c42bfbad5cd7fc111a0c5.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/creative_fabrica.html"
            ),
            "new_name": "creative_fabrica.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Changes_Made 1.html"
            ),
            "old_name": "Changes_Made 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/changes_made.html"
            ),
            "new_name": "changes_made.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Daft Art b2681ccca7e44e4ebb0fee09420af9d4 1.html"
            ),
            "old_name": "Daft Art b2681ccca7e44e4ebb0fee09420af9d4 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/daft_art.html"),
            "new_name": "daft_art.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Design Assistant 53c27f5899f248458bc8ccbceb594692.html"
            ),
            "old_name": "Design Assistant 53c27f5899f248458bc8ccbceb594692.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/design_assistant.html"
            ),
            "new_name": "design_assistant.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Stable Diffusion Reimagine 15936221d8b2811088c3e5fd6d22124f.html"
            ),
            "old_name": "Stable Diffusion Reimagine 15936221d8b2811088c3e5fd6d22124f.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/stable_diffusion.html"
            ),
            "new_name": "stable_diffusion.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/I Do It for the Ho's,Retro Santa Png Graphic by Ma 9abf2ac559894754b9e0136f8de78789.html"
            ),
            "old_name": "I Do It for the Ho's,Retro Santa Png Graphic by Ma 9abf2ac559894754b9e0136f8de78789.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/for_the.html"),
            "new_name": "for_the.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Christmas CONSTANT_2024 Christmas Ornaments Png Graphic by  9ae47f4f409d4a3b9f44a90425c66ed6.html"
            ),
            "old_name": "Christmas CONSTANT_2024 Christmas Ornaments Png Graphic by  9ae47f4f409d4a3b9f44a90425c66ed6.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/christmas_2024.html"
            ),
            "new_name": "christmas_2024.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/hovercard 1.html"
            ),
            "old_name": "hovercard 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/hovercard.html"),
            "new_name": "hovercard.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Dupe Photos 15936221d8b28179a66dde2bb275a43a.html"
            ),
            "old_name": "Dupe Photos 15936221d8b28179a66dde2bb275a43a.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/dupe_photos.html"
            ),
            "new_name": "dupe_photos.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Custom_Themes 2.html"
            ),
            "old_name": "Custom_Themes 2.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/themes.html"),
            "new_name": "themes.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/count.html"
            ),
            "old_name": "count.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/count.html"),
            "new_name": "count.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Untitled 15336221d8b281dbb57dd506d969ed23.html"
            ),
            "old_name": "Untitled 15336221d8b281dbb57dd506d969ed23.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/untitled.html"),
            "new_name": "untitled.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Img2prompt 897fcc0e58cb4cd19eb40e2819796360.html"
            ),
            "old_name": "Img2prompt 897fcc0e58cb4cd19eb40e2819796360.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/img2prompt.html"),
            "new_name": "img2prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/card.html"
            ),
            "old_name": "card.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/card.html"),
            "new_name": "card.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Perfect-Prompts-fcd1cdac35e84536993bd11796198d92.html"
            ),
            "old_name": "Perfect-Prompts-fcd1cdac35e84536993bd11796198d92.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/perfect_prompts.html"
            ),
            "new_name": "perfect_prompts.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Prompt 23 111c2ada9a864cdc996530a43ebd8951.html"
            ),
            "old_name": "Prompt 23 111c2ada9a864cdc996530a43ebd8951.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/prompt.html"),
            "new_name": "prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/intro 1.html"
            ),
            "old_name": "intro 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/intro.html"),
            "new_name": "intro.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Fantasy-Enchanted-Forest-Digital-Papers-Graphic-by-224c6c96705047c58041104a54ec7eb3.html"
            ),
            "old_name": "Fantasy-Enchanted-Forest-Digital-Papers-Graphic-by-224c6c96705047c58041104a54ec7eb3.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/fantasy_enchanted.html"
            ),
            "new_name": "fantasy_enchanted.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Diffusion Land 9acc2d8de97242a7b27041b334f86f71 1.html"
            ),
            "old_name": "Diffusion Land 9acc2d8de97242a7b27041b334f86f71 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/diffusion_land.html"
            ),
            "new_name": "diffusion_land.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Search Engine 9540e0f40e5c448583214da43b399560.html"
            ),
            "old_name": "Search Engine 9540e0f40e5c448583214da43b399560.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/search_engine.html"
            ),
            "new_name": "search_engine.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Universe Heart 5b3500affe15436495c87bcb2870682d.html"
            ),
            "old_name": "Universe Heart 5b3500affe15436495c87bcb2870682d.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/universe_heart.html"
            ),
            "new_name": "universe_heart.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Ultimate Notion Formula Mastery 2 0 (Trial version 15936221d8b28078a684fb9345785e3b 1.html"
            ),
            "old_name": "Ultimate Notion Formula Mastery 2 0 (Trial version 15936221d8b28078a684fb9345785e3b 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/ultimate_notion.html"
            ),
            "new_name": "ultimate_notion.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Write prompt here… ⬅ 15436221d8b281ac9346c79929f437dc.html"
            ),
            "old_name": "Write prompt here… ⬅ 15436221d8b281ac9346c79929f437dc.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/write_prompt.html"
            ),
            "new_name": "write_prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/me1 1.html"
            ),
            "old_name": "me1 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/me1.html"),
            "new_name": "me1.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Creative FabricaPremium Crafting Fonts, Graphic 2ee4287adb5b4cbb866472c2c494cacd.html"
            ),
            "old_name": "Creative FabricaPremium Crafting Fonts, Graphic 2ee4287adb5b4cbb866472c2c494cacd.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/creative.html"),
            "new_name": "creative.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Artroom AI 275800565f67441c9fbf3f83fe92efea 1.html"
            ),
            "old_name": "Artroom AI 275800565f67441c9fbf3f83fe92efea 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/artroom.html"),
            "new_name": "artroom.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Alley_Animal_Artistic_Descriptions.html"
            ),
            "old_name": "Alley_Animal_Artistic_Descriptions.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/alley_animal.html"
            ),
            "new_name": "alley_animal.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/contact 1.html"
            ),
            "old_name": "contact 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/contact.html"),
            "new_name": "contact.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/YouTube Shorts Content GeneratorTrashCat Origin 17036221d8b281de84c8d555fd5decc5.html"
            ),
            "old_name": "YouTube Shorts Content GeneratorTrashCat Origin 17036221d8b281de84c8d555fd5decc5.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/youtube_shorts.html"
            ),
            "new_name": "youtube_shorts.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/DiGiTaL_DiVe 2.html"
            ),
            "old_name": "DiGiTaL_DiVe 2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/digital_dive.html"
            ),
            "new_name": "digital_dive.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Prompt 65 f44d650e98d14e61b9434c4af2c7afe0.html"
            ),
            "old_name": "Prompt 65 f44d650e98d14e61b9434c4af2c7afe0.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/prompt.html"),
            "new_name": "prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Inflated Christmas Tumbler Bundle Graphic by Chris ca7c20dab2d54e1d9ef2c389803244d2.html"
            ),
            "old_name": "Inflated Christmas Tumbler Bundle Graphic by Chris ca7c20dab2d54e1d9ef2c389803244d2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/inflated_christmas.html"
            ),
            "new_name": "inflated_christmas.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Video Editing 240fc9561f78429b98d924816a075964 1.html"
            ),
            "old_name": "Video Editing 240fc9561f78429b98d924816a075964 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/video_editing.html"
            ),
            "new_name": "video_editing.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/TDD (Beta Version) 15936221d8b280bea63aed48ea536adb.html"
            ),
            "old_name": "TDD (Beta Version) 15936221d8b280bea63aed48ea536adb.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/tdd_beta.html"),
            "new_name": "tdd_beta.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/PNG_to_JPEG_Conversion.html"
            ),
            "old_name": "PNG_to_JPEG_Conversion.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/png_jpeg.html"),
            "new_name": "png_jpeg.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/AnimeAI 0f6c95c8237646d5bbac2bb6a05588eb 1.html"
            ),
            "old_name": "AnimeAI 0f6c95c8237646d5bbac2bb6a05588eb 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/animeai.html"),
            "new_name": "animeai.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/_Title_Art_Prompts_Summary.html"
            ),
            "old_name": "_Title_Art_Prompts_Summary.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/art_prompts.html"
            ),
            "new_name": "art_prompts.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Christmas Font Svg Png Pdf Dxf Graphic by fromport 06f79e334ec04b4c81b56786248387f6.html"
            ),
            "old_name": "Christmas Font Svg Png Pdf Dxf Graphic by fromport 06f79e334ec04b4c81b56786248387f6.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/christmas_font.html"
            ),
            "new_name": "christmas_font.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Phraser a92a3e06eaf344d6956dd32a1eeb0376 1.html"
            ),
            "old_name": "Phraser a92a3e06eaf344d6956dd32a1eeb0376 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/phraser.html"),
            "new_name": "phraser.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/SongPrompt 2.html"
            ),
            "old_name": "SongPrompt 2.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/songprompt.html"),
            "new_name": "songprompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/YouTube Shorts Content GeneratorTrashCat Origin 17036221d8b281428eddc4476d3cae1b.html"
            ),
            "old_name": "YouTube Shorts Content GeneratorTrashCat Origin 17036221d8b281428eddc4476d3cae1b.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/youtube_shorts.html"
            ),
            "new_name": "youtube_shorts.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Grinch Alphabet and Number for Christmas Graphic b b1f76daa324d4c069575b1cda0dc9247.html"
            ),
            "old_name": "Grinch Alphabet and Number for Christmas Graphic b b1f76daa324d4c069575b1cda0dc9247.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/grinch_alphabet.html"
            ),
            "new_name": "grinch_alphabet.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/- Epic History of the Inca Empire A Journey Throug 15336221d8b281669d24e079941f729d.html"
            ),
            "old_name": "- Epic History of the Inca Empire A Journey Throug 15336221d8b281669d24e079941f729d.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/epic_history.html"
            ),
            "new_name": "epic_history.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Raccoon Image Prompts (5) 16f36221d8b281a3b796fcadf7af3040 1.html"
            ),
            "old_name": "Raccoon Image Prompts (5) 16f36221d8b281a3b796fcadf7af3040 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/raccoon_image.html"
            ),
            "new_name": "raccoon_image.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Wallpaper0.html"
            ),
            "old_name": "Wallpaper0.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/wallpaper0.html"),
            "new_name": "wallpaper0.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Add_Jump_Up_Button.html"
            ),
            "old_name": "Add_Jump_Up_Button.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/add_jump.html"),
            "new_name": "add_jump.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Dreamlike art 6b0aa89bdcd5494a92e2f10bd1a02786 1.html"
            ),
            "old_name": "Dreamlike art 6b0aa89bdcd5494a92e2f10bd1a02786 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/dreamlike_art.html"
            ),
            "new_name": "dreamlike_art.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Fantasy Enchanted Forest Digital Papers Graphic by 67a0f94d51b14773a838ad2135728582.html"
            ),
            "old_name": "Fantasy Enchanted Forest Digital Papers Graphic by 67a0f94d51b14773a838ad2135728582.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/fantasy_enchanted.html"
            ),
            "new_name": "fantasy_enchanted.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Step_1:_Create_a_New_Base 2.html"
            ),
            "old_name": "Step_1:_Create_a_New_Base 2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/step_create.html"
            ),
            "new_name": "step_create.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/🧬_Memento_mori_-mythic_Images-CONSTANT_2025-05-01.html"
            ),
            "old_name": "🧬_Memento_mori_-mythic_Images-CONSTANT_2025-05-01.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/memento_mori.html"
            ),
            "new_name": "memento_mori.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/r-n-r.html"
            ),
            "old_name": "r-n-r.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/file.html"),
            "new_name": "file.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Actio-inworks 2.html"
            ),
            "old_name": "Actio-inworks 2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/actio_inworks.html"
            ),
            "new_name": "actio_inworks.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/In the therapist office e33f5eea67424a378d262dcffe32dd67.html"
            ),
            "old_name": "In the therapist office e33f5eea67424a378d262dcffe32dd67.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/the_therapist.html"
            ),
            "new_name": "the_therapist.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Image_Series_Beautiful_Mess 2.html"
            ),
            "old_name": "Image_Series_Beautiful_Mess 2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/image_series.html"
            ),
            "new_name": "image_series.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/test.html"
            ),
            "old_name": "test.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/file.html"),
            "new_name": "file.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Image Tools 15936221d8b28149be92f1b400137243.html"
            ),
            "old_name": "Image Tools 15936221d8b28149be92f1b400137243.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/image_tools.html"
            ),
            "new_name": "image_tools.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Potato Kingdom 455b6586158245099ac75d82f1d539b0.html"
            ),
            "old_name": "Potato Kingdom 455b6586158245099ac75d82f1d539b0.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/potato_kingdom.html"
            ),
            "new_name": "potato_kingdom.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/WestLiberty 2.html"
            ),
            "old_name": "WestLiberty 2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/westliberty.html"
            ),
            "new_name": "westliberty.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Photoroom 6961b07308b64feb8b05aa8608c7b62c 1.html"
            ),
            "old_name": "Photoroom 6961b07308b64feb8b05aa8608c7b62c 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/photoroom.html"),
            "new_name": "photoroom.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/DiGiTaL_DiVe_Image_Generation_Instructions 2.html"
            ),
            "old_name": "DiGiTaL_DiVe_Image_Generation_Instructions 2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/digital_dive.html"
            ),
            "new_name": "digital_dive.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Any Summary 15936221d8b2816da35fd0d1141a1ed7.html"
            ),
            "old_name": "Any Summary 15936221d8b2816da35fd0d1141a1ed7.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/any_summary.html"
            ),
            "new_name": "any_summary.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/now_create_a_'generic'_prompt_that_i_can_use_on_ma 2.html"
            ),
            "old_name": "now_create_a_'generic'_prompt_that_i_can_use_on_ma 2.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/now_create.html"),
            "new_name": "now_create.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Updated_Narrative_Script_with_New_Section 2.html"
            ),
            "old_name": "Updated_Narrative_Script_with_New_Section 2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/updated_narrative.html"
            ),
            "new_name": "updated_narrative.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Art_Prompts_Summary.html"
            ),
            "old_name": "Art_Prompts_Summary.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/art_prompts.html"
            ),
            "new_name": "art_prompts.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/ClipBoard-Opensource 2.html"
            ),
            "old_name": "ClipBoard-Opensource 2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/clipboard_opensource.html"
            ),
            "new_name": "clipboard_opensource.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Prompt 71 8dc9baef5e8d46e9845061d2d439e649.html"
            ),
            "old_name": "Prompt 71 8dc9baef5e8d46e9845061d2d439e649.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/prompt.html"),
            "new_name": "prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/3D 9c39c7ef06304d84842ad131f90dd1ff.html"
            ),
            "old_name": "3D 9c39c7ef06304d84842ad131f90dd1ff.html",
            "new_path": PosixPath(
                str(Path.home())
                + "/Documents/html/9c39c7ef06304d84842ad131f90dd1ff.html"
            ),
            "new_name": "9c39c7ef06304d84842ad131f90dd1ff.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Hilarious Christmas Puns Bundle PNG Graphic by Ell 558cdd0e824c4605b2e3198797eaa058.html"
            ),
            "old_name": "Hilarious Christmas Puns Bundle PNG Graphic by Ell 558cdd0e824c4605b2e3198797eaa058.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/hilarious_christmas.html"
            ),
            "new_name": "hilarious_christmas.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Video Tools 15936221d8b2819fbf4acc001889d694.html"
            ),
            "old_name": "Video Tools 15936221d8b2819fbf4acc001889d694.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/video_tools.html"
            ),
            "new_name": "video_tools.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Compelling-narrative 2.html"
            ),
            "old_name": "Compelling-narrative 2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/compelling_narrative.html"
            ),
            "new_name": "compelling_narrative.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Prompt-Hunt---Your-home-for-exploring,--400384bbede9405186661311d744edc5.html"
            ),
            "old_name": "Prompt-Hunt---Your-home-for-exploring,--400384bbede9405186661311d744edc5.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/prompt_hunt.html"
            ),
            "new_name": "prompt_hunt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/landing 2.html"
            ),
            "old_name": "landing 2.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/landing.html"),
            "new_name": "landing.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Coffee-Storm-b036202ff78540ed88bf41b62e64e102.html"
            ),
            "old_name": "Coffee-Storm-b036202ff78540ed88bf41b62e64e102.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/coffee_storm.html"
            ),
            "new_name": "coffee_storm.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/final_project_1821_create_the_home_page_5th_ed 1.html"
            ),
            "old_name": "final_project_1821_create_the_home_page_5th_ed 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/project_1821.html"
            ),
            "new_name": "project_1821.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Ponzu 66e5105713a04cb48dbfc628f443e7fc 1.html"
            ),
            "old_name": "Ponzu 66e5105713a04cb48dbfc628f443e7fc 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/ponzu.html"),
            "new_name": "ponzu.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Printify Drop Shipping Print on Demand for Ecommer 5c51ed2e710c4dbe9990b082b0781eac.html"
            ),
            "old_name": "Printify Drop Shipping Print on Demand for Ecommer 5c51ed2e710c4dbe9990b082b0781eac.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/printify_drop.html"
            ),
            "new_name": "printify_drop.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/PromptLy 16e36221d8b280e98a60c525a50453ad.html"
            ),
            "old_name": "PromptLy 16e36221d8b280e98a60c525a50453ad.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/promptly.html"),
            "new_name": "promptly.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Christmas Dog Puns Sublimation Bundle Graphic by L 8fce6be3ca9140769833ccdaf75c2825.html"
            ),
            "old_name": "Christmas Dog Puns Sublimation Bundle Graphic by L 8fce6be3ca9140769833ccdaf75c2825.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/christmas_dog.html"
            ),
            "new_name": "christmas_dog.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/AI Content-Master 15936221d8b28005a532cadcd7b4f2ed.html"
            ),
            "old_name": "AI Content-Master 15936221d8b28005a532cadcd7b4f2ed.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/master.html"),
            "new_name": "master.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Autumn Leaves Band 14c85c7f99cb450dae76fdc4b14a4cb0.html"
            ),
            "old_name": "Autumn Leaves Band 14c85c7f99cb450dae76fdc4b14a4cb0.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/autumn_leaves.html"
            ),
            "new_name": "autumn_leaves.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/playlist.html"
            ),
            "old_name": "playlist.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/playlist.html"),
            "new_name": "playlist.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/RestorePhotos 50363935eae544818ebf300da30414eb 1.html"
            ),
            "old_name": "RestorePhotos 50363935eae544818ebf300da30414eb 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/restorephotos.html"
            ),
            "new_name": "restorephotos.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Super Prompt 037a254de0194e3380383766ecaaa118 1.html"
            ),
            "old_name": "Super Prompt 037a254de0194e3380383766ecaaa118 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/super_prompt.html"
            ),
            "new_name": "super_prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/waLL-art.md"
            ),
            "old_name": "waLL-art.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/wall_art.md"),
            "new_name": "wall_art.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/3D Inflated Christmas Ornament Bundle Graphic by C b2e2f75c373a4408b68af4b63d27665a.html"
            ),
            "old_name": "3D Inflated Christmas Ornament Bundle Graphic by C b2e2f75c373a4408b68af4b63d27665a.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/inflated_christmas.html"
            ),
            "new_name": "inflated_christmas.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/L4 043087eb95474f91a11f96977e4e06dc.html"
            ),
            "old_name": "L4 043087eb95474f91a11f96977e4e06dc.html",
            "new_path": PosixPath(
                str(Path.home())
                + "/Documents/html/043087eb95474f91a11f96977e4e06dc.html"
            ),
            "new_name": "043087eb95474f91a11f96977e4e06dc.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Terminal_Solutions 2.html"
            ),
            "old_name": "Terminal_Solutions 2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/terminal_solutions.html"
            ),
            "new_name": "terminal_solutions.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Coffee Storm 0424daa09c5d462b85ef0e5d74a6ff93.html"
            ),
            "old_name": "Coffee Storm 0424daa09c5d462b85ef0e5d74a6ff93.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/coffee_storm.html"
            ),
            "new_name": "coffee_storm.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Discography Auto-Grid Gallery 15936221d8b280ac8145f2eb80ff73ee.html"
            ),
            "old_name": "Discography Auto-Grid Gallery 15936221d8b280ac8145f2eb80ff73ee.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/discography_auto.html"
            ),
            "new_name": "discography_auto.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/AI Image Enlarger 4c61edc552ed424cbc1ff0b693195441 1.html"
            ),
            "old_name": "AI Image Enlarger 4c61edc552ed424cbc1ff0b693195441 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/image_enlarger.html"
            ),
            "new_name": "image_enlarger.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Converting_markdown_to_PDFs_with_pandoc_on_macOS 2.html"
            ),
            "old_name": "Converting_markdown_to_PDFs_with_pandoc_on_macOS 2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/converting_markdown.html"
            ),
            "new_name": "converting_markdown.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/[🔗 link] — Leonardo Ai f844c620a036427ba7916c9366599a99.html"
            ),
            "old_name": "[🔗 link] — Leonardo Ai f844c620a036427ba7916c9366599a99.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/link_leonardo.html"
            ),
            "new_name": "link_leonardo.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/dallemod 3.html"
            ),
            "old_name": "dallemod 3.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/dallemod.html"),
            "new_name": "dallemod.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/MiXeD 2.html"
            ),
            "old_name": "MiXeD 2.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/mixed.html"),
            "new_name": "mixed.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Creative FabricaYour number #1 source for premi 36219abd356c42bfbad5cd7fc111a0c5.html"
            ),
            "old_name": "Creative FabricaYour number #1 source for premi 36219abd356c42bfbad5cd7fc111a0c5.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/creative_fabricayour.html"
            ),
            "new_name": "creative_fabricayour.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/A_structured_image_that_capture_the_essence_of_e\ufeff\ufeff,_and_,\ufeff\ufeff,_\ufeff\ufeff,_focusing_on_powerful_visuals,_symbolic_typography,_and 2.html"
            ),
            "old_name": "A_structured_image_that_capture_the_essence_of_e\ufeff\ufeff,_and_,\ufeff\ufeff,_\ufeff\ufeff,_focusing_on_powerful_visuals,_symbolic_typography,_and 2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/structured_image.html"
            ),
            "new_name": "structured_image.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Prompt ⬅ 15436221d8b281309a92e41bd3276cd7.html"
            ),
            "old_name": "Prompt ⬅ 15436221d8b281309a92e41bd3276cd7.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/prompt.html"),
            "new_name": "prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/disco8 1.html"
            ),
            "old_name": "disco8 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/disco8.html"),
            "new_name": "disco8.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/NVIDIA Canvas 15936221d8b281989b15ccfe8d9d9a20.html"
            ),
            "old_name": "NVIDIA Canvas 15936221d8b281989b15ccfe8d9d9a20.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/nvidia_canvas.html"
            ),
            "new_name": "nvidia_canvas.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/index2_cyberpunk.html"
            ),
            "old_name": "index2_cyberpunk.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/index2_cyberpunk.html"
            ),
            "new_name": "index2_cyberpunk.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/covers 1.html"
            ),
            "old_name": "covers 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/covers.html"),
            "new_name": "covers.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/index2_minimalist.html"
            ),
            "old_name": "index2_minimalist.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/index2_minimalist.html"
            ),
            "new_name": "index2_minimalist.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Creative-Fabrica---Your-number-#1-source-for-premi-ef05dd6dc2dc4132abe9c65359201c11.html"
            ),
            "old_name": "Creative-Fabrica---Your-number-#1-source-for-premi-ef05dd6dc2dc4132abe9c65359201c11.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/creative_fabrica.html"
            ),
            "new_name": "creative_fabrica.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Customizable Ornaments Printify bef1227ad89343ff97c42112baa00d6f.html"
            ),
            "old_name": "Customizable Ornaments Printify bef1227ad89343ff97c42112baa00d6f.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/customizable.html"
            ),
            "new_name": "customizable.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Magic Eraser f5d97766ba074538bb219b1aaa714a0e.html"
            ),
            "old_name": "Magic Eraser f5d97766ba074538bb219b1aaa714a0e.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/magic_eraser.html"
            ),
            "new_name": "magic_eraser.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/grouped_gallery.html"
            ),
            "old_name": "grouped_gallery.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/grouped_gallery.html"
            ),
            "new_name": "grouped_gallery.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Stenography 49022546ced64d3abfa089e1c445ee3e.html"
            ),
            "old_name": "Stenography 49022546ced64d3abfa089e1c445ee3e.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/stenography.html"
            ),
            "new_name": "stenography.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/3D_Cracked_Wall_Designs.html"
            ),
            "old_name": "3D_Cracked_Wall_Designs.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/cracked_wall.html"
            ),
            "new_name": "cracked_wall.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/DreamPic AI 849c2511bde44d53a720913859a2849f.html"
            ),
            "old_name": "DreamPic AI 849c2511bde44d53a720913859a2849f.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/dreampic.html"),
            "new_name": "dreampic.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/FuzzyTime_Form.html"
            ),
            "old_name": "FuzzyTime_Form.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/fuzzytime_form.html"
            ),
            "new_name": "fuzzytime_form.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/index2_mystical.html"
            ),
            "old_name": "index2_mystical.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/index2_mystical.html"
            ),
            "new_name": "index2_mystical.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Creating_a_shortcut_in_vscode_to_switch_between_the_terminal_and_editor 2.html"
            ),
            "old_name": "Creating_a_shortcut_in_vscode_to_switch_between_the_terminal_and_editor 2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/creating_shortcut.html"
            ),
            "new_name": "creating_shortcut.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Untitled 15536221d8b2803586a0fd97ea5bd7ee.html"
            ),
            "old_name": "Untitled 15536221d8b2803586a0fd97ea5bd7ee.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/untitled.html"),
            "new_name": "untitled.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/e4a5b636-1b9a-470d-bec1-22001abee26a_Export-7194d7ae-57e6-4a23-93d3-05b527a504f6.zip"
            ),
            "old_name": "e4a5b636-1b9a-470d-bec1-22001abee26a_Export-7194d7ae-57e6-4a23-93d3-05b527a504f6.zip",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/archives/e4a5b636_1b9a.zip"
            ),
            "new_name": "e4a5b636_1b9a.zip",
            "extension": ".zip",
            "reason": "Move .zip file to archives directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Untitled 17036221d8b280c8b6b3e30829d0287f.html"
            ),
            "old_name": "Untitled 17036221d8b280c8b6b3e30829d0287f.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/untitled.html"),
            "new_name": "untitled.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/app.html"
            ),
            "old_name": "app.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/file.html"),
            "new_name": "file.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Aspect Ratios for Greeting Cards – Redbubble 2b99ef6bae8847c583d525bf9efb723b.html"
            ),
            "old_name": "Aspect Ratios for Greeting Cards – Redbubble 2b99ef6bae8847c583d525bf9efb723b.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/aspect_ratios.html"
            ),
            "new_name": "aspect_ratios.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/YouTube Shorts Content GeneratorTrashCat Origin 17036221d8b2818388baddd0fb528e12.html"
            ),
            "old_name": "YouTube Shorts Content GeneratorTrashCat Origin 17036221d8b2818388baddd0fb528e12.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/youtube_shorts.html"
            ),
            "new_name": "youtube_shorts.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Perfectly Clear Video 8e3605be243142ceab3485ad33ea258a 1.html"
            ),
            "old_name": "Perfectly Clear Video 8e3605be243142ceab3485ad33ea258a 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/perfectly_clear.html"
            ),
            "new_name": "perfectly_clear.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Untitled 15336221d8b281dda02bc528f3169ac3.html"
            ),
            "old_name": "Untitled 15336221d8b281dda02bc528f3169ac3.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/untitled.html"),
            "new_name": "untitled.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/final_project_1821_create_the_form_page-5th-ed.html"
            ),
            "old_name": "final_project_1821_create_the_form_page-5th-ed.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/project_1821.html"
            ),
            "new_name": "project_1821.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/VSCode_Regex_Search_srcalt.html"
            ),
            "old_name": "VSCode_Regex_Search_srcalt.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/vscode_regex.html"
            ),
            "new_name": "vscode_regex.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/NVIDIA Canvas 15936221d8b2811ab642dee10867550d.html"
            ),
            "old_name": "NVIDIA Canvas 15936221d8b2811ab642dee10867550d.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/nvidia_canvas.html"
            ),
            "new_name": "nvidia_canvas.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Ideogram – avatararts 394694725bed401ca5f63bb62c89dc2f 1.html"
            ),
            "old_name": "Ideogram – avatararts 394694725bed401ca5f63bb62c89dc2f 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/ideogram_avatararts.html"
            ),
            "new_name": "ideogram_avatararts.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Per Our Last E-mail 15936221d8b281ec93e1c00e5f0a173c.html"
            ),
            "old_name": "Per Our Last E-mail 15936221d8b281ec93e1c00e5f0a173c.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/per_our.html"),
            "new_name": "per_our.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Brand Identity 4ae499a7c7f44acfa12dbc5f0272526b.html"
            ),
            "old_name": "Brand Identity 4ae499a7c7f44acfa12dbc5f0272526b.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/brand_identity.html"
            ),
            "new_name": "brand_identity.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Prompt 32 71e0e382ba95442b93d7a28d8bb6464e.html"
            ),
            "old_name": "Prompt 32 71e0e382ba95442b93d7a28d8bb6464e.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/prompt.html"),
            "new_name": "prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/What The Font 15936221d8b281238584cec597ad2563.html"
            ),
            "old_name": "What The Font 15936221d8b281238584cec597ad2563.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/what_the.html"),
            "new_name": "what_the.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Raccoon Image Prompts (6) 16f36221d8b28178bb21f6956f397796.html"
            ),
            "old_name": "Raccoon Image Prompts (6) 16f36221d8b28178bb21f6956f397796.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/raccoon_image.html"
            ),
            "new_name": "raccoon_image.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/disco25-black.html"
            ),
            "old_name": "disco25-black.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/disco25_black.html"
            ),
            "new_name": "disco25_black.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Teachable Machine 15936221d8b2812db174d38fc253d7b8.html"
            ),
            "old_name": "Teachable Machine 15936221d8b2812db174d38fc253d7b8.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/teachable_machine.html"
            ),
            "new_name": "teachable_machine.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Prompt 73 a3be0a92c87744ffac71829c1f52d884.html"
            ),
            "old_name": "Prompt 73 a3be0a92c87744ffac71829c1f52d884.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/prompt.html"),
            "new_name": "prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Teachable Machine 15936221d8b28104b452d08f302bccb2.html"
            ),
            "old_name": "Teachable Machine 15936221d8b28104b452d08f302bccb2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/teachable_machine.html"
            ),
            "new_name": "teachable_machine.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/construct 1.html"
            ),
            "old_name": "construct 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/construct.html"),
            "new_name": "construct.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Prompt 48 7cad015b3ec4477f85499832b9a6ea86.html"
            ),
            "old_name": "Prompt 48 7cad015b3ec4477f85499832b9a6ea86.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/prompt.html"),
            "new_name": "prompt.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Home Ornaments for Decoration Printify b7b89c71ecb340398615373fb0c9cf2f.html"
            ),
            "old_name": "Home Ornaments for Decoration Printify b7b89c71ecb340398615373fb0c9cf2f.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/home_ornaments.html"
            ),
            "new_name": "home_ornaments.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/TrashCaTs 2.html"
            ),
            "old_name": "TrashCaTs 2.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/trashcats.html"),
            "new_name": "trashcats.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/DiGiTaL_DiVe_Prompt_Layout 2.html"
            ),
            "old_name": "DiGiTaL_DiVe_Prompt_Layout 2.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/digital_dive.html"
            ),
            "new_name": "digital_dive.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/site.html"
            ),
            "old_name": "site.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/site.html"),
            "new_name": "site.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/mainline_this_section_batch_continuation_fresh_ideas_as_per_your_.html"
            ),
            "old_name": "mainline_this_section_batch_continuation_fresh_ideas_as_per_your_.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/mainline_this.html"
            ),
            "new_name": "mainline_this.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Unscreen com ef83024aaf954463948dd2025bbf201c 1.html"
            ),
            "old_name": "Unscreen com ef83024aaf954463948dd2025bbf201c 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/unscreen_com.html"
            ),
            "new_name": "unscreen_com.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Fantasy Enchanted Forest Digital Papers Graphic by 224c6c96705047c58041104a54ec7eb3.html"
            ),
            "old_name": "Fantasy Enchanted Forest Digital Papers Graphic by 224c6c96705047c58041104a54ec7eb3.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/fantasy_enchanted.html"
            ),
            "new_name": "fantasy_enchanted.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/xmas.html"
            ),
            "old_name": "xmas.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/xmas.html"),
            "new_name": "xmas.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/sun3 1.html"
            ),
            "old_name": "sun3 1.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/sun3.html"),
            "new_name": "sun3.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/qf-labs 2.html"
            ),
            "old_name": "qf-labs 2.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/labs.html"),
            "new_name": "labs.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Grinch Svg Design Bundle Graphic by DollarSmart ·  23e4b03bbb3947a0aaf5b64ad65cc368.html"
            ),
            "old_name": "Grinch Svg Design Bundle Graphic by DollarSmart ·  23e4b03bbb3947a0aaf5b64ad65cc368.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/grinch_svg.html"),
            "new_name": "grinch_svg.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/What is Phi (The Basics of the Golden Ratio) 0e3775ace2e146828dbcc9c7b21bab47.html"
            ),
            "old_name": "What is Phi (The Basics of the Golden Ratio) 0e3775ace2e146828dbcc9c7b21bab47.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/what_phi.html"),
            "new_name": "what_phi.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/DALL-E 3 Gallery 0951b223b6b54cd686ec462b9af6adcc.html"
            ),
            "old_name": "DALL-E 3 Gallery 0951b223b6b54cd686ec462b9af6adcc.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/dall_gallery.html"
            ),
            "new_name": "dall_gallery.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/AI Time Machine 89caba2603cf4ef38013bcf655dd204e 1.html"
            ),
            "old_name": "AI Time Machine 89caba2603cf4ef38013bcf655dd204e 1.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/time_machine.html"
            ),
            "new_name": "time_machine.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Any Summary 15936221d8b2810696a0c6faee93a8bf.html"
            ),
            "old_name": "Any Summary 15936221d8b2810696a0c6faee93a8bf.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/any_summary.html"
            ),
            "new_name": "any_summary.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Image Cleaner 15936221d8b281e4ac3ed0fbcaf8bb36.html"
            ),
            "old_name": "Image Cleaner 15936221d8b281e4ac3ed0fbcaf8bb36.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/image_cleaner.html"
            ),
            "new_name": "image_cleaner.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/Untitled 15336221d8b281deb593dc79a763004a.html"
            ),
            "old_name": "Untitled 15336221d8b281deb593dc79a763004a.html",
            "new_path": PosixPath(str(Path.home()) + "/Documents/html/untitled.html"),
            "new_name": "untitled.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/gallery-generator/NVIDIA Canvas 15936221d8b2814580f5e5bd765d9702.html"
            ),
            "old_name": "NVIDIA Canvas 15936221d8b2814580f5e5bd765d9702.html",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/html/nvidia_canvas.html"
            ),
            "new_name": "nvidia_canvas.html",
            "extension": ".html",
            "reason": "Move .html file to html directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/transcribe-analysis/requirements_from_transcription_analyzer.txt"
            ),
            "old_name": "requirements_from_transcription_analyzer.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/transcribe-analysis/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/transcribe-analysis/requirements_from_subtitle-handler.txt"
            ),
            "old_name": "requirements_from_subtitle-handler.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements_from.txt"
            ),
            "new_name": "requirements_from.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/thumbnail-generator/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/MEDIA_PROCESSING/galleries/gallery_generation/legacy_categories/video-editor/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/fiverr-scraping-api/fiverr_api.egg-info/requires.txt"
            ),
            "old_name": "requires.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/requires.txt"),
            "new_name": "requires.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/fiverr-scraping-api/fiverr_api.egg-info/top_level.txt"
            ),
            "old_name": "top_level.txt",
            "new_path": PosixPath(str(Path.home()) + "/Documents/text/top_level.txt"),
            "new_name": "top_level.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/botty/PRINTIFY-API/updated_product_information.csv"
            ),
            "old_name": "updated_product_information.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/updated_product.csv"
            ),
            "new_name": "updated_product.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/botty/PRINTIFY-API/input.csv"
            ),
            "old_name": "input.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/input.csv"),
            "new_name": "input.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/botty/PRINTIFY-API/product_information.csv"
            ),
            "old_name": "product_information.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/product_information.csv"
            ),
            "new_name": "product_information.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/botty/youtube-bulk-upload-main/images/YouTubeBulkUpload-v0.3.4-Mac-GUI-Installer.png"
            ),
            "old_name": "YouTubeBulkUpload-v0.3.4-Mac-GUI-Installer.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/youtubebulkupload.png"
            ),
            "new_name": "youtubebulkupload.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/botty/youtube-bulk-upload-main/images/logo-nopadding.png"
            ),
            "old_name": "logo-nopadding.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/logo_nopadding.png"
            ),
            "new_name": "logo_nopadding.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/botty/youtube-bulk-upload-main/images/YouTubeBulkUpload-v0.3.4-Mac-GUI-Example.png"
            ),
            "old_name": "YouTubeBulkUpload-v0.3.4-Mac-GUI-Example.png",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/images/youtubebulkupload.png"
            ),
            "new_name": "youtubebulkupload.png",
            "extension": ".png",
            "reason": "Move .png file to images directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/botty/PRINTIFY_API_MUG/3d-mug/requirements.txt"
            ),
            "old_name": "requirements.txt",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/text/requirements.txt"
            ),
            "new_name": "requirements.txt",
            "extension": ".txt",
            "reason": "Move .txt file to text directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/botty/PRINTIFY_API_MUG/3d-mug/product_information copy.csv"
            ),
            "old_name": "product_information copy.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/product_information.csv"
            ),
            "new_name": "product_information.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/botty/PRINTIFY_API_MUG/3d-mug/trick.csv"
            ),
            "old_name": "trick.csv",
            "new_path": PosixPath(str(Path.home()) + "/Documents/csv/trick.csv"),
            "new_name": "trick.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home())
                + "/Documents/python/botty/PRINTIFY_API_MUG/3d-mug/product_information.csv"
            ),
            "old_name": "product_information.csv",
            "new_path": PosixPath(
                str(Path.home()) + "/Documents/csv/product_information.csv"
            ),
            "new_name": "product_information.csv",
            "extension": ".csv",
            "reason": "Move .csv file to csv directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/YoutubeBot/Firefox/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
        {
            "old_path": PosixPath(
                str(Path.home()) + "/Documents/python/YoutubeBot/Chrome/README.md"
            ),
            "old_name": "README.md",
            "new_path": PosixPath(str(Path.home()) + "/Documents/markdown/readme.md"),
            "new_name": "readme.md",
            "extension": ".md",
            "reason": "Move .md file to markdown directory",
        },
    ]
    logger.info(f"\n📁 Moving {len(file_moves)} files to organized directories...")

    for i, move in enumerate(file_moves, 1):
        old_path = move["old_path"]
        new_path = move["new_path"]

        logger.info(
            f"   {i}/{len(file_moves)}: {move['old_name']} → {move['extension']} directory"
        )
        logger.info(f"     From: {old_path}")
        logger.info(f"     To: {new_path}")

        try:
            # Create backup
            backup_path = backup_dir / move["old_name"]
            shutil.copy2(old_path, backup_path)

            # Move file
            shutil.move(str(old_path), str(new_path))
            logger.info("     ✅ Success")
        except Exception as e:
            logger.info(f"     ❌ Error: {e}")

    logger.info("\n✅ Simplification & organization complete!")
    logger.info(f"📁 All files backed up to: {backup_dir}")
    logger.info("🐍 Python files simplified and kept in place")
    logger.info("📁 Other files organized by type")
    logger.info("🔄 To rollback, use the backup directory")


if __name__ == "__main__":
    execute_organization()
