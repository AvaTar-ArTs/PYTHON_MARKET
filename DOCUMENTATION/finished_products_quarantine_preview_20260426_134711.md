# Finished Products Quarantine Preview

Date: `2026-04-26 13:47:11`

Scope reviewed:
- `FINISHED_PRODUCTS/*/*` duplicate-prone folder names
- content comparison by full file manifest and SHA-256 hashes

Source reports:
- [finished_products_duplicate_content_report_20260426_134711.csv](/Users/steven/PYTHON_MARKETPLACE_MASTER/DOCUMENTATION/finished_products_duplicate_content_report_20260426_134711.csv:1)
- [finished_products_identical_folders_20260426_134711.csv](/Users/steven/PYTHON_MARKETPLACE_MASTER/DOCUMENTATION/finished_products_identical_folders_20260426_134711.csv:1)

Backup snapshot:
- External backup copy at `/Volumes/2T-Xx/PYTHON_MARKETPLACE_MASTER_backups/2026-04-26_repo_normalization/finished-products-review-20260426_134711`

## Result

No byte-identical duplicate folders were found in `FINISHED_PRODUCTS`.

Summary:
- `22` folders are current canonical keeps within normalized duplicate groups
- `41` folders are name-colliding variants whose contents differ from the canonical folder
- `0` folders are safe auto-quarantine candidates based on identical content

## Safe Keep

These are the canonical folders to keep visible as the primary SKU in each duplicate-name group:

- `01_AI_LLM_TOOLS/instagram-social-platforms-instagram-scraper`
- `01_AI_LLM_TOOLS/simplify`
- `01_AI_LLM_TOOLS/social_automation_instagram-social-platforms-instagram-scraper`
- `02_AUTOMATION_BOTS/instagram-social-platforms-instagram-scraper`
- `02_AUTOMATION_BOTS/intelligent_medium_automation`
- `02_AUTOMATION_BOTS/test_bot_like`
- `03_MEDIA_PROCESSING/audio_intelligence_seo`
- `03_MEDIA_PROCESSING/enhanced_image_pipeline_set_0_copy_1`
- `04_BUSINESS_TOOLS/heavenly_hands_leads`
- `04_BUSINESS_TOOLS/suno-analytics-tools`
- `05_WEB_DEVELOPMENT/instagram-social-platforms-instagram-scraper`
- `06_DATA_ANALYSIS/content_based_duplicate_analyzer`
- `06_DATA_ANALYSIS/data_utils_csv-prompt-analyzer`
- `06_DATA_ANALYSIS/deep_duplicate_analyzer`
- `07_MARKETING_SEO/hot_trending_content_engine`
- `07_MARKETING_SEO/miscellaneous_hot_trending_content_engine`
- `07_MARKETING_SEO/seo-content-organizer`
- `07_MARKETING_SEO/seo_domination_engine`
- `08_UTILITIES_SCRIPTS/convert_vid_from_file-organizer`
- `08_UTILITIES_SCRIPTS/instagram`
- `08_UTILITIES_SCRIPTS/miscellaneous_simplify`
- `08_UTILITIES_SCRIPTS/simplify`

## Manual Review Queue

These folders look like duplicates by name only. Their file manifests or file hashes differ, so they should not be auto-moved without human review:

- `01_AI_LLM_TOOLS/instagram-social-platforms-instagram-scraper_1`
- `01_AI_LLM_TOOLS/instagram-social-platforms-instagram-scraper__dup1`
- `01_AI_LLM_TOOLS/instagram-social-platforms-instagram-scraper__dup2`
- `01_AI_LLM_TOOLS/simplify_1`
- `01_AI_LLM_TOOLS/simplify_2`
- `01_AI_LLM_TOOLS/social_automation_instagram-social-platforms-instagram-scraper_1`
- `01_AI_LLM_TOOLS/social_automation_instagram-social-platforms-instagram-scraper__dup1`
- `02_AUTOMATION_BOTS/instagram-social-platforms-instagram-scraper_1`
- `02_AUTOMATION_BOTS/instagram-social-platforms-instagram-scraper_2`
- `02_AUTOMATION_BOTS/intelligent_medium_automation_1`
- `02_AUTOMATION_BOTS/intelligent_medium_automation_1_1`
- `02_AUTOMATION_BOTS/intelligent_medium_automation_2`
- `02_AUTOMATION_BOTS/test_bot_like_1`
- `02_AUTOMATION_BOTS/test_bot_like_2`
- `03_MEDIA_PROCESSING/audio_intelligence_seo_1`
- `03_MEDIA_PROCESSING/audio_intelligence_seo_2`
- `03_MEDIA_PROCESSING/enhanced_image_pipeline_set_0_copy_1_2`
- `04_BUSINESS_TOOLS/heavenly_hands_leads_1`
- `04_BUSINESS_TOOLS/heavenly_hands_leads_1_1`
- `04_BUSINESS_TOOLS/suno-analytics-tools_1`
- `04_BUSINESS_TOOLS/suno-analytics-tools_2`
- `05_WEB_DEVELOPMENT/instagram-social-platforms-instagram-scraper_1`
- `05_WEB_DEVELOPMENT/instagram-social-platforms-instagram-scraper_2`
- `06_DATA_ANALYSIS/content_based_duplicate_analyzer_2`
- `06_DATA_ANALYSIS/data_utils_csv-prompt-analyzer_2`
- `06_DATA_ANALYSIS/deep_duplicate_analyzer_1`
- `07_MARKETING_SEO/hot_trending_content_engine_3`
- `07_MARKETING_SEO/miscellaneous_hot_trending_content_engine_1`
- `07_MARKETING_SEO/miscellaneous_hot_trending_content_engine_2`
- `07_MARKETING_SEO/seo-content-organizer_1`
- `07_MARKETING_SEO/seo-content-organizer_2`
- `07_MARKETING_SEO/seo_domination_engine_1`
- `07_MARKETING_SEO/seo_domination_engine_2`
- `08_UTILITIES_SCRIPTS/convert_vid_from_file-organizer_2`
- `08_UTILITIES_SCRIPTS/instagram_1`
- `08_UTILITIES_SCRIPTS/miscellaneous_simplify_1`
- `08_UTILITIES_SCRIPTS/miscellaneous_simplify_2`
- `08_UTILITIES_SCRIPTS/simplify_1`
- `08_UTILITIES_SCRIPTS/simplify_1_1`
- `08_UTILITIES_SCRIPTS/simplify_2`
- `08_UTILITIES_SCRIPTS/simplify_3`

## Recommended Next Step

Review queue folders should be compared semantically before quarantine:
- check whether only README text changed
- check whether the main `.py` changed materially
- check whether requirements diverged

If you want, the next safe pass is:
1. generate per-group diffs for the `41` review variants
2. auto-quarantine variants where only README copy differs
3. keep code-divergent variants separated but relabeled more clearly
