# Parallel Marketplace System Design

Date: 2026-04-26  
Scope: Integrated design for scan pipeline, repo architecture, marketplace flow, and docs consistency.

## Goals

- Run four workstreams in parallel without creating artifact drift.
- Establish one canonical artifact model that scripts and docs both consume.
- Separate operational vs derived vs historical assets so cleanup is safe.
- Improve marketplace throughput by stabilizing data inputs and validation.

## Non-Goals

- Rewriting all legacy scripts immediately.
- Deleting historical reports by default.
- Introducing a heavy orchestration platform.

## Recommended Strategy

Use orchestrated parallel lanes with a shared control plane:

1. Parallel execution for independent work.
2. Shared contracts for naming, location, schema, and freshness.
3. Integration checkpoints after each lane wave.
4. Small merge-safe commits with explicit verification evidence.

## Control Plane

The control plane is a set of repository contracts (not a new service).

- Artifact Contract
  - Canonical filename
  - Purpose
  - Owner script
  - Source inputs
  - Consumers
  - Freshness/staleness policy
- Directory Contract
  - `operational` (live inputs/outputs)
  - `derived` (rebuildable convenience reports)
  - `historical` (snapshot/reference)
- Done Contract (per lane)
  - Required checks
  - Required docs updates
  - Compatibility checks
- Merge Contract
  - No unilateral canonical rename
  - Manifest update required for schema/name changes
  - Cross-lane consistency check before merge

## Shared Data and Artifact Model

Define artifact tiers and keep them in a checked-in manifest:

- Tier 1: Canonical operational artifacts (authoritative)
- Tier 2: Derived convenience artifacts (rebuildable)
- Tier 3: Historical snapshots (non-authoritative)

Each manifest entry includes:

- `artifact_id`
- `path`
- `tier`
- `owner`
- `inputs`
- `consumers`
- `refresh_trigger`
- `staleness_policy`
- `schema_ref` (optional)
- `notes`

This manifest is the single source for both scripts and docs.

## Implementation Truth

`DOCUMENTATION/artifact_manifest.json` is the implementation truth for artifact identity, tier, ownership, and consumer wiring. If code or docs disagree with this manifest, update the manifest first and treat downstream references as stale until synchronized.

## Four Parallel Lanes

### Lane A: Canonical Scan Pipeline

- Provide one deterministic scan runner for Tier 1 outputs.
- Emit metadata (timestamp, row count, source roots).
- Validate required outputs and schema shape.
- Fail fast on missing/invalid outputs.

### Lane B: Repo Cleanup Architecture

- Enforce folder policy by tier.
- Add dry-run move planner before applying changes.
- Preserve historical artifacts with clear labels.
- Keep operations reversible where possible.

### Lane C: Marketplace Production Flow

- Make packaging/listing consumers read only Tier 1 artifacts.
- Remove hidden assumptions and hardcoded roots.
- Add explicit env overrides and actionable errors.
- Add smoke checks before publish/export steps.

### Lane D: Docs System Redesign

- Generate/update artifact references from manifest.
- Mark historical docs clearly as snapshot/reference.
- Add "last verified" and "source artifacts" metadata to operational docs.
- Add docs integrity check to detect stale references.

## Execution Plan (Parallel Waves)

### Wave 1: Contracts and Validation Base

- Create artifact manifest format and seed entries.
- Build validators for artifact presence and schema checks.
- Add consistency checker for docs references.

### Wave 2: Lane Implementations

- Wire scan runner to manifest.
- Wire marketplace consumers to canonical inputs.
- Add cleanup planner and dry-run reporting.
- Add docs sync/update routines.

### Wave 3: Convergence and Hardening

- Run full cross-lane consistency checks.
- Resolve incompatibilities and finalize naming/location.
- Establish recurring maintenance commands and quickstart.

## Verification Gates

Before claiming completion for any wave:

1. Artifact checks pass (existence + schema where applicable).
2. Consumer smoke tests pass.
3. Docs reference integrity check passes.
4. Git diff audit confirms only intended changes.

Rollout verification evidence is tracked in `DOCUMENTATION/PARALLEL_SYSTEM_ROLLOUT_REPORT.md`.

## Risks and Mitigations

- Risk: Cross-lane schema drift.
  - Mitigation: manifest ownership + compatibility gate.
- Risk: Historical docs mistaken as operational.
  - Mitigation: explicit historical banners and metadata.
- Risk: Cleanup removes needed files.
  - Mitigation: dry-run planner and reversible moves first.

## Success Criteria

- One accepted canonical artifact model used by code and docs.
- Marketplace scripts consume canonical Tier 1 inputs only.
- Docs do not reference stale/non-canonical artifacts as current truth.
- Parallel lane changes merge without recurring naming/path regressions.

## Next Step

Ready to set up for implementation:

1. Create a worktree for isolated multi-wave execution.
2. Produce an implementation task plan from this design.
3. Execute lanes in parallel with validation at each wave.
