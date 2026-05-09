# Parallel Marketplace System Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Implement a manifest-driven control plane that stabilizes scan artifacts, marketplace consumers, cleanup operations, and docs references without breaking current workflows.

**Architecture:** Add a central artifact manifest and lightweight validator tools, then wire scan producers and marketplace consumers to that shared contract. Keep cleanup and docs synchronization non-destructive first (dry-run + report modes), then apply changes after verification gates pass.

**Tech Stack:** Python 3 scripts, CSV/Markdown artifacts, pytest/CLI verification, git worktree workflow.

---

### Task 1: Create artifact manifest and schema baseline

**Files:**
- Create: `DOCUMENTATION/artifact_manifest.json`
- Create: `DOCUMENTATION/artifact_manifest.schema.json`
- Modify: `docs/plans/2026-04-26-parallel-marketplace-system-design.md`
- Test: `tests/test_artifact_manifest.py`

**Step 1: Write the failing test**

Add tests that require:
- required top-level keys,
- each artifact entry includes `artifact_id`, `path`, `tier`, `owner`, `consumers`,
- tier value in `{tier1, tier2, tier3}`.

**Step 2: Run test to verify it fails**

Run: `pytest -q tests/test_artifact_manifest.py`
Expected: FAIL because manifest/schema files do not exist yet.

**Step 3: Write minimal implementation**

Create both manifest files with initial entries for:
- `COMPREHENSIVE_CONTENT_SCAN.csv`
- `COMPREHENSIVE_SCAN_RESULTS.csv`
- `DISCOVERED_CONTENT.csv`
- `CONTENT_SCAN_SUMMARY.md`
- `COMPREHENSIVE_SCAN_SUMMARY.md`

Update design doc with one short section linking to the manifest as implementation truth.

**Step 4: Run test to verify it passes**

Run: `pytest -q tests/test_artifact_manifest.py`
Expected: PASS.

**Step 5: Commit**

Run:
`git add DOCUMENTATION/artifact_manifest.json DOCUMENTATION/artifact_manifest.schema.json docs/plans/2026-04-26-parallel-marketplace-system-design.md tests/test_artifact_manifest.py && git commit -m "feat: add artifact manifest baseline"`

---

### Task 2: Build artifact validator CLI

**Files:**
- Create: `tools/validate_artifacts.py`
- Modify: `DOCUMENTATION/artifact_manifest.json`
- Test: `tests/test_validate_artifacts.py`

**Step 1: Write the failing test**

Add tests for:
- missing file path returns non-zero,
- valid files return zero,
- output prints per-artifact status line.

**Step 2: Run test to verify it fails**

Run: `pytest -q tests/test_validate_artifacts.py`
Expected: FAIL because validator script does not exist.

**Step 3: Write minimal implementation**

Implement `tools/validate_artifacts.py` to:
- load manifest,
- check filesystem presence,
- return non-zero on missing tier1 artifacts.

**Step 4: Run test to verify it passes**

Run: `pytest -q tests/test_validate_artifacts.py`
Expected: PASS.

**Step 5: Commit**

Run:
`git add tools/validate_artifacts.py tests/test_validate_artifacts.py DOCUMENTATION/artifact_manifest.json && git commit -m "feat: add manifest-based artifact validator"`

---

### Task 3: Add docs reference integrity checker

**Files:**
- Create: `tools/check_docs_artifact_refs.py`
- Modify: `DOCUMENTATION/REPO_COMPONENTS_REANALYSIS.md`
- Modify: `DOCUMENTATION/DEEPDIVE_ARTIFACTS_CLUSTER_ANALYSIS.md`
- Test: `tests/test_check_docs_artifact_refs.py`

**Step 1: Write the failing test**

Add tests that fail when docs reference unknown artifact names not in manifest.

**Step 2: Run test to verify it fails**

Run: `pytest -q tests/test_check_docs_artifact_refs.py`
Expected: FAIL because checker does not exist.

**Step 3: Write minimal implementation**

Implement checker to:
- parse manifest artifact names,
- scan selected docs for artifact tokens,
- report unknown tokens and return non-zero.

Adjust the two docs to remove/annotate out-of-contract references.

**Step 4: Run test to verify it passes**

Run: `pytest -q tests/test_check_docs_artifact_refs.py`
Expected: PASS.

**Step 5: Commit**

Run:
`git add tools/check_docs_artifact_refs.py tests/test_check_docs_artifact_refs.py DOCUMENTATION/REPO_COMPONENTS_REANALYSIS.md DOCUMENTATION/DEEPDIVE_ARTIFACTS_CLUSTER_ANALYSIS.md && git commit -m "feat: add docs artifact reference integrity check"`

---

### Task 4: Wire scan producers to manifest contract

**Files:**
- Modify: `comprehensive_scan.py`
- Modify: `comprehensive_content_scan.py`
- Modify: `python-marketplace-inventory/comprehensive_scan.py`
- Modify: `python-marketplace-inventory/comprehensive_content_scan.py`
- Test: `tests/test_scan_outputs_contract.py`

**Step 1: Write the failing test**

Create test asserting scan scripts emit expected tier1 filenames and metadata fields.

**Step 2: Run test to verify it fails**

Run: `pytest -q tests/test_scan_outputs_contract.py`
Expected: FAIL due to missing contract assertions/output mismatch.

**Step 3: Write minimal implementation**

Add small shared helper or inline logic to:
- normalize output names to manifest contract,
- emit metadata (timestamp, row count).

**Step 4: Run test to verify it passes**

Run: `pytest -q tests/test_scan_outputs_contract.py`
Expected: PASS.

**Step 5: Commit**

Run:
`git add comprehensive_scan.py comprehensive_content_scan.py python-marketplace-inventory/comprehensive_scan.py python-marketplace-inventory/comprehensive_content_scan.py tests/test_scan_outputs_contract.py && git commit -m "feat: align scan producers with artifact contract"`

---

### Task 5: Wire marketplace consumers to tier1 inputs

**Files:**
- Modify: `run_all_marketplaces.py`
- Modify: `create_comprehensive_package.py`
- Modify: `AUTOMATED_LISTING_UPLOADER.py`
- Modify: `codester_uploader.py`
- Modify: `fiverr_uploader.py`
- Modify: `gumroad_uploader.py`
- Modify: `upwork_uploader.py`
- Test: `tests/test_marketplace_input_contract.py`

**Step 1: Write the failing test**

Test that each consumer:
- resolves inputs through `MARKETPLACE_ROOT` + manifest names,
- fails with actionable error when required tier1 artifact missing.

**Step 2: Run test to verify it fails**

Run: `pytest -q tests/test_marketplace_input_contract.py`
Expected: FAIL on current mixed assumptions.

**Step 3: Write minimal implementation**

Centralize input resolution helper and use it in all listed scripts.

**Step 4: Run test to verify it passes**

Run: `pytest -q tests/test_marketplace_input_contract.py`
Expected: PASS.

**Step 5: Commit**

Run:
`git add run_all_marketplaces.py create_comprehensive_package.py AUTOMATED_LISTING_UPLOADER.py codester_uploader.py fiverr_uploader.py gumroad_uploader.py upwork_uploader.py tests/test_marketplace_input_contract.py && git commit -m "feat: enforce tier1 artifact inputs in marketplace flow"`

---

### Task 6: Add cleanup planner with dry-run mode

**Files:**
- Create: `tools/plan_artifact_cleanup.py`
- Modify: `verify_before_delete.py`
- Modify: `EMPIRE_VERSIONS_ANALYSIS.md`
- Test: `tests/test_plan_artifact_cleanup.py`

**Step 1: Write the failing test**

Require:
- dry-run prints proposed move list,
- no file changes happen in dry-run mode,
- historical tier artifacts route to archive target.

**Step 2: Run test to verify it fails**

Run: `pytest -q tests/test_plan_artifact_cleanup.py`
Expected: FAIL because planner does not exist.

**Step 3: Write minimal implementation**

Implement planner that reads manifest tiers and produces action table.
Integrate a pointer in `verify_before_delete.py` to use planner first.

**Step 4: Run test to verify it passes**

Run: `pytest -q tests/test_plan_artifact_cleanup.py`
Expected: PASS.

**Step 5: Commit**

Run:
`git add tools/plan_artifact_cleanup.py verify_before_delete.py EMPIRE_VERSIONS_ANALYSIS.md tests/test_plan_artifact_cleanup.py && git commit -m "feat: add dry-run artifact cleanup planner"`

---

### Task 7: Add docs sync metadata and generation checks

**Files:**
- Modify: `MASTER_INDEX.md`
- Modify: `COMPREHENSIVE_CONTENT_SCAN_RESULTS.md`
- Modify: `DOCUMENTATION/REPO_COMPONENTS_REANALYSIS.md`
- Create: `tools/update_docs_artifact_metadata.py`
- Test: `tests/test_update_docs_artifact_metadata.py`

**Step 1: Write the failing test**

Require each operational doc to include:
- `Last verified`,
- `Source artifacts` block.

**Step 2: Run test to verify it fails**

Run: `pytest -q tests/test_update_docs_artifact_metadata.py`
Expected: FAIL due to missing metadata blocks.

**Step 3: Write minimal implementation**

Implement metadata updater and apply to the three docs.

**Step 4: Run test to verify it passes**

Run: `pytest -q tests/test_update_docs_artifact_metadata.py`
Expected: PASS.

**Step 5: Commit**

Run:
`git add MASTER_INDEX.md COMPREHENSIVE_CONTENT_SCAN_RESULTS.md DOCUMENTATION/REPO_COMPONENTS_REANALYSIS.md tools/update_docs_artifact_metadata.py tests/test_update_docs_artifact_metadata.py && git commit -m "feat: add docs artifact metadata sync"`

---

### Task 8: Cross-lane convergence and verification gate

**Files:**
- Create: `tools/verify_parallel_system.py`
- Modify: `QUICK_START.md`
- Modify: `MARKETPLACE_SCRIPTS_README.md`
- Test: `tests/test_verify_parallel_system.py`

**Step 1: Write the failing test**

Require verification command to run:
- artifact validator,
- docs reference check,
- marketplace input smoke checks.

**Step 2: Run test to verify it fails**

Run: `pytest -q tests/test_verify_parallel_system.py`
Expected: FAIL because orchestrator script does not exist.

**Step 3: Write minimal implementation**

Implement `tools/verify_parallel_system.py` to chain checks and aggregate exit code.
Add usage docs in quickstart/readme.

**Step 4: Run test to verify it passes**

Run: `pytest -q tests/test_verify_parallel_system.py`
Expected: PASS.

**Step 5: Commit**

Run:
`git add tools/verify_parallel_system.py QUICK_START.md MARKETPLACE_SCRIPTS_README.md tests/test_verify_parallel_system.py && git commit -m "feat: add parallel-system verification gate"`

---

### Task 9: Final wave verification and release note

**Files:**
- Modify: `docs/plans/2026-04-26-parallel-marketplace-system-design.md`
- Create: `DOCUMENTATION/PARALLEL_SYSTEM_ROLLOUT_REPORT.md`

**Step 1: Run full verification suite**

Run:
- `python3 tools/validate_artifacts.py`
- `python3 tools/check_docs_artifact_refs.py`
- `python3 tools/verify_parallel_system.py`
- `pytest -q tests`

Expected: all pass (or documented expected skips).

**Step 2: Document results**

Write rollout report with:
- commands run,
- pass/fail status,
- known exceptions,
- next maintenance cadence.

**Step 3: Commit**

Run:
`git add docs/plans/2026-04-26-parallel-marketplace-system-design.md DOCUMENTATION/PARALLEL_SYSTEM_ROLLOUT_REPORT.md && git commit -m "docs: publish parallel system rollout verification"`

---

Plan complete and saved to `docs/plans/2026-04-26-parallel-marketplace-system-implementation-plan.md`. Two execution options:

**1. Subagent-Driven (this session)** - I dispatch fresh subagent per task, review between tasks, fast iteration

**2. Parallel Session (separate)** - Open new session with executing-plans, batch execution with checkpoints

Which approach?
