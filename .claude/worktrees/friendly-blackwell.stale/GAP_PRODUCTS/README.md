# Gap products (high intent → few buyable options)

These are **small, shippable utilities**—**usable** items (run + README + deps), not bulk catalog noise. See **[DOCUMENTATION/USABLE_VERSUS_CATALOG.md](../DOCUMENTATION/USABLE_VERSUS_CATALOG.md)** for *usable vs everything* in this repo.

These fill niches where people search heavily but marketplaces mostly show **fragments** (forum posts, messy repos) instead of a **clear product**.

| Folder | Problem solved | Primary audience |
|--------|----------------|------------------|
| [csv_safe_merge](csv_safe_merge/) | Merge/dedupe CSVs from the CLI without writing pandas from scratch each time | Ops, ecommerce — [ecommerce-csv-operations](../niche-market/ecommerce-csv-operations/) |
| [llm_prompt_batch](llm_prompt_batch/) | Run many prompts from a file with logging and optional OpenAI calls | Builders — [llm-batch-builders](../niche-market/llm-batch-builders/) |
| [media_inventory_manifest](media_inventory_manifest/) | Emit a CSV manifest of audio/video files before batch processing | Podcasters — [podcast-audio-ops](../niche-market/podcast-audio-ops/) |
| [directory_tree_csv](directory_tree_csv/) | Export a folder tree to CSV for audits / SEO / migration | PMs, SEOs, devs — playbook: [niche-market/seo-folder-audits](../niche-market/seo-folder-audits/) |

**Use:** Zip any folder → Gumroad/Codester/Fiverr deliverable. Extend code; do not resell unchanged as someone else’s work if your license forbids it.

**Parent docs:** [DOCUMENTATION/SEARCH_SUPPLY_GAP_MATRIX.md](../DOCUMENTATION/SEARCH_SUPPLY_GAP_MATRIX.md) · [Niche playbooks](../niche-market/README.md)
