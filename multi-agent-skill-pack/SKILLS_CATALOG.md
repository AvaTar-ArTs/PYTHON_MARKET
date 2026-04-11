# Skills Catalog -- Multi-Agent Skill Pack

## Complete Skill Reference

All 7 skills included in the Multi-Agent Skill Pack. Each skill is defined in `.skill-lock.json` and deployed to your agents automatically by the installer.

---

## ToolUniverse Skills

Skills built for scientific computing, bioinformatics, and data pipeline workflows.

---

### 1. clinical-trial-design

**Category:** ToolUniverse -- Research  
**Agents:** All supported agents  
**Trigger phrases:** "design a clinical trial", "clinical trial protocol", "trial design"

#### Description

Generates comprehensive, statistically sound clinical trial protocols. Handles study design, power analysis, endpoint selection, randomization strategy, and regulatory compliance checks.

#### Capabilities

- **Study Design Selection** -- Chooses appropriate trial type (parallel, crossover, factorial, adaptive) based on research question
- **Sample Size Calculation** -- Performs power analysis with configurable alpha, power, effect size, and dropout rate
- **Endpoint Definition** -- Identifies primary and secondary endpoints with clinical justification
- **Randomization Strategy** -- Generates allocation sequences with block randomization and stratification
- **Statistical Analysis Plan** -- Specifies analysis methods (ANOVA, Cox regression, mixed models) with assumptions
- **Regulatory Compliance** -- Checks protocol against ICH-GCP, FDA 21 CFR, and EMA guidelines
- **Risk Assessment** -- Identifies potential risks and mitigation strategies

#### Example Usage

```
User: "Design a clinical trial for a new hypertension drug comparing it to standard care"

Agent: [Generates full protocol including Phase III parallel-group RCT design,
        n=480 (240 per arm), 90% power, alpha=0.05, primary endpoint: SBP change
        at 12 weeks, stratified randomization by age and baseline severity,
        ANCOVA analysis plan, ICH-GCP compliance checklist]
```

#### Output Format

Structured JSON protocol with sections for objectives, design, population, interventions, endpoints, sample size, randomization, blinding, statistical analysis, data management, ethics, and monitoring.

---

### 2. sequence-retrieval

**Category:** ToolUniverse -- Bioinformatics  
**Agents:** All supported agents  
**Trigger phrases:** "retrieve sequence", "get sequence data", "fetch biological sequence", "sequence lookup"

#### Description

Retrieves, filters, and analyzes biological sequence data from public databases including NCBI, Ensembl, and UniProt. Supports batch processing and custom filtering.

#### Capabilities

- **Database Query** -- Searches NCBI GenBank, RefSeq, Ensembl, and UniProt with structured queries
- **Sequence Retrieval** -- Downloads nucleotide or protein sequences in FASTA, GenBank, or JSON format
- **Batch Processing** -- Handles bulk retrieval from gene lists or accession numbers
- **Filter & Rank** -- Filters by organism, sequence length, annotation quality, and evidence level
- **Alignment Prep** -- Prepares sequences for downstream alignment (format conversion, masking, trimming)
- **Metadata Extraction** -- Pulls associated annotations, GO terms, and cross-references
- **Caching** -- Stores retrieved sequences locally to avoid redundant API calls

#### Example Usage

```
User: "Retrieve all human TP53 protein isoform sequences"

Agent: [Queries UniProt for TP53 (P04637), retrieves 12 isoform sequences,
        returns FASTA file with headers, caches locally, provides summary
        table of isoform lengths and functional differences]
```

#### Output Format

FASTA file with metadata JSON, plus optional CSV summary table.

---

### 3. setup

**Category:** ToolUniverse -- DevOps  
**Agents:** All supported agents  
**Trigger phrases:** "set up environment", "setup pipeline", "configure environment", "install dependencies"

#### Description

Automated environment configuration for data science and ML pipelines. Detects your system architecture, installs dependencies, configures environment variables, and validates the entire setup.

#### Capabilities

- **System Detection** -- Identifies OS, architecture, available GPUs, memory, and disk space
- **Dependency Resolution** -- Creates environment files (conda, pip, Docker) with pinned versions
- **GPU Detection** -- Checks for CUDA, cuDNN, ROCm availability and configures accordingly
- **Environment Creation** -- Sets up conda environments, virtualenvs, or containers
- **Config Generation** -- Produces configuration files for common tools (Jupyter, MLflow, WandB)
- **Validation Suite** -- Runs import tests, GPU tests, and benchmark scripts to confirm setup
- **Rollback Support** -- Creates snapshots before changes for easy rollback

#### Example Usage

```
User: "Set up a PyTorch environment with CUDA support for training"

Agent: [Detects Linux x86_64 with NVIDIA A100, CUDA 12.1 available,
        creates conda environment with PyTorch 2.1 + CUDA, installs
        torchinfo, wandb, mlflow, generates validation script,
        runs test confirming GPU is accessible and tensors work]
```

#### Output Format

Shell script + environment YAML config + validation report.

---

### 4. optimization

**Category:** ToolUniverse -- Performance  
**Agents:** All supported agents  
**Trigger phrases:** "optimize this", "performance optimization", "tune parameters", "find bottlenecks"

#### Description

Parameter tuning and performance optimization workflows. Includes hyperparameter search, memory profiling, I/O bottleneck detection, and computational complexity analysis.

#### Capabilities

- **Hyperparameter Search** -- Grid search, random search, Bayesian optimization with optuna integration
- **Memory Profiling** -- Identifies memory leaks, large allocations, and optimization opportunities
- **I/O Analysis** -- Detects disk and network I/O bottlenecks with specific recommendations
- **Complexity Analysis** -- Analyzes time and space complexity of code sections
- **Parallelization Suggestions** -- Identifies code sections that benefit from multiprocessing or async
- **Caching Strategy** -- Recommends caching layers (LRU, disk, Redis) with implementation code
- **Benchmark Generation** -- Creates reproducible benchmark scripts for before/after comparison

#### Example Usage

```
User: "Optimize this data loading pipeline -- it's too slow"

Agent: [Analyzes code, identifies DataLoader bottleneck (single worker, no pin_memory),
        suggests num_workers=8, pin_memory=True, prefetch_factor=2, adds caching
        for repeated lookups, generates benchmark showing 4.2x speedup]
```

#### Output Format

Optimized code diff + benchmark results + profiling report with flame graph.

---

## Custom Dev Skills

Skills built for developer productivity and code quality.

---

### 5. fix-tool

**Category:** Custom Dev -- Diagnostics  
**Agents:** All supported agents  
**Trigger phrases:** "fix my tool config", "tool not working", "diagnose tool issue", "repair configuration"

#### Description

Auto-diagnoses and repairs tool configuration issues across AI agents, APIs, and development tools. Scans your configs, identifies problems, and applies fixes with detailed explanations.

#### Capabilities

- **Config Scan** -- Reads and parses configuration files for known tools and agents
- **Error Pattern Matching** -- Matches symptoms against a database of known issues and fixes
- **Auto-Repair** -- Applies fixes for common issues (missing API keys, wrong endpoints, deprecated fields)
- **Validation** -- Tests repaired configs by making test calls or dry runs
- **Explanation** -- Provides clear before/after diffs explaining what was wrong and why
- **Backup** -- Saves original configs before making changes

#### Common Issues Detected

- Missing or malformed API keys
- Deprecated configuration fields
- Incorrect endpoint URLs or regions
- Permission and scope issues
- Version incompatibilities between tools
- Syntax errors in JSON/YAML configs
- Missing required fields

#### Example Usage

```
User: "My Claude Code MCP server isn't connecting"

Agent: [Scans claude_desktop_config.json, finds MCP server URL uses http
        instead of https, checks server logs, identifies timeout is too
        short (5s -> should be 30s), applies fixes, tests connection,
        confirms working]
```

#### Output Format

Diagnostic report (JSON) + patched config file + explanation summary.

---

### 6. optimize-descriptions

**Category:** Custom Dev -- Documentation  
**Agents:** All supported agents  
**Trigger phrases:** "rewrite this description", "improve this documentation", "make this clearer"

#### Description

Rewrites tool and skill descriptions, README files, API documentation, and any developer-facing text for maximum clarity and discoverability. Uses proven patterns from top-rated marketplace listings and open-source projects.

#### Capabilities

- **Clarity Scoring** -- Rates current text on clarity, completeness, and actionability
- **Audience Detection** -- Adjusts tone and detail level based on target audience (users, devs, managers)
- **Structure Optimization** -- Reorganizes content for logical flow and scannability
- **SEO Optimization** -- Improves discoverability in marketplace and search contexts
- **Consistency Check** -- Ensures terminology, formatting, and tone are consistent throughout
- **Before/After Comparison** -- Shows exactly what changed and why

#### Writing Patterns Used

- Problem-first intros (lead with the pain point)
- Feature-benefit mapping (not just what, but why it matters)
- Concrete examples over abstract descriptions
- Active voice and present tense
- Scannable structure with headers and lists
- Call-to-action endings

#### Example Usage

```
User: "Rewrite the description for my API wrapper library"

Agent: [Takes existing: "A library that wraps the FooBar API"
        Produces: "FooBar Python SDK -- Authenticate, query, and manage
        resources in the FooBar platform without leaving Python. Handles
        rate limiting, pagination, and error recovery automatically.
        Install with pip, configure with one env var, start building."]
```

#### Output Format

Rewritten text + clarity score (before/after) + change log with explanations.

---

### 7. optimize-skills

**Category:** Custom Dev -- Meta-Skill  
**Agents:** All supported agents  
**Trigger phrases:** "analyze my skills", "improve skill definitions", "skill audit", "optimize skills"

#### Description

Analyzes existing skill definitions for redundancy, ambiguity, coverage gaps, and effectiveness. Suggests concrete improvements with before/after comparisons. This is a meta-skill -- it improves your other skills.

#### Capabilities

- **Redundancy Detection** -- Finds skills with overlapping functionality that could be merged
- **Ambiguity Scoring** -- Identifies vague instructions, unclear triggers, or underspecified outputs
- **Coverage Analysis** -- Maps skill capabilities against common use cases to find gaps
- **Trigger Optimization** -- Improves trigger phrases for better agent recognition
- **Instruction Quality** -- Rates instructions on specificity, actionability, and completeness
- **Cross-Agent Compatibility** -- Checks that skills work correctly across all target agents
- **Version Management** -- Tracks skill versions and migration paths for updates

#### Audit Dimensions

| Dimension | What It Checks | Score Range |
|-----------|---------------|-------------|
| Specificity | Are instructions concrete and unambiguous? | 1-10 |
| Actionability | Can the agent execute directly? | 1-10 |
| Completeness | Are edge cases and error handling covered? | 1-10 |
| Discoverability | Will users find this when they need it? | 1-10 |
| Compatibility | Does it work across all target agents? | Pass/Fail |
| Redundancy | Does it overlap with existing skills? | Pass/Fail |

#### Example Usage

```
User: "Audit my skill definitions"

Agent: [Analyzes 5 skills, finds: clinical-trial-design overlaps with
        data-analysis skill (merge recommended), sequence-retrieval has
        ambiguous error handling (add specifics), setup trigger phrases
        are too narrow (expand), overall skill set covers 78% of common
        research workflows (gap: data visualization)]
```

#### Output Format

Audit report (JSON) + prioritized improvement list + updated skill definitions ready to deploy.

---

## Skill Summary Table

| # | Skill | Category | Primary Use | Complexity |
|---|-------|----------|-------------|------------|
| 1 | clinical-trial-design | ToolUniverse | Research protocol generation | Advanced |
| 2 | sequence-retrieval | ToolUniverse | Biological data access | Intermediate |
| 3 | setup | ToolUniverse | Environment automation | Intermediate |
| 4 | optimization | ToolUniverse | Performance tuning | Advanced |
| 5 | fix-tool | Custom Dev | Configuration diagnostics | Beginner |
| 6 | optimize-descriptions | Custom Dev | Documentation improvement | Beginner |
| 7 | optimize-skills | Custom Dev | Skill meta-optimization | Intermediate |

---

## Adding Custom Skills

The `.skill-lock.json` format is extensible. To add your own skills:

```json
{
  "version": "1.0.0",
  "skills": {
    "my-custom-skill": {
      "description": "What my skill does in one sentence",
      "category": "My Category",
      "commands": ["trigger phrase 1", "trigger phrase 2"],
      "instructions": "Full, detailed instructions for the agent to follow...",
      "tools": ["any external tools this skill uses"],
      "compatibility": ["claude", "cursor", "copilot"]
    }
  }
}
```

After adding your skill, run `python install.py` to deploy it to all your agents.

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | April 2026 | Initial release -- 7 skills, 7 agent support |
