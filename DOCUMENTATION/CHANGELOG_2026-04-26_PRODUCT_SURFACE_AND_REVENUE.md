# Product Surface And Revenue Changelog

**Date:** 2026-04-26  
**Scope:** Sellable product review, duplicate-product decisioning, strongest SKU identification, and monetization direction.

## Summary

This pass focused on the product layer rather than the operational tooling. The goal was to separate the strongest sellable utilities from the noisier bundle surface and to identify additional revenue paths beyond one-time digital downloads.

## Product findings

### Strongest current sellable SKUs

These have the clearest buyer story and the least cleanup burden:

- [GAP_PRODUCTS/csv_safe_merge](../GAP_PRODUCTS/csv_safe_merge/README.md)
- [UNIQUE_PRODUCTS/csv_schema_diff](../UNIQUE_PRODUCTS/csv_schema_diff/README.md)
- [UNIQUE_PRODUCTS/token_budget_estimator](../UNIQUE_PRODUCTS/token_budget_estimator/README.md)
- [UNIQUE_PRODUCTS/import_requirements_audit](../UNIQUE_PRODUCTS/import_requirements_audit/README.md)

### Strong next-wave candidates

These are promising, but they read more like starter products or need sharper positioning:

- [ORIGINAL_PRODUCTS_v2/doc_contradiction_finder](../ORIGINAL_PRODUCTS_v2/doc_contradiction_finder/README.md)
- [ORIGINAL_PRODUCTS_v2/workflow_lint](../ORIGINAL_PRODUCTS_v2/workflow_lint/README.md)
- [ORIGINAL_PRODUCTS_v2/bundle_builder](../ORIGINAL_PRODUCTS_v2/bundle_builder/README.md)

## Product risks identified

### Listing-to-code mismatch

Some listings currently promise more than the underlying code does.

- [ORIGINAL_PRODUCTS_v2/doc_contradiction_finder/LISTING.md](../ORIGINAL_PRODUCTS_v2/doc_contradiction_finder/LISTING.md)
  currently reads more capable than the implementation in
  [src/main.py](../ORIGINAL_PRODUCTS_v2/doc_contradiction_finder/src/main.py)
- [ORIGINAL_PRODUCTS_v2/workflow_lint/src/main.py](../ORIGINAL_PRODUCTS_v2/workflow_lint/src/main.py)
  behaves more like a starter linter scaffold than a polished product
- [ORIGINAL_PRODUCTS_v2/bundle_builder/src/main.py](../ORIGINAL_PRODUCTS_v2/bundle_builder/src/main.py)
  is useful, but currently closer to a packaging helper than a premium standalone SKU

### Product-surface ambiguity

`FINISHED_PRODUCTS` still contains suffix and variant naming that reduces buyer confidence if exposed directly:

- `simplify_*`
- `instagram-social-platforms-instagram-scraper*`
- `heavenly_hands_leads_*`

This is partly reduced by the quarantine move, but not fully resolved yet.

## Duplicate-product decisions

### Safe quarantine outcome

`29` docs-only variants were moved out of the active `FINISHED_PRODUCTS` surface into:

- [FINISHED_PRODUCTS/_QUARANTINE_DOCS_ONLY_20260426_134711](../FINISHED_PRODUCTS/_QUARANTINE_DOCS_ONLY_20260426_134711)

Supporting records:

- [finished_products_semantic_diff_report_20260426_134711.csv](finished_products_semantic_diff_report_20260426_134711.csv)
- [finished_products_quarantine_moves_20260426_134711.csv](finished_products_quarantine_moves_20260426_134711.csv)

### Remaining manual review items

Still pending human judgment:

- `manual_review_light`: `4`
- `manual_review_code`: `4`
- `keep_separate_for_now`: `4`

These remain active because auto-merging or auto-removing them would risk losing meaningful code differences.

## Revenue direction added

The repo supports more than one revenue model. The strongest adjacent plays are:

1. Micro-utility packs built around the best CLIs
2. Service-backed variants of the weaker starter products
3. Job-based bundles such as CSV operations, prompt cost control, and dependency audits
4. Audits as lead-generation offers for Upwork and Fiverr
5. Lite, Pro, and Custom offer ladders for each strong SKU
6. Small SaaS experiments seeded from the clearest tools instead of from the full repo

## Best initial revenue anchors

The best first three offers remain:

1. [csv_safe_merge](../GAP_PRODUCTS/csv_safe_merge/README.md)
2. [csv_schema_diff](../UNIQUE_PRODUCTS/csv_schema_diff/README.md)
3. [token_budget_estimator](../UNIQUE_PRODUCTS/token_budget_estimator/README.md)

These are the most defensible mix of:

- clear problem
- understandable CLI behavior
- easy marketplace explanation
- lower cleanup risk

## Suggested next steps

1. Tighten buyer-facing copy for the top three SKUs.
2. Relabel starter products as templates, scaffolds, or service-backed offers.
3. Resolve the remaining `FINISHED_PRODUCTS` review queue.
4. Create a simple pricing and channel matrix for Gumroad, Upwork, and Fiverr.
