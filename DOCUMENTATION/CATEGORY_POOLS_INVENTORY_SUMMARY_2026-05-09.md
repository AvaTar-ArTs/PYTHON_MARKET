# Category pools inventory summary

Generated (UTC): 2026-05-09T22:26:00Z

All `rel_path` values in the CSV are **relative to** `--master`.

Full listing: [`CATEGORY_POOLS_INVENTORY_2026-05-09.csv`](CATEGORY_POOLS_INVENTORY_2026-05-09.csv)

Regenerate:

```bash
# category pools (PYTHON_MARKETPLACE_MASTER):
python3 tools/inventory_category_pools.py --date YYYY-MM-DD
# full tree by top-level folder (example: my-supremepowers):
python3 tools/inventory_category_pools.py --master /Users/steven/my-supremepowers \
  --discover-pools --date YYYY-MM-DD
```

Path naming: `rel_path` is always relative to `--master` (no repeated absolute prefixes).

See also: [PATH_LIST_FORMAT_CONVENTION.md](PATH_LIST_FORMAT_CONVENTION.md)

| Pool | Files | Size (MB) | .py | .md | .html |
|------|------:|----------:|----:|----:|------:|
| `01_AI_LLM_TOOLS` | 986 | 55.5 | 501 | 243 | 241 |
| `02_AUTOMATION_BOTS` | 318 | 5.89 | 261 | 33 | 23 |
| `03_MEDIA_PROCESSING` | 337 | 15.14 | 265 | 36 | 35 |
| `04_BUSINESS_TOOLS` | 62 | 1.38 | 57 | 2 | 2 |
| `05_WEB_DEVELOPMENT` | 550 | 31.84 | 257 | 147 | 145 |
| `06_DATA_ANALYSIS` | 164 | 2.95 | 153 | 5 | 5 |
| `07_MARKETING_SEO` | 81 | 2.32 | 76 | 2 | 2 |
| `08_UTILITIES_SCRIPTS` | 105 | 27.72 | 100 | 2 | 2 |

## Subfolder file counts (top 12 per pool)

### `01_AI_LLM_TOOLS`

- `ai_collection`: 152 files
- `multi_purpose_ai`: 152 files
- `ai_platform`: 152 files
- `ai_project`: 151 files
- `llm_training_framework`: 82 files
- `fine_tuning`: 52 files
- `multi_llm_systems`: 52 files
- `newly_added`: 52 files
- `voice_speech`: 52 files
- `ai_agents`: 52 files
- `llm_orchestration`: 19 files
- `content_generation`: 8 files
- _… and 2 more subfolders_

### `02_AUTOMATION_BOTS`

- `utility_scripts`: 82 files
- `instagram_automation`: 50 files
- `newly_added`: 50 files
- `web_scrapers`: 50 files
- `data_extractors`: 50 files
- `youtube_automation`: 30 files
- `<root>`: 3 files
- `file_management`: 3 files

### `03_MEDIA_PROCESSING`

- `auto_tagging`: 96 files
- `video_editing`: 52 files
- `newly_added`: 50 files
- `audio_transcription`: 50 files
- `image_processing`: 50 files
- `gallery_systems`: 22 files
- `image_upscaling`: 9 files
- `<root>`: 5 files
- `image_gallery`: 3 files

### `04_BUSINESS_TOOLS`

- `newly_added`: 50 files
- `<root>`: 5 files
- `analytics_dashboards`: 4 files
- `lead_generation`: 3 files

### `05_WEB_DEVELOPMENT`

- `python_module`: 295 files
- `github_repo`: 72 files
- `dev_tools`: 57 files
- `newly_added`: 50 files
- `api_services`: 50 files
- `website_generators`: 12 files
- `mcp_protocol`: 9 files
- `<root>`: 5 files

### `06_DATA_ANALYSIS`

- `data_cleaners`: 50 files
- `csv_tools`: 50 files
- `newly_added`: 50 files
- `research`: 9 files
- `<root>`: 5 files

### `07_MARKETING_SEO`

- `newly_added`: 50 files
- `seo_tools`: 26 files
- `<root>`: 5 files

### `08_UTILITIES_SCRIPTS`

- `file_utilities`: 50 files
- `newly_added`: 50 files
- `<root>`: 5 files

