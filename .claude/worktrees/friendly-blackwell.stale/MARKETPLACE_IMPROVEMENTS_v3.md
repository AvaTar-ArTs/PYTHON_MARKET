# Improvements v3 — checklist

**Full analysis:** [MARKETPLACE_IMPROVEMENTS_ROADMAP.md](MARKETPLACE_IMPROVEMENTS_ROADMAP.md) (section 3)

Prerequisites: **v2 exit criteria** met (paths + AUTO_LISTINGS story + README pointer).

## Automation and metadata

- [ ] **V3-1** Manifest generator: walk `01`–`08`, emit counts / subfolders / optional quality flags
- [ ] **V3-2** Pick one pilot category; add 3–10 hero scripts with `requirements.txt` + smoke test
- [ ] **V3-3** Root `.env.example` + per-marketplace README for extra keys only

## Pipeline and parity

- [ ] **V3-4** Map `SEO_OPTIMIZED_LISTINGS` ↔ `AUTO_LISTINGS/LISTING_DATA` (IDs or slugs)
- [ ] **V3-5** SELLFY uploader: batch/dry-run/report closer to Gumroad uploader
- [ ] **V3-6** `backup/README.md`: retention and what belongs there

---

**Exit:** One command refreshes category stats; one category has a gold-standard bundle documented.
