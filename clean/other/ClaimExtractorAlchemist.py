#!/usr/bin/env python3
"""
ClaimExtractorAlchemist (Baseline)
Extracts "claim-like" sentences from OCR text in results/**/*.json.

This is a deterministic baseline (no LLM required) to:
- identify candidate assertions
- attach provenance (file, page, document metadata if present)
- prep for later LLM enrichment (roles, subject/object normalization)

Outputs:
- claims.json
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import Any, Dict, List

from tqdm import tqdm

from alchemy_utils import safe_read_json, safe_write_json, sha1


SENT_SPLIT = re.compile(r"(?<=[\.\?\!])\s+")
# A very conservative "claim trigger" list — customize later.
TRIGGERS = re.compile(
    r"\b(alleged|alleges|accused|reported|states|testified|said|claims?|admitted|denied|told|confirmed|indicated)\b",
    re.I,
)


def extract_claim_sentences(text: str, max_per_page: int = 25) -> List[str]:
    if not text:
        return []
    t = " ".join(text.split())
    sents = SENT_SPLIT.split(t)
    claims = [s.strip() for s in sents if len(s.strip()) >= 40 and TRIGGERS.search(s)]
    return claims[:max_per_page]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Extract claim-like sentences with provenance (baseline, no LLM)."
    )
    parser.add_argument(
        "--results-dir", default="./results", help="Path to results directory"
    )
    parser.add_argument("--output", default="claims.json", help="Output JSON")
    parser.add_argument(
        "--max-per-page", type=int, default=25, help="Max extracted sentences per page"
    )
    args = parser.parse_args()

    results_dir = Path(args.results_dir)
    pages = []
    for p in tqdm(list(results_dir.glob("**/*.json")), desc="Loading pages"):
        data = safe_read_json(p)
        if not data:
            continue
        rel = p.relative_to(results_dir)
        pages.append({"page_id": p.stem, "path": str(rel), **data})

    claims_out: List[Dict[str, Any]] = []

    for page in tqdm(pages, desc="Extracting claims"):
        text = page.get("full_text") or ""
        extracted = extract_claim_sentences(text, max_per_page=args.max_per_page)
        meta = page.get("document_metadata") or {}
        for sent in extracted:
            cid = sha1(f"{page['page_id']}::{sent}")[:12]
            claims_out.append(
                {
                    "claim_id": f"claim_{cid}",
                    "text": sent,
                    "provenance": {
                        "page_id": page["page_id"],
                        "path": page["path"],
                        "document_number": meta.get("document_number"),
                        "page_number": meta.get("page_number"),
                        "document_type": meta.get("document_type"),
                        "date": meta.get("date"),
                    },
                    "entities_on_page": page.get("entities") or {},
                    "status": "candidate",
                }
            )

    out = {
        "total_pages_scanned": len(pages),
        "total_claim_candidates": len(claims_out),
        "claims": claims_out,
    }
    safe_write_json(Path(args.output), out)
    print(f"✅ Wrote {args.output} ({len(claims_out)} claim candidates)")


if __name__ == "__main__":
    main()
