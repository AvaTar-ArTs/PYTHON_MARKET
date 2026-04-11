# Niche: SEO & technical folder audits

## One-line pitch

**SEOs, technical PMs, and dev leads** pay for a **portable folder audit** (paths, depth, file sizes) because screenshots and “trust me” migrations fail—and enterprise tools are overkill.

## Buyer persona

- **Role:** SEO consultant, web agency PM, developer doing migrations or cleanup.
- **Budget band:** $29–$149 for a utility; $500+ if you bundle reporting + consulting.
- **Where they search:** “export folder structure csv”, “site file inventory spreadsheet”, “directory tree csv python”.

## Search / intent clusters (validate in Keyword Planner)

- export directory listing csv
- folder structure spreadsheet audit
- website file inventory python
- crawl folder tree for seo migration

## Supply gap

| Typical bad result | Your offer |
|--------------------|------------|
| Manual Finder / Excel | **CLI** → CSV with depth, size, file flag |
| Heavy crawlers | **Local** `tree_to_csv.py` (stdlib)—no server |

## Proof to ship

- [ ] Record: run on a sample `public/` or theme folder; open CSV in Sheets.
- [ ] Show `--max-depth` for large repos.

## Linked products in this repo

- `GAP_PRODUCTS/directory_tree_csv/`
- `07_MARKETING_SEO/seo_tools`, `05_WEB_DEVELOPMENT`

## Risks / compliance

- Tool reads **local disk only**; do not imply you crawl live URLs unless you ship a different script.
