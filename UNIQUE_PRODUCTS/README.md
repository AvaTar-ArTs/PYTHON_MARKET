# Unique products (advanced SKUs)

These are **additional sellable utilities** beyond `GAP_PRODUCTS/`: tighter **positioning**, slightly **deeper** logic, and clear **buyer** (batch LLM spend, data QA, Python sellers).

| Folder | Buyer | Unique angle |
|--------|---------|----------------|
| [token_budget_estimator](token_budget_estimator/) | Teams batching LLM calls | **Cost / token budget** before you run—reduces bill shock |
| [csv_schema_diff](csv_schema_diff/) | Ops, analysts, engineers | **Schema / column drift** between two CSV exports—not just merge |
| [import_requirements_audit](import_requirements_audit/) | Developers shipping zips | **Imports vs requirements.txt** mismatch audit for Gumroad/Codester packages |

Each folder: `README.md`, `requirements.txt`, `LICENSE.txt`, main script(s).

**Positioning:** “Advanced” = **decision support** (money, schema truth, dependency truth)—not more raw scripts.

See also: [DOCUMENTATION/USABLE_VERSUS_CATALOG.md](../DOCUMENTATION/USABLE_VERSUS_CATALOG.md)
