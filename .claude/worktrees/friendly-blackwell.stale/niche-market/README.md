# Niche market playbooks

Each subfolder is a **defined niche**: who buys, what they search for, price band, proof, and starter listing copy. Link shipped code from `../GAP_PRODUCTS/` or `../FINISHED_PRODUCTS/` when you have a matching SKU.

## Index

| Folder | Niche | Primary buyer | Gap product |
|--------|--------|----------------|-------------|
| [ecommerce-csv-operations](ecommerce-csv-operations/) | Merge/dedupe CSVs without Excel hell | Ops, Shopify admins | [csv_safe_merge](../GAP_PRODUCTS/csv_safe_merge/) |
| [podcast-audio-ops](podcast-audio-ops/) | Media manifest before batch work | Podcasters, editors | [media_inventory_manifest](../GAP_PRODUCTS/media_inventory_manifest/) |
| [llm-batch-builders](llm-batch-builders/) | File-driven LLM runs (not chat UI) | Indie hackers, automation | [llm_prompt_batch](../GAP_PRODUCTS/llm_prompt_batch/) |
| [seo-folder-audits](seo-folder-audits/) | Folder tree → CSV for audits & migrations | SEOs, PMs, devs | [directory_tree_csv](../GAP_PRODUCTS/directory_tree_csv/) |

## Files in every niche folder

| File | Purpose |
|------|---------|
| `NICHE_PROFILE.md` | Pitch, persona, search clusters, supply gap, repo links, risks |
| `LISTING_STARTER.md` | Paste-ready Gumroad / Fiverr / Upwork copy |
| `SEO_KEYWORDS.txt` | Primary + long-tail keywords to validate |
| `PACKAGE_CHECKLIST.md` | What to zip and verify before publishing |

Machine index: [niches.json](niches.json)

## How to use

1. Read `NICHE_PROFILE.md` in a niche.
2. Validate keywords in `SEO_KEYWORDS.txt` with your SEO tool.
3. Copy `LISTING_STARTER.md` into marketplaces; adjust price and proof.
4. Follow `PACKAGE_CHECKLIST.md` before shipping the zip.

## Add a new niche

Copy `_TEMPLATE/` files into `your-niche-slug/` and fill in.
