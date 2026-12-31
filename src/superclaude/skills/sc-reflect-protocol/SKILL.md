---
name: sc:reflect-protocol
description: "Tiered reflection protocol grounded in real code and real citations. UC-1 (pre-execution) validates a proposed strategy/tasklist against its driving spec/PRD for coverage and best-practice compliance. UC-2 (post-execution) audits completed work for 100% adherence and classifies every divergence under a 4-category deviation taxonomy (Authorized expansion / Necessary deviation / Drift / Regression). Tier 1 is a fast single-agent grounded pass; Tier 2 fans out 2-3 heterogeneous reviewer agents on different model classes and merges via sc-adversarial-protocol Mode A; Tier 3 (opt-in via --remediate) hands off to sc:workflow for a corrective tasklist package the user runs with /sc:implement. Structural mechanisms — heterogeneous reviewers, blind calibration, mandatory evidence-validator gate — exist specifically to neutralise the representational bias that makes single-agent self-review unreliable."
version: 1.0.0
allowed-tools: Read, Grep, Glob, Bash, TodoWrite, Task, Write, Edit, Skill, mcp__litellm__augment_code-augment_code_search, mcp__auggie__codebase-retrieval, mcp__codegraph__codegraph_status, mcp__codegraph__codegraph_search, mcp__codegraph__codegraph_node, mcp__codegraph__codegraph_callers, mcp__codegraph__codegraph_callees, mcp__codegraph__codegraph_impact, mcp__litellm__context7-resolve-library-id, mcp__context7__resolve-library-id, mcp__litellm__context7-query-docs, mcp__context7__query-docs, mcp__litellm__Tavily-tavily_search, mcp__tavily__tavily_search
---

<!-- markdownlint-disable MD013 MD040 -->

<!-- Provenance: This document was produced by /sc:adversarial via /sc:brainstorm -->
<!-- Base: Variant 2 -->
<!-- Merge date: 2026-05-26T23:02:22Z -->
<!-- Non-base sources incorporated: V1, V3, V4, V5 -->
<!-- unresolved_conflicts: [INV-021_vendor_heterogeneity_v1.1_deferral, INV-023_sufficiency_v1.1_hardening] -->

<!-- Extended metadata (for documentation, not parsed):
category: validation
complexity: advanced
mcp-servers: [litellm, auggie, codegraph, context7, tavily]
personas: [analyzer, qa, refactorer, architect]
spec: .dev/eval-workspaces/sc-reflect/SPEC.md
supersedes: src/superclaude/commands/reflect.md (legacy scripted-checkpoint surface)
-->

# Reflect Protocol

## 1. Purpose & Core Thesis

Reflection that confirms its own conclusions is worse than no reflection. The legacy `/sc:reflect` surface, built on three scripted self-assessment prompts (task adherence, collected information, completion), runs the *same* representational stack that produced the work as the auditor of the work. Per Mehta (Towards AI, Mar 2026): "the same representational biases that produced the error are present when it re-evaluates." Single-agent self-review is structurally biased, not merely under-prompted.

This protocol is built around three structural mechanisms that single-model self-reflection cannot supply:

1. **Heterogeneous reviewer ensemble at Tier 2** — reviewers run on different model classes (haiku / sonnet / optional qwen-or-kimi) so per-model representational bias does not stack. Empirical support: HDEE, LLM-TOPLA, Wisdom of Silicon Crowd. The merge judge is *deliberately a different class than every debater* (weak-judge-strong-debaters per Khan ICML 2024 Oral, Kenton NeurIPS 2024).
2. **Blind calibration of every reviewer card** — `confidence-calibrator` re-grades each reviewer's findings without the formation context, so the merged verdict weights *calibrated* scores rather than self-reported ones.
3. **Mandatory evidence-validator gate on the final report** — every `file:line` citation in the merged reflection report is independently re-Read; unfounded citations are *dropped, not downgraded*. A report that ships with no dropped citations is treated as suspicious, not clean. Inferred-requirement rows from Step 1B.0 Pass 2 (D13) are citations and are validated identically: a row whose verbatim quote does not match its cited spec lines is dropped (recorded in the Inferred-requirements postscript, counted in `citations_dropped`) AND `coverage_pct_union`, `unmapped_requirements_union`, and `S_dev_density` are recomputed over the surviving union before the report finalizes.

**Two modes, one protocol.**

- **UC-1 (pre-execution)**: input is a *proposed* tasklist/strategy plus its driving spec/PRD/objectives doc. Output is a coverage matrix, a best-practice compliance grade, and a gap registry — *before* token spend on execution. ROI band: 200-500 tokens to potentially save 5,000-50,000 (mirrors confidence-check economics).
- **UC-2 (post-execution)**: input is completed agent work (commit diff, artifact files, task log) plus the tasklist that drove it. Output is a 100%-completion audit, a per-item deviation classification under the 4-category taxonomy in §10, and a remediation recommendation. This is the durable, high-value mode.

**Hallucination contract.** Every claim in the final report is either (a) **Grounded** — backed by a real `file:line` citation, a real diagnostic output, or a real document section that survives evidence-validator re-Read; or (b) **Inferred** — explicitly tagged `[INFERRED]` with a citation chain that the report admits is non-load-bearing. There is no third bucket. Findings that cannot be tagged either way are *dropped*.

---

## 2. Triggers

This skill is invoked ONLY by the `/sc:reflect` command via `Skill sc:reflect-protocol`. Never invoked directly by users.

Activation conditions on the command side:

- User runs `/sc:reflect <args>` in Claude Code.
- Auto-trigger from `sc:troubleshoot-protocol` Wave 6 Phase B (pre-execution review of the workflow tasklist) and Phase D (post-execution validation of `/sc:implement` completion).
- Auto-trigger from `sc:task-protocol` end-of-task hook when configured.

Do NOT invoke this skill directly outside the above paths.

### 2.1 Detection-contract readiness bypass

Detection-contract readiness is not a UC-1/UC-2 reflection audit and MUST NOT launch this skill's normal wave machinery. The approved readiness surface is the sibling CLI command:

```bash
superclaude reflect contract-status --repo <owner/repo> --pr <number>
superclaude reflect contract-status --validate --repo <owner/repo> --pr <number>
```

That command calls `superclaude.pr_submit.contract_setup` to diagnose readiness and optionally validate existing file-based evidence. It reports only readiness state, blockers, checked paths, hashes, counts, and the next command to run; it does not write the local lock by default, arm Monitor, mutate PR state, push, reply, resolve, retrigger, resume `/sc:pr-submit`, launch `ReflectRunner`, launch `ClaudeProcess`, or print raw GitHub payload bodies. If a user asks `/sc:reflect` for detection-contract readiness, route them to the CLI command above instead of running UC-1/UC-2.

---

## 3. Required Input + Mode Selection

The skill MUST resolve a mode (UC-1 or UC-2) before any wave runs.

### 3.1 Inputs

- `--mode pre | post` — explicit mode (RECOMMENDED for non-interactive callers; eliminates auto-detect ambiguity)
- `--spec <path>` — driving spec/PRD/objectives doc (required for UC-1; recommended for UC-2)
- `--tasklist <path>` — tasklist file (strongly recommended for UC-2 — does not STOP if omitted; recommended for UC-1 if a tasklist already exists)
- `--diff <ref-or-path>` — git ref (e.g., `HEAD~1..HEAD`, branch name) or path to a diff file (required for UC-2)
- `--commit-range <ref-range>` — alternative to `--diff` for resolving a post-execution diff via git
- `--scope <path>` — narrowing scope (when resolving to modified files → UC-2 auto-detect)
- `--task-log <path>` — task execution log (optional, UC-2 only)
- `--depth quick | standard | deep` — Tier-1-only / Tier-1-then-rubric / force-Tier-2 (see §5)
- `--tier 1 | 2 | auto` — explicit tier pin (overrides rubric); `auto` is default
- `--reviewers N` — number of Tier 2 reviewers (2-3; default 3, clamped by `--depth`)
- `--t2-engine legacy | shadow | panel` — Tier 2 engine for UC-1 (default `panel`; read only at the start of Wave 3 and only when the final tier is 2; see §4.3a). `panel` (the default) runs the shared review panel as the Tier 2 reviewer set; `legacy` (opt-out) runs the Wave 3 rotation of §7.1; any other value STOPs. With `legacy` the panel code is never called.
- `--output <dir>` — output directory (default `.dev/reflect/<mode>-<slug>-<YYYYMMDDHHMMSS>/`)
- `--coverage-floor <float>` — optional override of the T1 coverage stop floor (default 0.90; high-safety profile may set to 0.95)
- `--no-mcp`, `--no-evidence-validator` (debug only; auto-warns), `--remediate` (offer Tier 3: the plan route, `sc:workflow` then `/sc:implement`)
- `--no-verify` — disable the UC-2 Bash verification run (§6.1 steps 5 and 5.5). Default is *default-on*: in UC-2, scoped non-mutating verification (tests/linters/type-checkers/build) runs behind the §6.1 safety envelope and feeds the §10.4 Regression detector. When set, sets `verification_skip_reason: --no-verify` and degrades Regression detection to the task-log claim with a Grounding Gap entry. (Subsumes the deprecated `--rerun-tests` alias, which now maps to "verification on" = the default; see §10.4.)
- `--budget-remaining <int>` *(P5)* — caller-side budget hint (typically the caller's remaining budget). When provided, reflect cross-checks against the §15 cost profile and may auto-degrade tier; emits `budget_forced_tier_downgrade: true` in the contract when this happens. See §4.0 step 0.9.
- **Promotion gate flags (UC-2 only — see §14.5):**
  - `--no-promote` — suppress Wave 7 promotion. Default is *default-on*: when the §14.5.2 strict gate passes, the validated work-unit folder moves to its `done` destination.
  - `--promote-anyway` — override `status: partial` gate condition (all other 7 conditions still apply). No effect on `status: failed`.
  - `--promote-dry-run` — print the `mv` command + gate evaluation; perform no mutation.
  - `--promote-mode auto|task|sprint-release|none` — force a specific promotion adapter or disable selection. Default `auto`.
  - `--promote-resume <checkpoint-path>` — resume an interrupted cross-filesystem promotion from a `promotion-checkpoint.yaml`. See §14.5.5 for partial-state recovery semantics.

(See `refs/input-resolution.md` for per-flag expanded semantics and worked examples.)

### 3.2 Mode selection (6-rule first-match order)

Applied in order, first match wins:

1. **`--mode pre | post`** present → use literal value. STOP if value is anything else.
2. **`--diff` OR `--commit-range`** flag present → **UC-2 (post)**.
3. **`--scope`** resolves to a directory whose tracked files overlap `git diff --name-only HEAD~1..HEAD` → **UC-2 (post)**.
4. Input arguments include both a `--tasklist` file AND a completed-work artifact directory (`.dev/tasks/done/`, `.dev/releases/current/results/`, etc.) → **UC-2 (post)**.
5. `--spec` AND `--tasklist` present with no diff / no done-marker artifacts → **UC-1 (pre)**. If only `--spec` is present → UC-1 with a coverage-only pass.
6. None of the above resolve → **STOP** with: `"Reflect requires --mode pre|post OR a resolvable input combination. See refs/input-resolution.md."`

(See `refs/input-resolution.md` for worked examples of each rule.)

### 3.3 Hard STOP conditions

- Neither `--spec`, `--tasklist`, nor `--diff` provided.
- `--mode pre` with no `--spec` (pre-execution reflection has nothing to reflect against).
- `--mode post` with no `--diff` AND no `--task-log` (post-execution reflection has no completed work to audit).
- `--depth deep` with under-specified input (e.g., 1-line spec, empty tasklist).
- `--output` resolves under `.claude/skills/`, `.claude/agents/`, or `.claude/commands/` (CLAUDE.md ABSOLUTE RULE — distributable paths are not output sinks).

### 3.4 Environment Prerequisites

The skill resolves model aliases from environment at Wave 0:

- `ANTHROPIC_DEFAULT_OPUS_MODEL`, `ANTHROPIC_DEFAULT_SONNET_MODEL`, `ANTHROPIC_DEFAULT_HAIKU_MODEL`.

Aliases drive the composition and count of Tier 2 reviewers started on a short name (see §7.1 and the alias-routing table in §4 Wave 0); reviewers started by agent name are capped by the smaller of `--reviewers` and 3, whatever the aliases name (§4.3a D5). An unset alias resolves to Claude Code's built-in model for that slot, so at least one class always resolves; aliases that name the same model degrade that topology per the §4 Wave 0 routing table (1/2/3+ rows; the 0 rows are unreachable since 2026-10). The skill emits `degraded_components: ["env-aliases"]` into the audit log and surfaces a WARN to the user when running with fewer than 3 distinct classes. The full degraded-mode envelope (env, MCPs, agents) is documented in §14.

(See `refs/input-resolution.md` "Env routing table" for the 4-row alias→tier routing matrix and grader assertions.)

---

## 4. Wave / Tier Architecture

**Per-step audit emit convention.** Every numbered step within every wave emits one row to `<output>/audit.log` with shape: `{wave: <N>, step: <M>, timestamp: <ISO-8601>, outcome: ok|warn|fail|skip, evidence_ref: <path-or-null>}`. This is the audit-granularity unit that resolves the 9-wave vs 7-wave structural disagreement: each step (not each wave) is the audit row.

```
Wave 0:   Parse + Validate Input + Memory Hydrate
            0.1 Parse flags + apply §3.2 mode-selection
            0.2 Validate input paths (Read existence)
            0.3 Probe sc-adversarial-protocol installation (see §14)
            0.4 Compute input_sha256 snapshot (see §4.0 — Change #10)
            0.5 Resolve env-var aliases + apply 0/1/2/3+ alias routing table (Change #13/#14)
            0.6 Inspect vendor heterogeneity (Change #18 — warn-only)
            0.7 Memory hydrate (§6.3 file Reads; fail-open)
            0.8 Open audit log + machine-readable header
Wave 1:   Tier 1 — Grounded Single-Agent Reflection
            1A. Real-code grounding (auggie + codegraph + native Grep/Read symbol chain)
            1B. Mode-specific evidence gathering (UC-1: coverage map; UC-2: tasklist-vs-diff map)
                — zero-task guard (Change #12); coverage_undefined route (Change #11)
            1C. Single-agent reflection (root-cause-analyst OR self-review)
            1D. Blind calibration (confidence-calibrator) on the Tier 1 card
Wave 2:   Tier-Decision Gate (rubric — §5; tier_decision.yaml audit artifact — §5.4)
Wave 3:   Tier 2 — Parallel Heterogeneous Reviewers (conditional)
            3A. Compose reviewer agent-spec (model + persona rotation)
            3B. Materialize per-reviewer brief packages (Change #7) + spawn N reviewers in parallel via Task
            3C. Per-card blind calibration (confidence-calibrator × N) — disjoint-set rule (Change #16 / §11.3)
            3D. Distill candidate verdicts
Wave 4:   Tier 2 — Adversarial Merge via sc-adversarial-protocol (conditional)
Wave 5:   Synthesis + Evidence-Validator Gate + Report
            5.0 Pre-invocation probe of sc-adversarial (F1/F2/F3 fallback — Change #15)
            5.x Re-read input + verify input_sha256 matches snapshot (Change #10 drift guard)
Wave 6:   Tier 3 — Remediation Handoff (conditional, opt-in; sc:workflow → /sc:implement)
Wave 7:   Promotion Mutation (UC-2 only — §14.5 strict gate; default-on, --no-promote to suppress)
          —— SRP boundary: Waves 0-6 are read-only review (write only to <output>/);
              Wave 7 is the SOLE wave that mutates repository state outside <output>/.
              Architecturally a SIBLING phase to the review waves, not an extension.
            7.1 Resolve adapter (task | sprint-release | none)
            7.2 Re-verify all 9 gate conditions (pre-mutation validation sub-step; NOT a mutation)
                  — re-Read cited files if Wave 6 ran
            7.3 Check destination collision rules (§14.5.5) (still validation)
            7.3.5 Write promotion-checkpoint.yaml (cross-fs only) (forensic pre-write, not mutation of repo)
            7.3.6 Append promotion-log entry with pending=true (pre-mv forensic pre-write)
            7.4 MUTATE: move (source → destination — atomic on same-fs; copy+verify+remove on cross-fs)
                  — this is the ONLY repository-mutating step in the entire skill
            7.5 SHA-verify moved tree vs pre-move snapshot (post-mutation validation)
            7.6 Flip pending=false + audit row (forensic finalization, not mutation of repo)
            7.7 Update return-contract promotion_* fields (output-dir write only)
```

Each wave has explicit entry/exit. Refs are loaded on-demand per wave, never pre-loaded. **The 7-wave count is structurally "6 review waves (0-6, all read-only outside `<output>/`) + 1 mutation wave (7)."** Wave 7's SRP boundary is intentional: every mutation-related concern (atomicity, rollback, partial-state recovery, forensic log) is concentrated in §14.5, NOT distributed across the review waves. Implementations MAY ship Wave 7 as a separate code path with its own entry/exit; reflect's contract guarantees that Waves 0-6 never mutate outside `<output>/` regardless — enforced by L1 (the restricted read-only `reflect-reviewer` agent allowlist) + the Step 0.5e reviewer-isolation snapshot gate (reviewers ground in an isolated `git worktree` snapshot, never the live tree).

### 4.0 Wave 0 — Detailed step additions

**Step 0.4 (input_sha256 tree-snapshot).** Compute a **tree-hash** over every file the run treats as input. The tree consists of: (1) the `tasklist_path` itself (always present in UC-2); (2) the `spec_path` (when `--spec` provided); (3) every file referenced by relative or absolute path from the tasklist body (link-following with depth = 1; do NOT recurse into linked-link chains for v1); (4) for UC-2 tasklist inputs that resolve under a work-unit directory (e.g., `.dev/tasks/to-do/TASK-NNN/`), every file under that directory tree (`find <work-unit-dir> -type f`), **filtered through `VERIFICATION_ARTIFACT_EXCLUDES` and the `REFLECT_OUTPUT_ROOT` exclusion (both below)**.

**`VERIFICATION_ARTIFACT_EXCLUDES` (FR-4.8 / M-COR2).** Because the §6.1 step 5 / 5.5 verification run runs `pytest`/`mypy`/`ruff`/build inside or adjacent to the work-unit subtree, those tools emit build/test cache artifacts *into the input tree*. An unfiltered `find -type f` would then see them as "added files" and trip the drift guard, STOPping the skill on a successful verify. To prevent this, the following glob set is excluded from the input tree at BOTH construction here AND the Wave-5/Wave-7 recompute below — the SAME set must be applied at both sites or the snapshot and recompute disagree even without a real edit:

```
__pycache__/   *.pyc   *.pyo   *.pyd
.pytest_cache/   .coverage   .coverage.*   htmlcov/
.mypy_cache/   .ruff_cache/
node_modules/.cache/   .tsbuildinfo
target/   .hypothesis/   *.egg-info/
```

The exclusion is scoped to build/test artifacts ONLY — a real source-file change (add/remove/modify/rename of a non-artifact file) still trips the drift guard and STOPs.

**`REFLECT_OUTPUT_ROOT` (current-output exclusion + guard).** When the work-unit directory contains this run's own `<output>`, the run's writes (`audit.log`, `artifacts/input-snapshot.yaml`, reports) would otherwise appear as "added/modified" input at the recompute and trip `input_drift` on a clean run. Therefore, at Step 0.4 and **before any write or directory creation under `<output>`** (the Step 0.8 audit log is the first write), resolve and pin the output root:

1. `output_root` = realpath of `--output` (or the default), resolved through its nearest existing ancestor. Pin this exact value for the whole run. Wave 5, Wave 7 steps 7.2/7.5 and every later stage reuse the pinned value; they MUST NOT re-resolve it or accept a different `--output` (no retargeting between stages).
2. Compare only by realpath **path components**, never string prefix: a `reflect-post` root never covers `reflect-post-previous`.
3. Fail closed with STOP `output_input_overlap` (nothing written, no directory created) when `output_root` equals or contains the work-unit root, or equals or contains the realpath of ANY explicit input: tasklist, spec, task-log, `--diff` file, every linked file followed in item (3) above, or a prior report/QA artifact the run references. Overlap with an explicit input is fatal, never an exclusion: do not hide required evidence behind the exception. When a previous report is an input, choose a new dedicated run directory instead of reusing its folder.
4. Fail closed with STOP `output_symlink_escape` when `<output>` is lexically under the work-unit root but any existing component resolves outside it. Reject `..` components in every output path, whether inside or outside the work unit. All writes use the pinned resolved root, never a later-resolved alias. A lexical alias outside the work unit that resolves inside it uses the same pinned-root containment and overlap guards; it gains no broader exclusion. Managed reflection outputs stay inside the package.
5. Exclude **exactly one subtree**: `output_root` and everything beneath it, applied identically at Step 0.4 construction and at every Wave-5/Wave-7 recompute (including Wave 7 step 7.5: after an authorized move, map the pinned root only by substituting the recorded old work-unit prefix with the recorded destination prefix and preserving its relative suffix; this is a mechanical relocation mapping, not re-resolving or retargeting the output). It is not a parent, sibling, glob, or blanket `artifacts/` exclusion; `VERIFICATION_ARTIFACT_EXCLUDES`, other package artifacts, the tasklist/spec/log and prior review results all stay in the tree, so any real edit to them still trips `input_drift`. When `output_root` is outside the work-unit tree the exclusion is a no-op.

The tree-hash is computed as:

```
input_tree   = [p for p in input_tree if not under(realpath(p), REFLECT_OUTPUT_ROOT)]   # component containment
input_tree   = [p for p in input_tree if not matches_any(p, VERIFICATION_ARTIFACT_EXCLUDES)]
file_list    = sorted([(relative_path, sha256(read(absolute_path))) for path in input_tree])
input_tree_sha256 = sha256(serialize_as_json(file_list))    # canonical serialization for reproducibility
```

Persist the file list AND the tree-hash to `<output>/artifacts/input-snapshot.yaml`:

```yaml
input_tree_sha256: <hex>
file_list:
  - path: <rel-path>
    sha256: <hex>
file_count: <int>
```

Before Wave 5 synthesis AND at Wave 7 step 7.2 (pre-mutation), re-read the input tree (**applying the same `VERIFICATION_ARTIFACT_EXCLUDES` filter and the same pinned `REFLECT_OUTPUT_ROOT` exclusion as at construction** — FR-4.8) and recompute `input_tree_sha256`. If it differs (any non-excluded file added, removed, modified, or renamed), STOP with `input_drift` flag, emit BOTH SHAs and the per-file diff into the return contract, and route to `status: partial`. Build/test artifacts emitted by the step-5.5 verification run are excluded at both sites, so a successful verify does NOT trip `input_drift`.

**Backward-compat with v1.0-pre contract.** The legacy `input_sha256: {tasklist: <hex>, spec: <hex>}` field in §9.1 is preserved as a derivable subset (first two entries of `file_list`); both fields are emitted in v1.0. The Wave 5 drift guard uses `input_tree_sha256` as the authoritative invariant; the legacy field is recording for backward-compat consumers per §9.4 evolution policy.

**Step 0.5 (env-var alias resolution + 0/1/2/3+ alias routing).** Resolve the three `ANTHROPIC_DEFAULT_*_MODEL` env vars into an alias-set. An unset variable resolves to Claude Code's built-in alias for that slot (`opus`, `sonnet`, `haiku`), which Claude Code resolves itself, so it still counts as a model class; the count is the number of DISTINCT models the three aliases name (it falls below 3 only when two aliases name the same model). Coder workspaces no longer set these variables (Coder issue #270), and counting only set variables would drop every Coder run to Tier-1 and STOP any explicit `--tier 2`. Apply this routing table to decide Tier 2 reviewer count:

| Aliases resolved | `--tier` flag | Routing | Telemetry |
|------------------|---------------|---------|-----------|
| 0 | (any except `--tier 2`) | Unreachable since 2026-10 (unset aliases resolve to built-ins, so the count is at least 1); kept for older contracts. T1-only path; WARN "T2 requires ≥1 model class"; degraded | `degraded_components: ["env-aliases"]` |
| 0 | `--tier 2` explicit override | Unreachable since 2026-10 (unset aliases resolve to built-ins, so the count is at least 1); kept for older contracts. **STOP** with explicit message: `"--tier 2 requires ≥1 alias resolved (zero aliases available — set ANTHROPIC_DEFAULT_*_MODEL env vars or omit --tier 2)"` | `degraded_components: ["env-aliases"]`, `stop_reason: "zero-aliases-tier2-conflict"` |
| 1 | (any) | T1-only path; WARN "T2 requires ≥2 model classes" | `t2_model_class_diversity: degraded` |
| 2 | (any) | T2 with 2 reviewers (degraded) | `t2_model_class_diversity: degraded` |
| ≥3 | (any) | T2 with 3 reviewers (full diversity) | `t2_model_class_diversity: full` |

Grader assertion: `yaml_field` asserts `t2_model_class_diversity` is one of `{full, degraded}` when the skill ran to completion (non-STOP).

The zero-aliases + `--tier 2` row (unreachable since 2026-10: unset aliases resolve to Claude Code's built-ins) was the only case where alias-resolution itself could STOP the skill — every other zero/one-alias path degrades gracefully. The reasoning: `--tier 2` is a hard override per §5.1, but the rubric cannot satisfy it with zero model classes available; the conflict is irresolvable, so the skill MUST fail loudly rather than silently downgrade against an explicit user request.

(See `refs/input-resolution.md` "Env routing table" for the full 4-row matrix with grader-assertion column.)

**Step 0.5e (reviewer-isolation snapshot gate — L2, opt-in via `--isolate-reviewers`).** When reviewer isolation is enabled (flag-gated opt-in; OFF by default so today's #153 dirty-tree-audit behavior is unchanged), the wrapper grounds the two ClaudeProcess review children (the Tier-1 audit child and the adversarial scorer) in an isolated `git worktree` snapshot rather than the live shared worktree, so those children never read another session's mid-commit state; and — via L1 + L1b — no reviewer of any class can mutate the repository it is auditing (reliability / data-loss-prevention). (The text-in/out Tier-2 swarm workers still read the live tasklist path in v1 — see item 4 and the honest `snapshot-children-only` telemetry value; closing their read surface is the deferred "design (a)" follow-up.) The gate runs in the Python wrapper (`cli/reflect/{config,runner,ensemble}.py`) AFTER the dry-run gate (FR-12 unaffected), and proceeds:

1. **Cleanliness probe** — compute `audit_tree_dirty` = the tracked, in-scope (`git diff --name-only <base>`) paths that are dirty in `git status --porcelain=v1`. Untracked entries do not count. Fail-closed: any git error → treat as dirty.
2. **STOP-on-non-committable predicate (COR-1)** — `committable = base resolves AND HEAD resolves AND not audit_tree_dirty`. If NOT committable, the wrapper STOPs with `status: stopped-precondition` (verdict BLOCKED, exit 2 — the fail-closed contract is unchanged) and `reason ∈ {dirty, no-committable-ref, head-moved-precondition, snapshot-precleanup-failed, worktree-add-failed}` (any non-zero `git worktree add` exit STOPs with the captured stderr, never falling back to the live tree). It never points reviewers at a committed-ref snapshot that omits the uncommitted target.
3. **Snapshot creation (COR-2 / A-2)** — on the committable path, pre-clean a leftover `<output>/_review-snapshot`, re-resolve HEAD immediately before `git worktree add --detach <output>/_review-snapshot <ref>` and STOP `head-moved-precondition` on drift (the parallel-session HEAD-moved hazard), then create a REAL worktree checkout (NOT an archive, so auggie stays indexed).
4. **Grounding-root redirect (scope: ClaudeProcess children only, v1)** — the snapshot grounds the two live-CWD review children: the Tier-1 audit child and the adversarial scorer both run with `cwd = <snapshot>`, never the live shared worktree. The text-in/out Tier-2 swarm workers hold NO repo CWD; in v1 their review target is still sourced from the live tasklist path (NOT yet derived from `<snapshot>`), so isolation covers the two ClaudeProcess children but not the swarm-worker read surface. The telemetry value `snapshot-children-only` (below) reports this scope honestly rather than overclaiming full `snapshot` isolation. (Closing the swarm-worker read surface — deriving their target from `<snapshot>` — is the deferred "design (a)" follow-up; the mutation incident vector is independently closed by L1 + L1b for every reviewer class regardless.)
5. **`finally` teardown (A-3)** — the snapshot is always removed via `git worktree remove --force` (never `rm -rf` / `git stash`), on success / STOP / exception, while the always-write sidecar still emits inside the try.

Under `/sc:reflect --unattended` (shared rules: `~/.claude/WORKER-CONTRACT.md`) this snapshot is never created: it belongs to the `superclaude reflect run --isolate-reviewers` wrapper, which is off by default and is not a `/sc:reflect` flag, so the command runs no git write of its own and `reviewer_isolation` stays `disabled`.

Telemetry `reviewer_isolation` (`disabled` | `snapshot-children-only` | `stopped-precondition`), `audit_tree_dirty`, and `reviewer_grounding_root` are emitted to the sidecar (the only guaranteed emission on a STOP) and the Tier-2 contract. `snapshot-children-only` is the honest value when a snapshot was created: only the ClaudeProcess children are snapshot-`cwd`-grounded.

**Panel pre-work check.** With `--mode pre` and `--t2-engine panel` (the default), step 0.5 records the short-name count and does not force one reviewer: reviewers started by agent name are capped by the smaller of `--reviewers` and 3, and short-name reviewers, the older list included, keep the cap of the table above (§4.3a D5).

**Step 0.6 (vendor heterogeneity check).** For each resolved alias, extract the vendor (Anthropic / Qwen / Kimi / DeepSeek / OpenAI-compat / etc.) by alias-name heuristic. Emit one of `t2_vendor_diversity: multi` (≥2 vendors among resolved aliases) or `t2_vendor_diversity: single` (all aliases share one vendor). When `single`, emit a WARN with the suggested env-var override (full message body lives in `refs/ops-integration.md`). This is **warn-only in v1**; behaviour does not block. See §11.0 and the v1.1 deferred-hardening notes in §19.

**Step 0.7 (memory hydrate).** At Wave 0, Read the §6.3 memory files (`last-pass-{slug}.md`, `deviation-patterns-{slug}.md`) and Glob `.superclaude/memory/reflect/*.md` for the inventory. A missing file is a memory miss, never an error. The step needs no project activation and no bootstrap flow: the tracked `docs/memory/reflect/deviation-patterns-{slug}.md` file is the cold-start calibration baseline. It emits one `audit.log` row per the §4 per-step convention and records `memory_hits` / `memory_misses` to §9.2 telemetry; fail-open per §6.5.

**Step 0.9 (budget pre-flight, P5).** When `--budget-remaining N` is provided, route per this table against the §15 Token Cost Profile (Claude-side band midpoints). Boundaries are stated with explicit inclusive/exclusive operators to remove ambiguity at integer boundary values. The numeric anchors are **T1-midpoint = 6 turns**, **T2-midpoint = 52 turns**, computed from §15's "T1 only ~3-8k Claude" and "T2 ~35-70k Claude" bands via the conversion `1 turn ≈ 1k claude-orchestration tokens at the band midpoint`.

| Budget remaining (N) | Routing | Telemetry |
|---------------------|---------|-----------|
| `N < 5` (strictly below `TurnLedger.minimum_allocation`) | **STOP** with explicit message: `"budget too low for reflect — minimum 5 turns"` | `budget_forced_stop: true` |
| `5 ≤ N < 6` (inclusive 5, exclusive 6 — i.e., only N=5 in integer arithmetic; the T1-only floor) | Run T1 only with WARN; do NOT escalate to T2 even if rubric requests | `budget_forced_tier_downgrade: true`, `forced_tier: 1` |
| `6 ≤ N < 52` (inclusive 6 — N=6 enters this band, NOT the previous) | Allow T1; if rubric escalates to T2 and `N < 65` (i.e., 52 × 1.25), downgrade to T1 with WARN | `budget_forced_tier_downgrade: true` *(only if downgrade applied)* |
| `N ≥ 65` (inclusive — T2-midpoint × 1.25 floor) | No constraint; run as rubric directs | `budget_forced_tier_downgrade: false` |
| `--budget-remaining` unset | Skip; emit `budget_check_skipped: true` | none |

**Boundary clarifications.** N=5 is the T1-only floor (the second row only; T2 cannot fire at N=5 regardless of rubric). N=6 is the first value that enters the third row. N=52 is the first value at which T2 has no downgrade pressure unless the 1.25× kill threshold (N=65) is also crossed. The `≤` vs `<` operators in this table are the authoritative source for boundary classification. This step runs AFTER step 0.5 — alias-degraded routing takes precedence over budget routing for tier selection, but budget routing can still STOP a degraded T1 path if `N < 5`.

### 4.1 Wave 1 — Detailed step additions

**Step 1B.0 (two-pass requirement extraction, UC-1; D13 coverage hardening).** Extraction runs in two passes before any matching. **Pass 1 (deterministic, authoritative for labeled IDs):** run the `ID_REGEX` extraction per `refs/coverage-mapping.md`, unchanged, PLUS range-notation expansion: a parsed token of the form `<PREFIX>-NNN..MMM` (or `<PREFIX>-NNN-MMM` where both sides are numeric and the right exceeds the left) expands to the enumerated ID set (`SPEC-001..021` yields 21 IDs). For dedup purposes each parsed ID also gets a deterministic REQUIREMENT SPAN: a heading-borne ID owns its section (to the next same-or-higher heading or next parsed ID, whichever first); a list-item-borne ID owns that item including indented continuations; an inline-prose ID owns its paragraph. **Pass 2 (inference; the requirements-analyst mandate):** read the FULL spec body and enumerate requirement-shaped content Pass 1 missed: imperative MUST/SHALL/MUST-NOT statements, acceptance criteria, constraint bullets, enumerated deliverables, and requirement-bearing headings. Emit each as a synthetic row with sequential id `INF-NNN`, and EVERY inferred row MUST carry (a) a verbatim quote of the source span (max 2 sentences) and (b) a `file:line` citation into the spec. An inferred row missing either is INVALID and is dropped at emission (it never enters the matrix). Deduplication: an inferred row whose quote overlaps ANY line of a parsed requirement's SPAN is dropped (the parsed row wins); this keeps Pass 2 near-zero-row on well-labeled specs whose ID and body sit on different lines. Matching: the bipartite matching of `refs/coverage-mapping.md` runs UNCHANGED for parsed rows; INF rows (which have no ID token to match) use the deterministic containment rule defined in `refs/coverage-mapping.md` (case-folded content-word containment, threshold 0.6, stopwords removed, single-task best match). Every matrix row carries `source: parsed | inferred`. Contract fields (per the §9.4 additive-evolution policy, contract 1.5.0): `coverage_pct` and `unmapped_requirements` KEEP their pre-D13 parsed-only semantics (no consumer impact); the NEW fields `coverage_pct_union` and `unmapped_requirements_union` carry the union numbers; `S_dev_density` (reflect-internal) uses the union denominator. Inferred rows are listed in the report under an `## Inferred requirements (Pass 2)` table (id, quote, citation, match result). Determinism boundary: Pass 1 and all matching stay LLM-free; inference is confined to Pass-2 enumeration, where every output is quote-pinned and policed by the Wave-5 evidence-validator (an inferred row whose quote does not match its cited lines is dropped AND `coverage_pct_union`, `unmapped_requirements_union`, and `S_dev_density` are recomputed before the report finalizes).

**Step 1B.1 (zero-task guard, UC-1).** Before any coverage-pct computation: if the parsed tasklist contains `total_tasks == 0` and mode is UC-1, STOP with `empty_input` flag and `status: partial`, return `coverage_pct: null` with `coverage_undefined: true` in the contract. Do NOT proceed to T1/T2.

**Step 1B.2 (coverage_undefined route).** If the spec/tasklist parse produces zero requirement IDs across BOTH passes (no `T-NNN`, no checklist items, no headings to map, and Pass-2 inference emitted zero valid rows), set `coverage_undefined: true`, route directly to T2 (no T1 stop possible), and surface in the report header. `coverage_pct` is not computed. The 0.90 T1 floor cannot pass vacuously (0/0 ≠ PASS).

**Step 1B.2b (parse-density guard, UC-1; D13 coverage hardening).** After Step 1B.0, when `inferred_count > parsed_count` (the spec's labeling is sparse relative to its requirement content), emit `coverage_degraded: parsed-sparse` in the report header, `tier_decision.yaml`, and the return contract, and FORBID the Tier-1 stop: the flag is a TABLE-WIDE pre-filter on §5.3 (no STOP row may fire while it is set; see the precedence paragraph after the §5.3 table), routing to Tier 2 (same loud-never-silent posture as the Step 1B.2 zero-ID route). Explicit user pins (`--tier 1`, `--depth quick`) override the pre-filter per §5.1 precedence, with a loud WARN naming the overridden flag. The guard compares row counts only; it never blocks the run and never alters the matrix.

**Step 1B.3 (cross-task interaction-effects scan, UC-2 tasklist-scope only).** When mode is UC-2 AND the tasklist contains ≥3 completed tasks, run the symbol-overlap scan:

0. **Codegraph impact (counts only).** When the §6 readiness check gives a usable index, invoke `> Skill sc:impact-protocol` with `--diff <baseline_ref> --depth 1 --limit 100 --output-dir <output>/artifacts/impact --caller sc-reflect-protocol` and read only `<output>/artifacts/impact/return-contract.yaml` (`status`, `advisory`, `degraded`, `readiness.index_state`, `readiness.checked_at`, `symbols[].prod`, `symbols[].test`, `symbols[].truncated`). Copy its `degraded` tokens into `degraded_components`; `status: blocked|failed` counts as `graph:absent`. Log the production and test caller counts separately in `audit.log` (`impact_prod_callers`, `impact_test_callers` per symbol); they are logged only and change no severity (the step-5 rule below keeps today's call-site count).
   Under `--unattended` (shared rules: `~/.claude/WORKER-CONTRACT.md`), this call receives `--unattended --output-dir <report-dir>/nested/impact-<n>/` in place of `<output>/artifacts/impact` (`<n>` counts from 1 per nested command and is never reused), the `return-contract.yaml` above is read from that directory, and the nested contract is listed in `artifacts`, also when the call failed; this call is advisory and fail-open (§6.5; the impact command itself never stops its caller), so it is the one nested call that is exempt from the stop in the nested-result rule of `~/.claude/WORKER-CONTRACT.md`: a nested `blocked`, `failed` or missing contract counts as `graph:absent`, the nested contract stays in `artifacts`, and the scan goes on.

1a. (FR-2) For each task's diff hunks, resolve each hunk's declaration site BEFORE deriving touched symbols. Codegraph tier first: `codegraph_node {file, line}` per hunk when the index is usable; a codegraph match is a lead you Read. When codegraph is unusable or finds no declaration for a hunk, the floor runs unchanged for that hunk — Grep for the definition (`def <name>|class <name>|function <name>`) and Read the range — this anchors the overlap graph to resolved declarations rather than raw text, cutting false-positive overlap edges from name collisions. On a zero-hit Grep for a hunk, emit `find_declaration_no_match` (only when the floor also finds nothing). Fail-open per §6.5.

1. For each task in the tasklist, derive its touched symbols by resolving each of the task's diff hunks to its enclosing definition: `codegraph_node {file, symbolsOnly: true}` filtered to the hunk ranges when the index is usable, else the same Grep-for-definition then Read step as 1a.
2. Build a symbol-overlap graph: nodes = symbols, edges = "touched by task X and task Y." Cap at top-30 most-touched symbols (heuristic; full enumeration is bounded at 30 to control cost).
3. For each overlap edge, `codegraph_callers` on the symbol when the index is usable (rows give the caller's definition line; Read the call site), then Grep with a word-boundary pattern (`\b<symbol>\b`) and Read the call sites to determine whether the symbol is genuinely shared or just transiently named the same.
4. For each confirmed interaction, check whether either task description explicitly cites the other (textual match on task ID). If neither cites the other, **flag as a cross-task interaction risk**.
5. Each risk becomes a synthetic invariant probe entry tagged `category: cross_task` (in addition to the existing 6 categories — see §11.2). Severity scales with the symbol's call-site count: HIGH if >5 referencing call sites, MEDIUM if 2-5, LOW if 1. The count is today's step-3 call-site count; the step-0 production and test counts from `/sc:impact` are logged next to it and never replace it.

Emit `interaction_effects_scanned: true` in the contract when this step runs; `interaction_effects_scanned: false` when skipped (tasklist < 3 tasks OR mode == UC-1). This is the differentiating value of end-of-tasklist reflect — single-scope review misses interaction effects, and this is where reflect catches them.

### 4.3 Wave 3 — Detailed step addition

**Step 3B.0 (materialize per-reviewer brief packages).** Before spawning N reviewers, materialize one brief per reviewer at `<output>/reviewer-briefs/reviewer-<N>.md` containing: (a) T1 reflection card slice (the section relevant to this reviewer's persona); (b) reviewer-scoped grounding hunks (file:line excerpts from Wave 1A); (c) coverage-matrix slice (only the rows the reviewer is responsible for); (d) the codegraph run state from the Wave 0 readiness check (§6): `index_state`, `checked_at`, `worktree_root` and the `projectPath` the reviewer passes on every codegraph call (the `reflect-reviewer` agent calls its codegraph tools only when `index_state: fresh`, against the `reviewer_grounding_root` snapshot it is grounded in), written as the first entry of the `## Grounding hunks` section (`refs/reviewer-spec.md`, "Codegraph run-state entry"), not as a fourth brief section. Each brief is self-contained, so reviewers run truly in parallel without orchestrator round-trips.

**Live-execution prohibition (L4, read-only reviewer).** A reviewer brief MUST NOT embed live-execution instructions: no "run pytest", no "run `git diff`", no "compute the baseline test count", no shell/git commands for the reviewer to execute. Reviewers are read-only (the fixed `reflect-reviewer` agent-type carries no Bash/Task tool) and audit ONLY the pre-computed hunks and matrices in the brief. Verification deltas arrive SOLELY via the FR-4 verification-results grounding hunk, produced by the orchestrator running the §6.1 step 5 and 5.5 verification run (`refs/reviewer-spec.md` `## Grounding hunks`) and surfaced as a hunk — verification is NEVER delegated to the reviewer. This preserves the existing "audit the supplied hunks/matrices" directives while forbidding any instruction that would have the reviewer execute anything.

(See `refs/reviewer-spec.md` for the brief template and worked examples.)

### 4.3a T2 engine selection (`--t2-engine`)

The default engine is `--t2-engine panel` (the G-Q1 check of issue 1007 passed under its frozen rule); `legacy` stays selectable as the opt-out. With `--t2-engine legacy` the panel code is never called, the Wave 3 reviewer rotation of §7.1 runs exactly as before, and contract 1.9.0 is unchanged (no stable field, `merge_method` value or contract version changes). `--t2-engine shadow` additionally runs the panel offline for measurement, UC-1 only (Stage 2); the legacy rotation and the Wave 4 debate stay authoritative, and everything the panel writes goes under `<output>/panel/` and into telemetry. `--t2-engine panel` (the default) runs the panel as the Tier 2 reviewer set for UC-1, only after the final tier is 2, with the template `@wonsol`; the legacy Wave 4 debate, calibration, evidence gate and contract builder stay authoritative and unchanged, and contract 1.9.0 is unchanged (see the panel-mode block after the shadow steps). In UC-2 (post-execution) runs the flag is accepted and ignored until Stage 5.

The panel is a Tier 2 mechanism and is called only after the **final** tier is 2. Order of decisions: (1) Wave 0 alias routing (§4 Wave 0 step 0.5) and executor class (§7.1); (2) budget pre-flight (§4.0 step 0.9); (3) Waves 1-2: the T1 card, coverage map, blind calibration of the T1 card, rubric; (4) only now `--t2-engine` is read, at the start of Wave 3. Both the requested and the effective engine are written to `tier_decision.yaml` (§5.4) and, when the panel runs, to its manifest.

**Rules.**

- **D1.** A `--depth quick`, `--tier 1`, `--no-escalate` or rubric-stopped T1 run never calls the panel and never reads `--t2-engine`.
- **D2.** The engine flag is checked after the depth, pin, budget and rubric decisions, never before.
- **D3.** A run pinned to T2 (`--depth deep` or `--tier 2`) whose reviewer pool yields fewer than 2 distinct eligible classes does not silently run T1 or one reviewer. The §7.1 WARN (`"executor class collides with reviewer pool; N=2 floor cannot be satisfied with disjoint set."`) and `executor_exclusion_degraded: true` (when exclusion caused it) apply under every engine, as today. The further effects apply **only when the effective engine is `panel`**: `t2_floor_unmet` is added to `degraded_components` (a benign token, outside the chain-critical set), `status` is forced to `partial`, and REPORT.md opens with a banner naming the unmet floor. Under `shadow` the legacy rotation decides (including its existing §7.1 degrade), and `t2_floor_unmet` is recorded in the panel telemetry only: no `degraded_components` entry, no `status` change, no banner. A rubric-driven escalation keeps the existing silent-safe T1 degrade of §7.1 with the WARN. N=2 is the minimum in every case. A GPT author leaves `@wonsol` two Muse reviewers, one class, so this rule applies before `manifest init` and `executor_exclusion_degraded: true` is set: a pinned run starts both, adds `t2_floor_unmet`, sets `status: partial` and opens `REPORT.md` with the banner; an ordinary run gives the single-agent result with a warning.
- **D4.** A cause found before `manifest init` (a reviewer's launch route has kind `none`, an unmapped model, a broken check of §4.3a (a)) runs the legacy rotation, after the agent-file check of §7.1 passes, and records `panel_fallback_reason`, except a route refused with `reason: agent_file_differs` and, under `panel`, a resolve command that fails (with `ExclusionExhausted` for the first reviewer too), does not know `--launch-role`, times out after 120 seconds or prints no readable resolution: then the file check has not passed and no reviewer set runs at all (difference (e)). After `manifest init`, difference (e) applies under `panel`; under `shadow` a step that cannot run still records the reason and the run continues as legacy.
- **D5.** `N_eff` is the smaller of `--reviewers` and 3 for reviewers started by agent name, whatever the short-name count; for reviewers started on a short name, the older list included, it is `min(--reviewers, alias count, 3)`. The anchor (the template's fixed slot, resolved first) is never dropped.

| Depth / pin / modifier | Tier path | Panel called? | Notes |
|---|---|---|---|
| `--depth quick` | T1 only | No | `--t2-engine` is not read (D1) |
| `--tier 1`, `--no-escalate` | T1 | No | not read (D1); `--no-escalate` warns if C < 0.85 |
| `--depth standard`, rubric stops | T1 | No | not read (D1) |
| `--depth standard`, rubric escalates | T1 work, then T2 | By default (`--t2-engine panel`) and with `--t2-engine shadow` | with `--t2-engine legacy`, never |
| `--depth deep` | forced T2 | as the row above | D3 applies; `deep` never means more reviewers |
| `--tier 2` | forced T2 | as the row above | D3 applies |
| `--budget-remaining N`, N < 5 | STOP | No | |
| N = 5 | T1 forced | No | `budget_forced_tier_downgrade: true` |
| 6 <= N < 65 | routed by §4.0 step 0.9, third row: allow T1; a rubric escalation to T2 is downgraded to T1 with WARN when N < 65 | No when downgraded | follow step 0.9 as written (its row label stops at N < 52, its text at N < 65); this subsection adds no budget logic |
| N >= 65 or unset | as the rubric directs | per the rows above | the panel adds no budget logic |
| executor class collides with the pool | N=2 floor, then T1 degrade (§7.1) | only if at least 2 distinct eligible classes remain | D3 for pins |
| `--unattended` | unchanged | per the rows above | |

**Shadow-mode steps (UC-1, effective engine `shadow`).** These steps run next to the legacy Waves 3-5; they add artifacts and telemetry and change no verdict, no stable contract field and no `merge_method`. The legacy debate, blind calibration, evidence gate and contract builder stay **authoritative and unchanged**, the legacy card files and the legacy Wave 4 call are not touched, and every panel artifact goes to `<output>/panel/`. A step that cannot run records `panel_fallback_reason` (D4) and the run continues as legacy. After each step call `superclaude review manifest advance --out <output> --stage <stage>` (stages `resolved`, `dispatched`, `collected`, `calibrated`, `clustered` after the steps below, `debated` after the legacy debate, `validated` after the evidence validator, `published` after the legacy writers finish); the stages are advanced in order and none is skipped. A stage that carries data takes it as `--payload <file>`, a JSON object (`{"outputs": {<name>: <sha256>}}`; the `resolved` payload is `{"reviewers_requested": <N>, "reviewers_resolved": <M>}`).

1. **Resolve and freeze.** Run `superclaude review panel resolve --template @reflect-pre --run-id <reflect run id> --kind first --hard-exclude-class <executor class> --strict-distinct` and keep its stdout. On the gateway the shadow template is refused (`invalid reflect resolution`, exit 1): when this resolve fails on the gateway, record `panel_fallback_reason: shadow_unavailable_on_gateway`, write no panel cards and finish the real review with no banner; `SUPERCLAUDE_REVIEW_ENV=anthropic-only` still runs shadow mode. Executor class unknown (`executor_class_source: unknown`): omit `--hard-exclude-class`, keep the fail-open path of §7.1 and `executor_class_resolved: false`. `ExclusionExhausted` for the anchor: re-resolve once with `--template @reflect-pre-x2` before any dispatch and record `anchor_replaced: true`; a second exhaustion, or a null `launch`, is rule D3/D4. Then freeze: `superclaude review manifest init --out <output> --run-id <reflect run id> --snapshot <output>/artifacts/input-snapshot.yaml --template-sha256 <template_sha256> --tiers-sha256 <tiers_sha256> --brief-template-sha256 <sha256 of refs/reviewer-spec.md> --schema-id review-panel/1 --schema-id findings-v2 --t2-engine-requested shadow --t2-engine-effective shadow --author-class <executor class>` (the two hashes come from the resolve output; omit `--author-class` when the author's class is unknown). Write the resolve stdout to `<output>/panel/resolution.json` exactly as printed: the file is the unmodified output of `review panel resolve` and is never rewritten to match the legacy rotation. `review panel resolve` has no reviewer-count option and does not apply `N_eff` (rule D5), so the legacy run and the resolution can differ; `panel_parity` records whether they do. Run shadow measurement runs with the default reviewer count. Then advance `resolved` with `--payload` holding `{"reviewers_requested": <N>, "reviewers_resolved": <M>}`.
2. **Parity.** Compare, in order, the `(persona, model class)` pairs of `panel/resolution.json` (persona by resolution order: analyzer, qa, refactorer; model ids mapped to classes through the tier file's `classes`) with those of the legacy rotation as it ran, and record `panel_parity: true|false`. When parity is false the legacy rotation still runs, the value is recorded and nothing is blocked. Every shadow reviewer card header carries `persona:`, `model_class:` and `model:`, written by the orchestrator: `model:` (the model requested, not proof of who answered) is copied verbatim from `reviewers[N].model` of `panel/resolution.json` (the pin), never from the model the harness reports; when the harness reports a different model, write it on an extra `model_observed:` header line. The Stage 2 aggregator recomputes parity from the card headers and `panel/resolution.json`, and does not trust the recorded boolean.
3. **Briefs and dispatch.** Briefs are the legacy briefs plus the one findings-block instruction line of `refs/reviewer-spec.md` (only when the effective engine is `shadow`; a legacy run's briefs are unchanged). Dispatch is the legacy dispatch, after the agent-file check of §7.1 passes. Record each reviewer attempt with `manifest advance --stage dispatched --reviewer-id <id> --attempt-id <n> --completion <state>`, then advance `dispatched`; when the cards are back, record each attempt's completion the same way with `--stage collected`, then advance `collected`. A stage accepts attempts only while it is the next stage to commit.
4. **Normalize.** Parse each card's `## Findings block`. Record `findings_block_compliance_rate` here: the cards whose block is valid on this first parse, over the reviewers dispatched, before any re-ask. An invalid block gets one bounded re-ask for the block only; the card body still reaches the debate. Write the count of valid blocks after the re-ask to `<output>/panel/notes.md`. The orchestrator never edits, remaps or normalizes a reviewer's findings itself: a block that still fails after the one re-ask stays invalid.
5. **Calibration.** The legacy blind calibration (Wave 3C, §11.3) is unchanged except for the one brief line named below. Its results are kept wherever the legacy run keeps them: recorded runs show a `calibration:` block inside the card, a separate file per reviewer or one shared file, so do not assume the card carries a block. Apply the Fable and Tier 0 filter to the calibrator pick as to every reviewer: neither is ever picked. Only after calibration, write `<output>/panel/cards/reviewer-<N>.md` for each reviewer: the header lines `persona:`, `model_class:` and `model:` (step 2), a blank line, that card's `## Findings block`, then a fenced `yaml` block `calibration:` with `per_finding:` mapping each finding id **exactly as it is written in that card's findings block** to a numeric confidence from 0 to 1 (`F1: 0.85`). In shadow mode exactly one instruction line is appended to the end of the calibrator brief: `Also report one confidence from 0 to 1 for each finding id of the card's findings block, written exactly as in the block, in a fenced yaml block calibration: per_finding: (F1: 0.85); leave out a finding you cannot score. Your card score is unchanged.` The card-level score still feeds the rubric and the debate exactly as in §11.3, and a legacy run's calibrator brief does not carry the line; a finding the calibrator did not score is left out of the map (it is reported as uncalibrated), and no number is invented from a verdict word or copied from the card score. The legacy card files stay as they are. Advance `calibrated`.
6. **Clustering and pre-check (telemetry and flagging only).** When the run assigned coverage rows to the reviewers, first write `<output>/panel/coverage.json`, `{"reviewer-<N>": {"assigned": [row ids], "observed": [row ids]}}` with one entry per card (the rows the reviewer's brief assigned and the rows its card reports; `{}` for a card with none), and add `--coverage <output>/panel/coverage.json` to both commands below and to the `clusters_kept` command of step 8; `verify-citations` stops with an error when the file has no entry for a card. Without the file, a card with no findings and a finding with `coverage_rows` are rejected by the block parser: the first is listed invalid, the second is left out of the pre-check. Run `superclaude review cluster <output>/panel/cards --snapshot <output>/artifacts/input-snapshot.yaml --out <output>` and `superclaude review verify-citations --cards <output>/panel/cards --snapshot <output>/artifacts/input-snapshot.yaml --root <repo root> --out <output>`. Neither drops anything and neither feeds the debate. Every citation the pre-check flags joins the evidence-validator re-read set even when its sampling would have skipped it; the validator alone decides drops, and `citations_dropped` keeps its sample-count meaning. Record `cluster_agreement` (never compared with the convergence thresholds, never routes anything) and read the `calibrated_findings` value the cluster command prints (`n/m`): record it as `calibration_coverage` in the telemetry; when n is 0, or below m, the causes include calibration ids that differ from the finding ids and findings the calibrator left unscored (step 5 leaves an unscored finding out of the map on purpose). Compare the ids under `per_finding:` with the ids of the findings block: fix them in `panel/cards/` and rerun the cluster command before the `clusters_kept` pass only when they differ; unscored findings stay uncalibrated and are reported as such. The run itself continues as legacy. Advance `clustered`.
7. **Debate (legacy, unchanged).** After it, write `<output>/adversarial/merged-verdict.yaml` from the debate's merged output and return contract (`merge_method`, `verdict`, `convergence_score`, `base_variant`, `source_cards` and the merged findings; copy, never invent a value) and confirm it with Glob or Bash: the EV-1 rule of Wave 4 reads exactly that path, and a copy under `adversarial/adversarial/` or a `merged-verdict.md` alone does not satisfy it. Then advance `debated`, record `debate_skipped_similar` (true when the child's log says the variants were substantially identical; the real null score stays null). Read the installed `sc-adversarial-protocol` return contract: when it names a judge record it as `judge_identity`; when it does not, record `judge_identity: unknown` and `judge_class_collision: unknown`, never `false`. When a judge id is known, assert it is not a Fable model and not a Tier 0 alias, and note a class collision with a reviewer or the executor in `<output>/panel/notes.md`.
8. **After the evidence validator.** Write the finding ids it kept to `<output>/panel/kept-ids.txt`, one `reviewer-<N>:<finding id>` per line (each reviewer numbers its own findings, so a bare id would keep that id in every card) and run `superclaude review cluster <output>/panel/cards --snapshot <output>/artifacts/input-snapshot.yaml --out <output> --kept <output>/panel/kept-ids.txt` (the `clusters_kept` pass; `clusters.json` is not touched). Advance `validated`.
9. **Identity.** Record `identity_source` from the S-ID spike: `observed` when the adapter read the reviewer's resolved model id from its transcript, `requested-pinned` (an unverified assumption) when it only knows the model it asked for. Compare each card's `reviewer_model_self_report` with the pin; a mismatch sets `identity_mismatch_suspected: true` in telemetry and in `<output>/panel/notes.md`. While the identity is `requested-pinned` or the executor class is unknown, the panel notes make no claim of verified independence.
10. **Publish.** Before it, confirm that the contract records `reviewer_personas` and `reviewer_models` (the legacy rotation as it ran, as in §9.1) and no top-level key outside the stable list; every shadow field goes under `telemetry:`. After the legacy writers have written `REPORT.md.draft`, `return-contract.yaml` and `audit.log`, publish the report as step 5.1 of section 4.5 says; that step holds both publish commands. The panel telemetry fields are listed in §9.2 under `telemetry:`; the three stable-contract files stay as the legacy writers produce them, with `contract_version` 1.9.0.

**Panel-mode steps (UC-1, effective engine `panel`).** The default engine, as §3.1 states. Under `panel` the panel's reviewers replace the legacy Wave 3 rotation of §7.1. The steps are the shadow steps 1 to 10 above, by number, with the differences below; nothing else in them changes, and a step that cannot run follows difference (e). What the panel decides and what it leaves to the legacy path:

| Part | Under `panel` | Where |
|---|---|---|
| Reviewer selection | panel-authoritative: the `@wonsol` resolution, cut to `N_eff` (D5), anchor first | difference (a) and (b) |
| Findings capture | panel-authoritative: a findings-v2 block in every card, parsed, one bounded re-ask | shadow step 4 |
| Calibration | legacy, unchanged | shadow step 5 |
| Clustering and citation pre-check | flag-only: flagged citations join the evidence-validator re-read set and nothing else | shadow step 6 |
| Debate and verdict | legacy, unchanged: Wave 4 through `sc-adversarial-protocol`; `merge_method` keeps its two legal values | shadow step 7 |
| Evidence validator, contract builder | legacy, unchanged; every panel field goes under `telemetry:` | shadow steps 8 to 10 |

- **(a) Template and freeze.** Step 1 resolves `@wonsol`, not `@reflect-pre` (the shadow template; the panel engine does not use it): `superclaude review panel resolve --template @wonsol --run-id <reflect run id> --kind first --hard-exclude-class <executor class> --strict-distinct --launch-role reflect-reviewer`, with the executor-class and fail-open rules of shadow step 1. The `@reflect-pre-x2` anchor replacement belongs to shadow only: under `panel` an `ExclusionExhausted` anchor is a failed resolve (rule D4, difference (e)), so no reviewer set runs. `wonsol` is not a `reflect-` template, so the checks that `validate_reflect_profile` makes for those apply here by this text: no resolved model is a Fable model or sits in Tier 0, no more than 3 reviewers, every resolved model has a `classes` entry in the tier file, and no reviewer has route kind `none` (its `launch_route`); a resolution that breaks one is rule D4. A route refused with `reason: agent_file_differs` is the exception: difference (e) refuses the reviewer set. So does a resolve command that fails, times out or prints no readable resolution: run it from the session's working folder, the one the reviewers start in, with a 120 second timeout. `manifest init` takes `--t2-engine-requested panel --t2-engine-effective panel` and `--author-class <executor class>` (omitted when the author's class is unknown). The resolution can hold fewer than 3 reviewers; N=2 still meets the floor of §7.1, below it is rule D3 or D4.
- **(b) Counts.** The `resolved` payload holds `reviewers_requested` = `N_eff` and `reviewers_resolved` = the reviewers kept, the first `N_eff` entries of `panel/resolution.json`, never above `reviewers_requested` (`superclaude review manifest` refuses that).
- **(c) Dispatch and cards.** Each kept reviewer is started by its `launch_route` in `panel/resolution.json`, with the persona of its resolution order: kind `agent` starts the agent type the route names, with no `model` argument; kind `alias` starts `reflect-reviewer` with the route's name as `model`. A backup model is chosen at resolve time, never at start. A start failure is a `failed` attempt: record it with `--failure-reason agent_type_not_found` when the harness does not know the agent type, and with another code such as `model_error` when the model fails. Never retry it and never replace it with the session's own review. Tell the user: "<reviewer id> did not start (<reason>). To run this check on Claude models, set `SUPERCLAUDE_REVIEW_ENV=anthropic-only` and run it again." Each card is written to `<output>/reviewer-cards/reviewer-<N>-card.yaml`, the path the legacy cards use and the unchanged Wave 4 call reads (`--compare <output>/reviewer-cards/reviewer-1-card.yaml,...`, §8). The call names one card per reviewer that ran: with two reviewers (`@wonsol` in an anthropic-only run keeps two) it names `reviewer-1-card.yaml,reviewer-2-card.yaml` and no `reviewer-3-card.yaml` is read, as for a legacy run at the N=2 floor (§7.1); the `panel/cards/reviewer-<N>.md` copies of shadow step 5 are written for the cluster command. There is no parity step and no `panel_parity` value. `reviewer_personas` and `reviewer_models` record the reviewers that ran.
- **(d) Briefs and calibrator.** The briefs are the legacy briefs plus the findings-block instruction line of `refs/reviewer-spec.md` (added when the effective engine is `shadow` or `panel`). The calibrator brief carries the one line of shadow step 5, which is not repeated here.
- **(e) Fallback: `manifest init` is the line.**
  - Refused route first. When the `launch_route` of any reviewer in the resolution has `reason: agent_file_differs`, a file in a project agents folder (the main folder's too, in a git worktree) takes a reviewer's name, or its frontmatter is not in the strict shape that shows its name (`---` lines around it; each unindented line `key:` or `key: value`, an empty one only in indented text or a `|` or `>` block; one plain `name:`; quoted values closed on their line; no anchors, tags, repeated keys or odd line-break characters), so no multi-reviewer set starts, whatever else the resolution breaks: not the older list, not another panel reviewer. Run no `manifest init`, no Wave 4 debate and no identity check, and record no reviewer. Give the single-agent result (the Tier 1 card) with `status: partial` and `tier_reached: 1`, record `t2_engine_effective: panel` and `panel_fallback_reason: agent_file_differs`, and open `REPORT.md` with a banner: no reviewer set ran, the reason `agent_file_differs`, and the fix, naming the file or folder that `launch_route.file` gives (remove it, rename it or bring its frontmatter into that shape, then run again; a file that takes a reviewer's name must be removed or renamed). Publish as a run with no manifest (step 5.1, the `mv` command that carries no check).
  - No eligible first reviewer. When the resolve command fails with `ExclusionExhausted`, no model is left for the first reviewer once the executor's model class (the plan's author) is left out. This is a failed resolve: give the single-agent result (the Tier 1 card) with `status: partial` and `tier_reached: 1`, record `t2_engine_effective: panel` and `panel_fallback_reason: resolve_failed`, run no `manifest init`, no Wave 4 debate and no identity check, publish as a run with no manifest, and open `REPORT.md` with a banner that says no reviewer set ran because no first reviewer is eligible with the author's model class left out (`ExclusionExhausted`). Do not tell the user to run `superclaude update`: the command ran as built. The older list never runs for this.
  - No readable resolve. When the resolve command fails, does not know `--launch-role`, times out or prints no readable resolution, for any other reason than the one above, the file check has not passed: give the same single-agent result, with `panel_fallback_reason: resolve_failed` and a banner that names the failure and the fix `superclaude update`. The older list never runs for this.
  - Before `manifest init`, any other cause of D4 runs the older list, the pre-panel rotation of §7.1, after the agent-file check of §7.1 passes: record `t2_engine_effective: legacy` and `panel_fallback_reason`, write no panel manifest, and the run continues as legacy. The older list runs for no other cause.
  - When the older list replaces a requested panel, `REPORT.md` opens with a banner: the panel did not run, the reason, the models asked for, the names used, and the fix `superclaude update`. `status` is `partial`. Record each older-list reviewer with `superclaude review identity record --out <output> --run-id <reflect run id> --step reflect-pre --round 1 --reviewer-id <id> --agent-id <agent id> --requested <short name> --replaced-panel <code>`, where `<code>` is `agent_file_missing` or `launch_check_failed`, then run the check of (j) with their agent ids. When the `identity check --help` probe of (i) fails (a command too old for `--launch-role` is also too old for this), record no older-list reviewer and run no check: publish without it, as (i) says, and add its "model records are missing" banner. An explicit `--t2-engine legacy` run and a shadow fallback show no banner and no `partial` from this rule.
  - After `manifest init` the reviewer set is fixed and the older list never starts: a reviewer that fails to start or finish is a `failed` attempt, a later step that cannot run is recorded, and `t2_engine_effective` stays `panel`. Fewer than 2 finished reviewers gives the single-agent result with `status: partial` and a banner naming what failed.
- **(f) Unchanged tail.** Shadow steps 7 to 10 (debate, evidence validator, identity, publish) apply as written: `<output>/adversarial/merged-verdict.yaml` is still written, no top-level contract key is added, and `contract_version` stays 1.9.0.
- **(h) Record every attempt.** For each reviewer kept, record its attempt with `--reviewer-id` (the `reviewer_id` of `panel/resolution.json`), `--attempt-id 1` and `--completion`, for the `dispatched` stage and again for the `collected` stage (`--completion failed` for a reviewer that failed); in a run that (i) puts in scope, make the `collected` record with `--agent-id <agent id of the started reviewer>` as (i) says, because a record made without it stays "unknown" and the id cannot be added later; advancing `collected` is refused until every resolved reviewer has a `collected` attempt, and the error names the command to run.
- **(i) Records of who answered.** A run is in scope when it is a check before work starts, its final tier is 2 and `--t2-engine panel` was requested; a check of finished work and a `--t2-engine legacy` run are unaffected by (i), (j) and the check of step 5.1. A run whose route difference (e) refused has no reviewers and runs no check either. A card's `model:` is the model requested, not proof of who answered: only the gateway proxy's `AGENT` line for that reviewer's agent id proves it, and a reviewer's own statement of its model never fills `served_model`. Before the first record, run `superclaude review identity check --help` once. When that probe fails (the installed command is too old), record without `--agent-id`, run no check, publish without it, set `status: partial` and open `REPORT.md` with the banner "model records are missing". Otherwise record each reviewer's `collected` attempt with `--agent-id <agent id of the started reviewer>` (and `--failure-reason <short code>` for a failed one); a reviewer that already has a `collected` attempt is not started again. The one re-ask for a broken findings block (step 4) is recorded too: `superclaude review identity record --out <output> --run-id <reflect run id> --step reflect-pre --round <invocation of manifest init> --reviewer-id <id> --agent-id <agent id of the re-ask> --resolution <output>/panel/resolution.json --reask`. It adds no attempt and no vote; when another model answered the re-ask, the report says so.
- **(j) Check, report and result file.** Once, after `collected` is advanced, run `superclaude review identity check --out <output> --run-id <reflect run id> --agent-id <agent id> --failed <reviewer id>`, repeating `--agent-id` for every started reviewer and `--failed` for every failed one. It exits 1 while a record is missing: run the repair command printed for each gap, then check again. Copy its values into the report draft and the result file. `REPORT.md` gets one line per reviewer: asked for, answered by (or "unknown"), backup used (`fallback_used`). When no reviewer's model was proved, one line at the top of that list says so. A Sonnet answered by a newer version than asked is called "newer version of the same family". The result file gets `telemetry.reviewer_identity` with `reviewers` (the printed `records`), `distinct_requested` and `distinct_served`; `reviewer_models`, `identity_source` and `contract_version` do not change. The result file also gets `telemetry.reviewer_identity.classes`, the printed `classes`. When the printed `floor_unmet` is true, add `t2_floor_unmet` to `degraded_components`, set `status: partial`, open `REPORT.md` with a banner naming the classes that reviewed, and keep the reviews. `t2_model_class_diversity` (`full` with 3 or more classes, else `degraded`) and `t2_vendor_diversity` (`multi` with 2 or more vendors, else `single`) come from the finished reviewers, not from the aliases. The healthy `@wonsol` trio has two classes (two Muse models and one GPT), so it reads `degraded`, and `REPORT.md` says that this is why.

### 4.5 Wave 5 — Detailed step addition

**Step 5.0 (sc-adversarial pre-invocation probe and F1/F2/F3 fallback).** Before calling `Skill sc-adversarial-protocol`, probe its existence with a no-op `Skill('sc-adversarial-protocol', args='--help')`. If the probe returns `skill not found`:

- **F1**: retry the probe once after a short backoff.
- **F2**: on second probe failure, use the highest-calibrated single Tier 2 reviewer verdict as the fallback merged result; mark `merge_method: single-reviewer-fallback`.
- **F3**: route to Tier 3 only if user explicitly opts in (`--remediate`); otherwise surface `adversarial_unavailable: true` and `status: partial`.

The fallback path is **loud, never silent**: every F-step writes to audit.log; the return contract carries `adversarial_unavailable: true`.

**Step 5.1 (write the report draft, hand it to the evidence validator, publish it).** This is the Wave 5 step that writes the report. A helper's Write tool refuses a new Markdown file whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS, so the orchestrator writes the report body with Write to `<output>/REPORT.md.draft` and never to the final name. The skeleton is the one in `refs/report-template.md`. It then hands that draft to the `evidence-validator` agent (`report_draft_path=<output>/REPORT.md.draft`, the validator gate of section 11.2), and every later edit of the report goes to the draft. For a Tier 2 run under the `shadow` or `panel` engine, also one that fell back to `legacy`, after the evidence validator has returned and before the publish step, the orchestrator adds the `## Findings block` section of `refs/report-template.md` as the last section of the draft. After `return-contract.yaml` and `audit.log` are in `<output>`, a script step creates the final name. When `<output>/panel/manifest.json` exists and its `state` field reads `validated`, publish with the `manifest advance` command below (it renames the draft to the final name and records the hashes of the three files). In every other case, including a run that fell back or has no manifest, publish with `mv`, record the manifest state (or `none`) in `audit.log`, and attempt no manifest advance. `report_path` stays the absolute path to `<output>/REPORT.md`, the final report: put it into `return-contract.yaml` before the publish step (the path is known beforehand, and the publish step records the contract's hash), and hand it to the caller once the report is published.

The two publish commands. For a run in scope (§4.3a (i)) the identity check is joined to the publish command with `&&`, so nothing is published while a record is missing; give it the same `--agent-id` and `--failed` values as in §4.3a (j):

- manifest state `validated`: `superclaude review identity check --out <output> --run-id <reflect run id> --agent-id <agent id> --failed <reviewer id> --contract <output>/return-contract.yaml && superclaude review manifest advance --out <output> --stage published --report-draft <output>/REPORT.md.draft`
- every other case: `superclaude review identity check --out <output> --run-id <reflect run id> --agent-id <agent id> --failed <reviewer id> --contract <output>/return-contract.yaml && mv <output>/REPORT.md.draft <output>/REPORT.md`

For every other run, and for a run whose probe of §4.3a (i) failed, the commands carry no check:

- manifest state `validated`: `superclaude review manifest advance --out <output> --stage published --report-draft <output>/REPORT.md.draft`
- every other case: `mv <output>/REPORT.md.draft <output>/REPORT.md`

### 4.6 Wave 6 — Tier-3 remediation handoff (detailed step addition, FR-RV3-MED.3)

**Step 6.R (route selection — first step of Wave 6).** There is one route, the plan route. The older MDTM route for `--remediate --depth deep` was removed in 6.1.0. `--depth` never changes the route: `--depth deep` only sets the review depth (Tier 2). Record `remediation_route: plan` in `audit.log`; the route table lives in `refs/remediation-handoff.md` "Route selection":

- no `--remediate` (any depth, including `--depth deep` alone) → no Wave 6 at all.
- `--remediate` (any depth) → **plan route**: `sc:workflow-protocol` builds the package tasklist `.dev/tasks/to-do/<slug>/<slug>.md`; the user runs `/sc:implement <pkg>/<slug>.md`.
- headless `claude --print` + `--remediate` → the plan route. The `superclaude reflect run` wrapper gets no plan on its current review route, so it applies nothing and its `--fix` only prints a warning.
- `--unattended` + `--remediate` (shared rules: `~/.claude/WORKER-CONTRACT.md`) → the headless rule above applies whatever the terminal state (AUTO-FIXABLE registers only, no yes/no prompt).

Wave 6 runs ONLY when `--remediate` is accepted (Tier 3). Acceptance is **interactive** (the yes/no opt-in prompt in `refs/remediation-handoff.md`) OR **headless auto-accept** (FR-9): under non-interactive `claude --print` (no TTY — the reflect-wrapper's launch mode), `--remediate` auto-accepts and authors the corrective tasklist package WITHOUT the yes/no prompt for **AUTO-FIXABLE** registers (solely Drift/Necessary); the headless plan route skips Phases B and C (in the apply loop the wrapper's re-audit would be the verification; that loop does not run today). **HUMAN-REQUIRED** registers (any Regression, or `needs_human_decision: true`) author nothing auto-runnable and emit `remediation_plan_path: null` (see `refs/remediation-handoff.md` "Headless auto-accept under `--print`"). Either way reflect AUTHORS but NEVER runs `/sc:implement` (§"Will Not").

**Plan route — phases (detail in `refs/remediation-handoff.md` "Plan route").** `sc:workflow` cannot read a handoff file, so the state to preserve (Regression/Drift items, `needs_human_decision`, grounding gaps) travels as a plain `## Reflect Verdict State` section in `<output-dir>/remediation-source.md` (no checkbox or numbered-list lines — the `sc:workflow` gate rejects them).

- **Phase A — Build the plan:** write `remediation-source.md` (flatten any numbered/checkbox lines copied from the report to plain bullets or prose first), then `Skill sc:workflow-protocol` on it with `--depth standard --handoff none` (never `--handoff implement`; never `--output`, retired in workflow). Workflow creates the package `.dev/tasks/to-do/<slug>/` (`<slug>.md`, byte-exact `source.md`, `return-contract.yaml`). On `status: success`, resolve the absolute tasklist path from `plan_path`, record it as `plan_path` in `audit.log` and emit it as `remediation_plan_path`; otherwise surface the code and set `plan_path=null` with no retry.
  Under `--unattended` (shared rules: `~/.claude/WORKER-CONTRACT.md`) Phase A passes `--unattended --report-dir <report-dir>/nested/workflow-<n>/ --handoff none` to that call (`<n>` counts from 1 and is never reused), lists the nested contract in `artifacts`, also when the call failed, and reads `plan_path` from that nested worker contract's `report_path`, as `refs/remediation-handoff.md` states.
- **Phase B — Consume workflow's built-in pre-review (interactive gate only):** `sc:workflow` runs `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<slug>.md` itself (its Wave 4, advisory). Do NOT call reflect again on the tasklist; read `reflect_status` / `reflect_report_path` from its `return-contract.yaml` and surface them. Findings never edit the tasklist: on `refactor`, append to `remediation-review-notes.md` (Phase A rewrites `remediation-source.md` each pass and re-includes the notes as `## Review Feedback`) and re-run Phase A (new package). `skipped|failed` → say so and fall back to the `self-review` agent on the tasklist. That nested reflect call is the sanctioned exception to the §"Will Not" rule against reflecting on reflect's own intermediate output (see below).
- **Phase C — Execution gate:** record `baseline_ref` (`git rev-parse HEAD`), surface the literal `/sc:implement <pkg>/<slug>.md` command, and stop. The skill never runs it.
- **Phase D — Post-execution validation (user-triggered):** `sc:implement` treats the package as managed (ledger = sibling `progress.md`) and archives it to `.dev/tasks/done/<slug>/` after a fresh FINAL, so resolve the package by id (to-do vs done) first, then `/sc:reflect --mode post --spec <report.md> --tasklist <resolved-pkg>/<slug>.md --diff <baseline_ref> --task-log <resolved-pkg>/progress.md` (no `--remediate`).

The contract fields `remediation_task_path` and `handoff_memory_key` stay in the schema so older reports still load; they are always `null` from 6.1.0 and nothing writes a handoff file. The built tasklist path is emitted as `remediation_plan_path` (contract 1.8.0, additive; `null` when no plan was built) and `remediation_route` is recorded in `audit.log`.

**Degenerate no-op (FR-3.5):** when `--remediate` is NOT accepted (no Tier 3), Wave 6 never runs and `remediation_plan_path: null`. This is expected, not a failure.

---

## 5. Tier-Decision Rubric (Wave 2)

The rubric routes work to T1 or T2 by combining a calibrated confidence score with three structural signals. Numeric thresholds are concrete and documented; the rubric is the source of truth for escalation.

### 5.1 Hard overrides (no rubric evaluation)

| Override | Result |
|----------|--------|
| `--tier 1` | STOP at T1 (skip Wave 3+) |
| `--tier 2` | ALWAYS escalate to T2 |
| `--depth quick` | STOP at T1 |
| `--depth deep` | ALWAYS escalate to T2 |
| `--no-escalate` | STOP at T1 with warning if confidence < 0.85 |
| `confidence-calibrator` failed AND no inline fallback verdict | STOP at T1, mark `partial`, recommend re-run |

### 5.2 Rubric inputs

From Wave 1D calibration:

- `C` = calibrated confidence (0.00-1.00), arithmetic mean across 5 dimensions per `refs/reflection-rubric.md`
- Five dimensions: **Citation grounding**, **Coverage completeness**, **Deviation-classification clarity**, **Risk surface coverage**, **Recommendation actionability**

Structural signals from Wave 1B:

- `S_scope` — touched-file count from diff (UC-2) or tasklist-item count (UC-1)
- `S_domains` — distinct domains touched (code, infra, docs, tests, config — counted from file paths)
- `S_dev_density` — for UC-2 only: ratio of unmapped diff hunks to total hunks; for UC-1: ratio of unmapped spec requirements to total requirements (D13: computed over the UNION requirement set, parsed + inferred)

(See `refs/reflection-rubric.md` for full dimension definitions, scoring criteria, and the calibrator-selection algorithm with disjoint-set rule.)

### 5.3 Decision logic (applied in order; first match wins)

| # | Condition | Decision |
|---|-----------|----------|
| 1 | `C ≥ 0.90` AND `S_scope ≤ 5 files` AND `S_domains == 1` AND `S_dev_density ≤ 0.05` AND `coverage_pct ≥ <coverage-floor>` AND NOT `coverage_undefined` AND NOT `coverage_degraded` AND NOT `surface_unreached` AND NOT `reachability_unreachable` | **STOP at T1** — high confidence, narrow scope, single domain, near-zero ambiguity |
| 2 | `C ≥ 0.85` AND `S_scope ≤ 10 files` AND `S_domains ≤ 2` AND `S_dev_density ≤ 0.10` AND NOT `coverage_degraded` AND NOT `surface_unreached` AND NOT `reachability_unreachable` | STOP at T1 with WARN if `S_dev_density > 0.05` |
| 3 | UC-2 AND any single hunk classified as `Regression` candidate by Wave 1 | **ESCALATE** (regression must be debated by ≥2 reviewers; structural mechanism, not a confidence question) |
| 3a | UC-2 AND a Reuse-Miss at rung L3 mapped to Drift or Regression (§10.8) | **ESCALATE** (a shipped high-confidence duplicate is debated by ≥2 reviewers — same asymmetric-cost logic as rule 3 Regression) |
| 4 | `S_domains ≥ 3` | ESCALATE (multi-domain reflection cannot be reliably done by a single reviewer card) |
| 5 | `S_dev_density > 0.20` | ESCALATE (too many unmapped artifacts for a single-pass verdict) |
| 6 | `C < 0.85` | ESCALATE |
| 7 | `--strategy enterprise` set on caller | ESCALATE (enterprise default per sc-brainstorm convention) |
| 8 | Default | STOP at T1 |

Default `<coverage-floor>` is **0.90**. `--coverage-floor 0.95` is an optional high-safety override.

**Pre-filter precedence (D13).** `coverage_undefined`, `coverage_degraded`, and `surface_unreached` are TABLE-WIDE pre-filters, not row conjuncts alone: when `coverage_undefined` or `coverage_degraded` is set, or when `surface_unreached` is set from a SUCCESSFUL runtime-surface sweep with `runtime_surface_unreached ≥ 1`, NO STOP row (1, 2, or the row-8 default) may fire and the run routes to Tier 2; the row-1/row-2 conjuncts are redundant safeties, the pre-filter is authoritative. Explicit user pins outrank the pre-filter: `--tier 1`, `--depth quick`, and `--no-escalate` (all §5.1) proceed at the pinned tier and emit a loud WARN naming the overridden flag; for `surface_unreached`, the pinned run also forces `status: partial`. A degrade-only runtime-surface run (`runtime_surface_unreached == 0`, regardless of `runtime_surface_degraded`) does NOT force Tier 2 through this pre-filter; its Grounding Gap path independently prevents a clean PASS. The §5.1 calibrator-failure row also proceeds at T1 but already forces `status: partial` with a re-run recommendation, and its WARN names the degraded flag too. The coverage-floor comparison in row 1 reads `coverage_pct` (parsed semantics, §9.1).

**Reachability-dominance precedence (FR-RH1, P-1).** A real-boot-proven `reachability_unreachable > 0` (FR-RH1 §6.1 step 5.6) ORDERS ABOVE B's static `surface_unreached` Tier-2 routing. The two signals route differently and must NOT be conflated: `surface_unreached` (FR-RSR) fires only on a SUCCESSFUL static runtime-surface sweep with `runtime_surface_unreached ≥ 1` and is a degrade-only **Tier-2 routing** pre-filter (it does not by itself set `regression_present` or STOP); `reachability_unreachable` (FR-RH1) is set ONLY when a real-boot verifier observed the contracted sink absent, which maps via §10.4 to a **Regression** (`regression_present: true`) and trips §5.3 rule 3 (ESCALATE — a real Regression debated by ≥2 reviewers, escalate-and-block). Therefore when both are present, the real-boot `reachability_unreachable` Regression DOMINATES: the run escalates and blocks via rule 3 / §10.4, not merely routes to Tier 2 via the degrade-only `surface_unreached` path. The `AND NOT reachability_unreachable` conjuncts on STOP rows 1/2 are redundant safeties that ensure a real-boot Regression is never masked into a T1 STOP by an otherwise-clean surface sweep; the §10.4 Regression mapping is authoritative. B's `surface_unreached` rows and the FR-RSR degrade-only routing are PRESERVED unchanged — this clause is additive and orders the two signals, it does not remove the static-surface path.

### 5.4 tier_decision.yaml audit artifact (composite-score recording)

V2's priority-rule logic (§5.3) is the deciding mechanism. V5's 5-signal composite_score is recorded in `<output>/artifacts/tier_decision.yaml` for audit visibility:

```yaml
selected_tier: 1 | 2
fired_rule_number: <int>           # which §5.3 rule fired (deterministic first-match)
coverage_degraded: <string> | null # "parsed-sparse" when the Step 1B.2b guard fired (D13); table-wide pre-filter, explains a forced T2 regardless of which STOP row would have fired
surface_unreached: <string> | null # "runtime_surface_unreached" when the FR-RSR successful-sweep pre-filter forced T2; table-wide pre-filter, explains a forced T2 regardless of which STOP row would have fired
composite_score: <float 0-10>      # V5 5-signal sum
per_signal_breakdown:
  scope_size: <0-2>
  task_count: <0-2>
  blast_radius: <0-2>
  spec_density: <0-2>
  ambiguity_signals: <0-2>
escalation_reason: <string>        # human-readable rationale
t2_engine_requested: legacy | shadow | panel | null  # §4.3a: the --t2-engine value as passed, `panel` (the default) when the flag is absent; null when the final tier is 1 (the flag is not read)
t2_engine_effective: legacy | shadow | panel | null  # §4.3a: the engine that ran (`legacy` when `--t2-engine legacy` was passed or a requested `panel` or `shadow` fell back); null when the final tier is 1
panel_fallback_reason: <string> | null  # §4.3a rule D4: why a requested `shadow` or `panel` engine ran the legacy rotation, or `agent_file_differs`, `resolve_failed` or `check_launch_failed` when no reviewer set ran (difference (e), §7.1); null otherwise
```

The three engine keys are additive audit keys of this artifact, not contract fields; `contract_version` stays 1.9.0.

Grader `yaml_field` asserts both `fired_rule_number` and `composite_score` are present. The composite is *recording*, not deciding.

### 5.5 Why these thresholds

- `0.90` for the strict T1 ceiling matches CLAUDE.md global rule 3 (≥90% confidence to proceed without alternatives). Reflection findings that the reviewer is willing to call ≥0.90 *and* narrowly-scoped *and* single-domain are the cases where ensemble verification is not cost-justified.
- `0.85` is the medium-confidence floor inherited from sc-troubleshoot's Wave 2 gate.
- `S_dev_density > 0.20` is the "structural ambiguity" trigger — at one in five unmapped artifacts, a single reviewer cannot adjudicate without ensemble pressure.
- Regression candidacy at rule 3 is non-negotiable because asymmetric cost: shipping a missed regression is far worse than spending T2 tokens debating one.

### 5.6 Escalation reason logging

The matching rule number + numeric values are written to the audit log:

```
escalation_decision:
  tier_reached: 2
  rule_matched: 3
  confidence_calibrated: 0.91
  S_scope: 8
  S_domains: 2
  S_dev_density: 0.07
  regression_candidate_count: 1
  reason: "regression_candidate_requires_debate"
```

---

## 6. Code-graph evidence chain

The protocol grounds every claim in a concrete symbol-anchored evidence chain. The chain's floor is native Grep, Glob and Read plus Bash for diagnostics; codebase search is used first wherever the chain says so (call `mcp__litellm__augment_code-augment_code_search` (`repo_owner`/`repo_name` from `git remote get-url origin`, `branch` = the repository's default branch; it sees pushed code only); if that tool is not available, call `mcp__auggie__codebase-retrieval`. For uncommitted or unpushed changes use codegraph or Grep), and the codegraph tier sits above the floor for definitions, outlines, callers and impact. The floor is permanent and is normal evidence, not a degraded mode: no degraded token is emitted for using it.

Codegraph usage rules: read `~/.claude/CODEGRAPH.md` (in a dev checkout without an install, the labelled fallback is `src/superclaude/core/CODEGRAPH.md`). Run its readiness check once per run in Wave 0 and record `index_state`, `checked_at`, `worktree_root` and `projectPath` in `audit.log`. A codegraph step below runs only when the index is usable (`fresh`; a `stale` index gives leads that never feed a count, a severity or a verdict) and its lookup tools are listed; otherwise, and whenever a lookup fails or returns nothing, the floor step beside it runs unchanged and the matching `graph:*` token goes into `degraded_components` (§6.5). A codegraph row locates code; it is not a citation until the cited range is re-Read (§6.2).

### 6.1 Mandatory evidence-gathering chain (Wave 1A)

For every touched file in UC-2, or every spec-referenced module in UC-1:

```
1. (Wave 0 only) memory hydrate per §6.3 — no project-activation step
2. mcp__litellm__augment_code-augment_code_search (else mcp__auggie__codebase-retrieval) <file/module>; codegraph_node {file, symbolsOnly: true} when usable; then Grep for the file's definitions (`def |class |function `) and Read the file   # structural map
2a. codegraph_node {file, line} for the hunk when usable; else (or no match) Grep for the hunk's symbol definition (`def <name>|class <name>|function <name>`), then Read the range   # diff-hunk → declaration; floor zero hits → find_declaration_no_match
3. codegraph_node {symbol, includeCode: true} to locate when usable; Read the located range of <relevant-symbol>          # symbol body
3b. codegraph_search {query: <Type>, kind: "class"} candidates when usable, each confirmed by Grep and Read; Grep for `class .*\(<Base>\)` / `implements <Iface>` / `impl <Trait> for` (best effort, advisory)   # polymorphic surface
4. codegraph_callers {symbol} + codegraph_impact {symbol, depth: 1} when usable (signatures via codegraph_node; non-call references via Grep); Grep with a word-boundary pattern (`\b<symbol>\b`), then Read each call site   # downstream impact + signatures
4b'. Runtime-surface tagger (UC-2 only): classify diff-hunk symbols by resolved symbol kind/decorator against `refs/runtime-surface.md` allowlist; emit `runtime_surface_requirements` (requirement_id optional/null) and one audit.log row
4b. Runtime-surface production-caller sweep (UC-2 only): extend the already-fetched step-4 referrers; partition production vs test/comment via `refs/runtime-surface.md`, consult degrade oracle + rootwalk before any UNREACHED, write `<output>/artifacts/runtime-surface-ledger.yaml`, and emit one audit.log row
4a. Task(reuse-auditor, candidates=<new/body-changed symbols from 2a/4, ≤12>, stage=post, repo_root, output_path=<output>/artifacts/reuse-audit.yaml, index_state, checked_at, worktree_root, projectPath)  # FR-REUSE.1 — outward reuse/consolidation neighbour search; the four codegraph run-state fields come from the Wave 0 readiness check
    → agent RETURNS findings; orchestrator persists them to output_path, then consumes reuse-audit.yaml
      (per-candidate verdict/tier/neighbours; run-level max_overlap/degraded/sampled). stage=post is fixed here
      (Wave 1A is the UC-2 post-execution chain). Path matches
      `reuse_audit_path` in the output schema below.
    Orchestrator-level (Wave 1A, Tier 1) — NEVER nested inside a spawned subagent.
    Fallback: agent unavailable → inline Grep skeleton-grep degrade, findings CAPPED at advisory L2,
    degraded_components += "neighbour-search:auggie_unavailable"; NEVER STOP.
5. Bash: the project's own linter / type-checker on <file>   # diagnostics (safety envelope §6.1.1)
5.5. Bash (scoped verify)                                   # UC-2 verification run (safety envelope §6.1.1)
5.6. contracted-sink reachability & oracle-admissibility gate  # UC-2, side-effect-bearing reqs only; real-boot-only Regression (§6.1 step 5.6; FR-RH1)
6. Re-Read each cited file:line range before quoting    # citation-grounding
7. (skipped) third-party / dependency surface — the native floor has no dependency lookup; the dependent claim stays [INFERRED]
```

Step 2a (FR-2) resolves a diff hunk to its declaration site before the body is read: `codegraph_node {file, line}` when the index is usable, else Grep for the definition, then Read the range; `find_declaration_no_match` is emitted only when the Grep floor also finds nothing. Step 3b (FR-1) enumerates the polymorphic surface on a **best-effort** basis: no codegraph tool resolves dispatch, so `codegraph_search` class candidates are advisory and each is confirmed by Grep and Read and fires for `kind ∈ {Interface, AbstractMethod, Protocol, Trait, Class}` — `Class` is **included** (C3) because a base class is the usual polymorphic anchor: a Grep hit on `class .*\(<Base>\)` / `implements <Iface>` / `impl <Trait> for` is an implementor site, and an empty result is recorded as "none found (best effort)" with no degrade, because dynamic registration is invisible to a textual search. Both steps are fail-open per §6.5 and emit one `audit.log` row each per the §4 per-step convention.

Step 4 uses `codegraph_callers` and `codegraph_impact {depth: 1}` when the index is usable (caller rows give the caller's definition line, so each call site is re-Read before it is cited; non-call references such as imports and string uses come only from Grep), then a Grep with a word-boundary pattern followed by a Read of each call site; the Read yields each referrer's surrounding signature or docstring where it matters, so no separate extended-info call exists. In UC-2 the step-4 counts also come from the Step 1B.3 `/sc:impact` call (`> Skill sc:impact-protocol` with `--diff <baseline_ref> --depth 1 --limit 100 --output-dir <output>/artifacts/impact --caller sc-reflect-protocol`), which is read only through its contract and logs production and test counts separately; the steps 4b'/4b production-caller partition and every severity rule keep using the step-4 referrers. The run emits `references_extended_info_used: false` to `audit.log` as a constant, kept so the audit-log shape stays stable.

Step 4b' (FR-RSR.1) is the deterministic, LLM-free runtime-surface tagger. It runs in UC-2 only (never `--mode pre`) and keys off the diff hunk's resolved symbol kind/decorator from steps 2/2a/3 plus the `refs/runtime-surface.md` surface allowlist — **not** off a requirement id that may be mapped later in Wave 1B. It emits `runtime_surface_requirements: [<ids>]` when mapped ids exist; a surface hunk with no mapped requirement is still tagged with `requirement_id: null` and the sweep still runs. Non-surface diffs emit `runtime_surface_requirements: []`, `runtime_surface_sweep_ran: false`, and zero added runtime-surface cost. Kind-resolution failure routes to `DEGRADE` (FR-RSR.3/8 → §10.6 Grounding Gap), never silent-skip. It emits one `audit.log` row per the §4 convention with `{wave: 1, step: "4b'", timestamp, outcome, evidence_ref}`.

Step 4b (FR-RSR.2/3/4/8) is a read-only production-caller sweep that **extends the already-fetched step-4 Grep referrer result**; it does not add a second referrer-fetch call. For each tagged runtime-surface symbol, it partitions referrers into production vs test/comment using `refs/runtime-surface.md` (including inline-test markers such as Rust `#[cfg(test)]` and in-file `Test*`). It then writes `<output>/artifacts/runtime-surface-ledger.yaml` with one row per evaluated edge (`requirement_id`, `symbol`, `edge`, `status`, `production_referrers`, `evidence_ref`) and reduces edges to a per-symbol verdict under `DEGRADE-on-any-incompleteness > UNREACHED > REACHED`. The sweep MUST consult the degrade oracle (any row match → `DEGRADE`) and the entrypoint-rootwalk (`REACHED` from any enumerated root; partial enumeration → `DEGRADE`) before emitting any `UNREACHED`. It emits `runtime_surface_unreached` as a symbol count, `runtime_surface_degraded` when any symbol reduces to `DEGRADE`, and preserves `len(unreached_surfaces) == runtime_surface_unreached`. It never re-probes tool availability: a failed step-4 Grep or Read for an edge degrades the affected edge to §10.6 Grounding Gap, sets `runtime_surface_degraded: true`, appends `"runtime-surface:backend_unavailable"` to `degraded_components`, continues over remaining edges with no global abort, and NEVER STOPs. It writes only under `<output>/`, never emits a clean PASS for a tagged surface whose reachability could not be evaluated, and emits one `audit.log` row per the §4 convention with `{wave: 1, step: "4b", timestamp, outcome, evidence_ref}`.

**Contract emission is mandatory and name-exact (FR-RSR.7).** Whenever the sweep ran (`runtime_surface_sweep_ran: true`), the §9.1 contract MUST carry ALL SIX `runtime_surface_*` fields by their exact names on EVERY path, including a fully-REACHED run. Map each per-symbol verdict ONLY through those fields — a REACHED symbol is `runtime_surface_unreached: 0` + `runtime_surface_degraded: false` + `unreached_surfaces: []`; a DEGRADE symbol is `runtime_surface_degraded: true` plus a §10.6 Grounding Gap (and is NOT added to `unreached_surfaces`); an UNREACHED symbol increments `runtime_surface_unreached` and adds one `unreached_surfaces[]` entry. Do NOT improvise alternative keys (`runtime_surface_reachable`, `reachability_path`, `static_caller_absent_is_expected`, etc.) — they are invisible to the §9.3 consumer map and break the contract. The dynamic/registry/decorator/[project.scripts]/reflection cases resolve to DEGRADE (oracle, FR-RSR.3), never a bespoke "reachable: true" — a confidently-traced dynamic path is still recorded as `runtime_surface_degraded: true` + Grounding Gap, because static reachability cannot soundly prove it.

Step 5 (diagnostics) runs the project's own linter or type-checker on the touched file through Bash, choosing the tool from the project's own configuration (`ruff`, `mypy`, `tsc`, `cargo` and the other control-(b) verbs) and building the command from the fixed template under the §6.1.1 envelope. Its exit code is classified by the §10.4 exit-code taxonomy (`ruff` / `mypy` exit 1 is an `S_dev_density` signal, not a Regression). It is gated and skipped exactly like step 5.5 (`--no-verify`, Bash unavailable) with the same `verification_skip_reason` values, and never STOPs the skill.

Step 5.5 (FR-RV3-MED.4) is the **verification run** — step 5 (does it lint and type-check) plus scoped tests/build (does it pass), both executed through Bash. It is **UC-2 default-on** and gated: it runs only when Bash is available in the active tool set and `--no-verify` was not passed; otherwise it skips with `verification_skip_reason: tool-unavailable` or `--no-verify` (`read-only-project` stays a legal contract value but is no longer produced) and degrades §10.4 Regression detection to the task-log claim with a Grounding Gap entry (never STOP). Every invocation is governed by the consumer-side safety envelope specified in §6.1.1 below. It emits one `audit.log` row per the §4 per-step convention whose `evidence_ref` points at the per-invocation artifact.

Step 7 (FR-4) `search_deps` is **skipped**: the native floor has no third-party dependency lookup. A claim that rests on an upstream third-party API's behavior stays marked `[INFERRED]` rather than `[VERIFIED]`; `third_party_api_grounding` is emitted as `[]` and `third_party_api_verified` as `false`. No degraded token is emitted for the skip (expected absence).

Removed steps. Step 4.5 (transitive type hierarchy) and Step 7' (change-summary corroboration) no longer exist. The stable audit fields `type_hierarchy_invoked: false` and `summarize_changes_invoked: false` are emitted as constants so the audit-log shape stays stable; there is no hierarchy slice, no hierarchy-gap weight and no corroboration signal.

Step 5.6 (FR-RH1, UC-2-only) is the **contracted-sink reachability & oracle-admissibility gate** — it closes the fail-open blindspot where the code is present, the unit tests are green, and a proxy observable is emitted, but the *contracted durable sink is never reached* (composition root never binds the facade; emitter error discarded; oracle greps a proxy sink). It fires **only** for *side-effect-bearing requirements* whose acceptance criterion names a `contracted_sink` the changed symbol does not itself own. **v1 blocking eligibility requires an explicit machine-readable `durable_sink:` / `@sink` annotation**: without that annotation, semantic classification of the effect noun is **advisory telemetry only** — it MAY record an advisory candidate but MUST NOT set `reachability_unproven`, MUST NOT create a Grounding Gap, MUST NOT set `needs_human_decision`, and MUST NOT change `status`. For each eligible requirement the gate grounds two sub-claims by reusing artifacts already in hand — **reachability** (the step-4 referrer Grep shows the sink's binder bound at the entry/composition root, and the step-6 re-Read shows the emitter result is not discarded) and **oracle-admissibility** (the acceptance/e2e oracle observes the *contracted* sink, not a proxy such as journald/slog/stdout/unit-pass/code-presence). **Proof bar — Regression is real-boot-only:** only a best-effort step-5.5 Bash boot (under the §6.1.1 envelope) that observes the contracted sink **absent** after exercising the booted entrypoint can set `unreachable` / `regression_present`. Static binding absence, discarded emitter result, unresolved sink identity, oracle mismatch, or real-boot-unavailable are advisory recall signals and can yield at most `unproven` — a §10.6 Grounding Gap — and only when a blocking annotated sink exists; they can NEVER set `regression_present`. **Telemetry-only skips:** `--no-reachability` (the operator rollback path) and the absence of *both* `--spec` and `--tasklist` set `reachability_gate_ran: false` with the matching `reachability_skip_reason` (`--no-reachability` | `spec-and-tasklist-absent`) and a null ledger with zero counters; a skip MUST NOT create or append `grounding-gaps.yaml`, MUST NOT set `needs_human_decision`, and MUST NOT force `status: partial`. The gate adds **no new tool class** (R8: it reuses steps 4, 5.5, and 6) but does add bounded work (1-3 turns per side-effect requirement, ≤12 scanned, ≤36 turns, ≤1 real boot). It writes one row per evaluated requirement to the reachability ledger (schema §9.1) and emits a `reachability_gate_invoked` audit row per the §4 per-step convention. Fail-open per §6.5; NEVER STOP. This is a contracted-sink gate and intentionally does NOT reuse FR-RSR runtime-surface, UNREACHED, or degrade-only semantics. The gate operates under `contract 1.7.0` (UC-2 reachability_* block).

**Step 5.6a (C7 — required-capability reachability pass, UC-2, annotation-free blocking).** Step 5.6's durable-sink gate blocks only on an explicit `durable_sink:` / `@sink` annotation and only on a real-boot proof; that is why the v1.4.1 WS-dial capability slipped (it had no annotation and no boot, so the gate was advisory-only, and the FR-RSR sweep reduced `Subscribe` to `REACHED` on a bare production referrer while the caller's `err==nil` guard swallowed the sentinel — see the reflect-miss analysis, Layers 1-3). Step 5.6a closes that with a distinct pass that does NOT depend on an annotation:

- **Trigger.** A capability the driving `--spec`/`--tasklist` (spec/TDD) marks **in-scope AND enabled-by-config** is a **REQUIRED capability**. The spec declaration IS the contract — it substitutes for the `durable_sink:` annotation Step 5.6 otherwise requires, so a required capability is blocking-eligible EVEN WITHOUT any `durable_sink:` / `@sink` annotation.
- **Both FR-RH1 sub-claims, carried into the annotation-free path (static, no real-boot required).** A required capability reduces to reachable ONLY when BOTH hold: (1) its runtime entrypoint / composition root **invokes** the capability AND the caller's use of the **result is consumed** — not discarded, not swallowed by a dead error-guard (the `if …; err == nil { … }` shape that silently no-ops on a not-implemented sentinel); AND (2) the callee is a **non-sentinel** implementation (not an `ErrNoStream`-shape stub). A **symbol-edge referrer is NECESSARY BUT NOT SUFFICIENT**: a production caller that merely EXISTS at the symbol edge but whose result is discarded/dead-guarded, or that reaches a sentinel-only callee, MUST NOT reduce the capability to `REACHED` (this is the Layer-2 symbol-edge-vs-behavioral gap that let `Subscribe` read as `REACHED` via `menu.go:663` despite dialing nothing).
- **Mapping.** A required-but-unreachable capability (either sub-claim fails) is a **Regression** — `reachability_unreachable += 1`, `regression_present: true`, trips §5.3 rule 3 (escalate-and-block) — mapping to `refs/deviation-taxonomy.md` `reachability_unreachable ⇒ Regression`. Unlike Step 5.6's durable-sink gate, this static behavioral-unreachability of a *spec-declared required* capability is itself blocking; it does NOT require a real-boot (the spec declaration is the contract the static proof is measured against). Where the sweep genuinely cannot statically decide consumed-ness or callee-vacuousness, it degrades to `unproven` (§10.6 Grounding Gap, `needs_human_decision`), never a silent `REACHED`.
- **Every-SG scope + no cross-gate deferral (the FR-RSR opportunistic-application fix).** The required-capability reachability pass and the runtime-surface-gap lens run on **EVERY** SG/gate that ships a capability, not opportunistically on the ones with a visible smell. **Invariant:** a runtime-surface-gap or required-capability-reachability finding deferred at one gate MAY NOT be closed by any downstream gate (a later SG, a docs pass, a soak) WITHOUT an explicit reachability proof (a landed wiring + a test that exercises the production path). "Deferred to a later phase," "documented/honest," or a downstream gate's silence is NOT a reachability proof.

This pass reuses steps 4 and 6 (no new tool class), rides the existing `reachability_unreachable`/`regression_present` gating fields, and is additive to Step 5.6 (it does not weaken the durable-sink gate's real-boot rule for annotated sinks; it adds an annotation-free blocking path for spec-declared required capabilities).

Step 4a (FR-REUSE.1) is the **outward reuse/consolidation neighbour search** — the inverse of the inward symbol-walk above. For each new/body-changed symbol (incl. new files), it delegates to the `reuse-auditor` agent (§7), which fingerprints behaviour (capability + skeleton, name-agnostic), fires one capability-keyed auggie query per candidate (cap ≤12/run; overflow → `neighbour_search_sampled: true`), re-Reads each returned neighbour `file:line` before citing it (§6.2), and returns `reuse-audit.yaml` (per-candidate `tier`/`verdict`/composite-scores + run-level `max_overlap`). It is invoked at **orchestrator / Tier-1 level only** — never inside an already-spawned subagent (subagent→agent nesting can fail). The agent returns *findings only*; the skill maps each `confident-duplicate` onto §10.8 Reuse-Miss (Drift/Regression by evidence) and routes `maybe-related`/insufficient-grounding to §10.6 Grounding Gaps. Fail-open: agent or auggie unavailable → inline Grep skeleton-grep, findings CAPPED at advisory L2, `degraded_components += "neighbour-search:auggie_unavailable"`; NEVER STOP. Emits one `audit.log` row (`reuse_sweep_invoked`, `candidates_scanned`, `neighbours_found`, `max_overlap`) per the §4 per-step convention.

The chain does not ask the model to self-assess whether it has enough information — the protocol *produces* the evidence and lets the rubric score whether grounding is sufficient.

### 6.1.1 Bash verification safety envelope (FR-RV3-MED.4)

The Bash tool runs **non-mutating verification only** (tests/linters/type-checkers/build — the §6.1 step 5 diagnostics and the step 5.5 verification run). This is the **SOLE shell-execution surface** the reflect orchestrator touches for verification — reviewers have no command-execution path, and the restricted `reflect-reviewer` agent (L1) carries no `Bash` tool at all, so this envelope governs only the orchestrator-driven §6.1 step 5 and 5.5 calls. The Bash tool runs the command through a shell with **no upstream allowlist or sandbox of its own**, so the entire safety envelope is **consumer-side**. A first-token allowlist is *necessary but not sufficient* — under a shell an allowlisted first verb still permits a chained mutation (e.g. `pytest ; rm -rf src`). The envelope therefore validates the **whole command structure**, not just the first token. Note that control (b)'s allowlist is a CLOSED set with `git` absent, so every git verb is already rejected here regardless of the no-mutation denylist below — the denylist's git-verb enumeration (L3) is a defense-in-depth backstop, not the closure of the reviewer-persona Bash/L1 incident vector. All nine controls are mandatory:

- **(a) Template construction, not prose assembly.** The command MUST be built from a fixed allowlisted-verb template with arguments supplied as a vetted token list. The command string is NEVER assembled from raw spec/tasklist prose (untrusted by definition).
- **(b) Verb allowlist.** The first token MUST be in `{pytest, ruff, mypy, make, uv, npm, tsc, cargo}`; otherwise the command is rejected with `verify_blocked: true` + `verify_blocked_reason: "verb '<v>' not in allowlist"` and is **not** invoked. The allowlist is checked against the **base** verification command's first token, NOT against the fixed protocol-added `timeout` / `env -u SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE` wrapper prefix from controls (d)/(i) — those wrappers are protocol-authored, never user-supplied verbs, so `timeout` and `env` are never themselves allowlisted as selectable verbs.
- **(c) Structural metacharacter rejection (the load-bearing C1 control).** Reject outright with `verify_blocked: true` + `verify_blocked_reason: "metachar-denied"` any command containing a shell control character — semicolon `;`, pipe `|`, ampersand `&`, dollar `$`, backtick `` ` ``, redirect `>` / `<`, newline, or parentheses `(` `)`. This validates the whole command structure; a denylist of mutation *verbs* alone is insufficient against shell composition. Such a command is **never** passed to Bash.
- **(d) Per-call timeout.** Wrap every command as `timeout <N> <cmd>` with default **120s, max 600s** (the Bash tool's own timeout is not relied on, so the wrap is consumer-side). A timeout kills the command, records `exit_code: 124` + `verify_timeout_hit: true`, classifies it Grounding Gap, and the run continues.
- **(e) Output cap.** Record and surface at most 51200 characters (50 KB) of captured stdout/stderr per invocation, tail-truncated by the orchestrator after the call returns (control (c) forbids in-command pipes and redirects, so the cap is applied to what is recorded).
- **(f) `cwd` scoping.** Scope `cwd` to the affected subtree (blast-radius reduction).
- **(g) Per-invocation audit artifact (M-ARC1).** Each invocation is appended to `<output>/verify-logs/invocations.yaml` as an array entry `{cmd, exit_code, duration_ms, stdout_path, stderr_path, blocked_reason, deviation_class}`. The files that `stdout_path` and `stderr_path` name are raw output, so they go to the ignored spool `.dev/evidence/<run>/`, never under `<output>/`: `<run>` is the basename of the output folder, `.dev/` is at the git top-level of the current directory (the current directory outside git), and both paths are recorded relative to it. A spool file never holds a secret: before writing either log, replace every token, password, API key, private key or other credential in it with `[REDACTED]`. Before the first log, if `.dev/evidence/.gitignore` is absent, Write it with the single line `*`. Give each log a name that no file in that folder has, so no run overwrites another's. `invocations.yaml` itself stays in `<output>/verify-logs/`. These ignored files are an explicit exception to Waves 0-6 writing only under `<output>/`. The step-5.5 audit row references this artifact via its `evidence_ref` field — the per-invocation data is **NEVER inlined** into the fixed 5-field per-step audit row.
- **(h) `--no-verify`.** Disables the verification run globally (`verification_skip_reason: --no-verify`).
- **(i) Wrapper-marker strip (verification subprocess only).** After the base verification command passes controls (a)–(c) and the no-mutation gate, every step-5 and step-5.5 invocation MUST be executed as the fixed protocol-authored wrapper `timeout <N> env -u SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE <validated base command>`, so the verification subprocess does NOT inherit `SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE` from a parent reflect-wrapper run. Without this strip, a verification command that itself invokes `superclaude reflect run` (e.g. the reflect CLI's own tests) trips the `commands.py` recursion-breaker guard and self-suppresses, producing a false degraded/null-convergence outcome on a clean audit. This strip applies **only** to the non-mutating verification/build/test subprocess class governed by this envelope. It does **NOT** authorize clearing, unsetting, or overwriting the marker for reflect audits, emitted reflect gate commands, or auto-run corrective `/sc:implement` execution — those children MUST keep `SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE=1` so nested-gate suppression remains intact. `env -u` here is a fixed wrapper prefix, **not** a user-selectable allowlisted verb (control (b) still validates the base command's first token). The strip preserves controls (d)–(h): the `timeout <N>` wrap from (d) remains the outer wrapper, the executed command is recorded in `<output>/verify-logs/invocations.yaml` per (g), and when `--no-verify` (h) disables the verification run no marker-stripping wrapper runs at all.

**No-mutation gate.** Independently of (b)/(c), any command matching the mutation denylist (`git commit`/`git push`, the read-but-forbidden working-tree git verbs `git reset` / `git stash` / `git checkout` / `git clean` / `git rebase` / `git merge` / `git worktree` / `git restore` — i.e. `git <any mutation>` as a broad backstop — `pip install`, `rm`, or any redirect to a repo path outside `<output>/`) is rejected with `verify_blocked_reason: "mutation-denied"` and never invoked. In-test side effects (a test that writes fixtures within its own scope) are best-effort only (OQ-M7) — the gate governs the *command*, not the test internals. **(L3 defense-in-depth — NOT the incident vector.)** These git verbs are enumerated as a backstop only: control (b)'s verb allowlist is a CLOSED set (`{pytest, ruff, mypy, make, uv, npm, tsc, cargo}`) that already rejects EVERY git verb because `git` is absent from it, so no git command can reach this gate through the orchestrator's verification call. The reflect-reviewer mutation incident vector traveled the **reviewer-persona Bash-tool / L1** path (all-tools reviewer personas), which L1 + L2 close; §6.1.1 governs only the orchestrator-driven verification call, so this denylist extension is strictly defense-in-depth and does not by itself close the incident vector.

### 6.2 Citation-grounding via re-Read (anti-staleness)

Per CLAUDE.md "Context freshness discipline" S1: before any `file:line` citation enters a draft report, the orchestrator MUST have Read the source file within the last 5 tool calls. The hook layer enforces this at edit time but not for chat citations — the protocol enforces it explicitly by inserting a re-Read step immediately before Wave 5 evidence-validator hands off.

### 6.3 Memory pattern (per-project, expiring)

Cross-session memory is plain markdown files read with `Read` and written with `Write`; no MCP server is involved. `<project>` is the git top-level of the current directory (`git rev-parse --show-toplevel`), or the current directory outside git (one store per worktree). Before the first write under `<project>/.superclaude/`, if `<project>/.superclaude/.gitignore` is absent, create it with the single line `*`.

```
Read  .superclaude/memory/reflect/last-pass-{project-slug}.md    # Wave 0 hydrate (missing file = memory miss)
Read  docs/memory/reflect/deviation-patterns-{slug}.md           # Wave 0 hydrate (recurring deviation signals; tracked cold-start calibration baseline)
Write .superclaude/memory/reflect/last-pass-{slug}.md <summary>  # Wave 5 persist (single-owner file, overwritten whole)
Write docs/memory/reflect/deviation-patterns-{slug}.md <merged>  # Wave 5 persist (tracked file: Read, merge, then Write whole)
Glob  .superclaude/memory/reflect/*.md                           # Wave 0 inventory
```

Retention rule: keep last 20 entries per file (an entry is one `## <run-id>` section); expire >90 days. Project slug derived from `pwd` basename; sanitize it (no `..`, no path separators) before building any path.

**Handoff files (retired in 6.1.0).** Earlier versions wrote `reflect/handoff-{slug}-{timestamp}.md` bridge files for the removed MDTM route. Nothing writes them now; existing ones are left in place.

**Retention (Wave 5, in-file, FR-8).** The retention rule is applied inside the file at write time, not by a separate delete pass. At Wave 5, before the `Write` of `last-pass-{slug}.md` or `deviation-patterns-{slug}.md`, trim the merged content to the last 20 entries and drop entries older than 90 days.

Retention rules:

- **Current pass protected.** Merge the current-pass entry AFTER the trim, so a >90-day all-stale file never loses the entry just written.
- **No deletion.** No primitive deletes a memory file. Old `handoff-*` files from earlier versions are not pruned by this skill; the user removes them.
- **Zero / degenerate case.** On the first-ever run (no file) or an all-stale file, still emit `memory_retention_actions: 0`.

Every read and write is fail-open per §6.5 and emits one `audit.log` row per the §4 per-step convention; the trim records `memory_retention_actions` (entries trimmed) to §9.2 telemetry. This touches memory files ONLY — it never touches project source.

### 6.4 Scripted checkpoints (removed)

The scripted self-assessment checkpoints and their checkpoint log no longer exist. Reflection is grounded solely in the §6.1 evidence chain and scored by the rubric.

### 6.5 Fail-open policy

Every optional tool call (auggie, codegraph, the `/sc:impact` call, the Bash verification run, the `reuse-auditor` agent) is fail-open: the protocol must never abort because an MCP tool is unavailable. The native Grep/Glob/Read floor is the permanent baseline of the §6.1 chain, so grounding with it is normal evidence and emits no degraded token. A missing auggie falls back to that floor and records `degraded_components: ["auggie"]` (§14). Every codegraph call is fail-open the same way: codegraph absent, unlisted, switched off, not initialized, foreign, stale or failing → the floor, and the matching `graph:*` token (`~/.claude/CODEGRAPH.md`) is added to `degraded_components`. `graph:*` tokens are informational: none is in the halt set, so none turns a run DEGRADED.

---

## 7. Agent Delegation Map

Every reusable agent is mapped to a wave; no agent is duplicated inline.

| Agent | Wave | Mode | Role | Fallback |
|-------|------|------|------|----------|
| `root-cause-analyst` | 1C | UC-2 | Investigate any deviation candidate found in Wave 1B; produce hypothesis card with `deviation_class` field | Inline orchestrator card |
| `self-review` | 1C | UC-2 (low-stakes) | Cheap 4-question completion pass (tests / edge cases / requirements / rollback) when `S_scope ≤ 3 files` AND `--depth quick` | Inline 4-question template |
| `requirements-analyst` | 1B | UC-1 | Build the spec-to-tasklist coverage map via the Step 1B.0 two-pass extraction (regex Pass 1 + quote-pinned inference Pass 2, D13); surface unmapped requirements across the union set | Inline orchestrator analysis |
| `confidence-calibrator` | 1D, 3C | both | Blind re-grade per the 5-dim reflection rubric; the dominant anti-anchoring mechanism (calibrator-model ≠ reviewer-model class — see §11.3 disjoint-set rule) | Inline orchestrator calibration with `calibration: inline-fallback` marker |
| `rf-qa` | 3B | UC-2 (structural) | Adversarial-stance structural QA on diff hunks; runs with `fix_authorization: false` (reflection never auto-fixes) | Inline orchestrator pass on `S_scope ≤ 3` |
| `rf-qa-qualitative` | 3B | UC-2 (documents) | Adversarial-stance content-level QA when the artifact under review is a document (PRD, TDD, tech-ref) | Skip; UC-2 still runs with `rf-qa` only |
| `audit-validator` | 5 | UC-2 (large) | When Wave 5 produces ≥20 findings, 10% random spot-check before report ships (lighter alternative to full evidence-validator pass) | Evidence-validator alone (more expensive but stricter) |
| `evidence-validator` | 5 | both | **Non-negotiable final gate**; re-Reads every cited file:line; drops unfounded items | Inline validation with `status: partial` and "validator unavailable" Grounding Gap |
| `sc:workflow-protocol` (skill, not agent) | 6 | UC-2 (post-execution remediation) | **Plan route (default for `--remediate`)**: build a corrective tasklist package (`.dev/tasks/to-do/<slug>/<slug>.md`) from `remediation-source.md` with `--depth standard --handoff none`; the user runs `/sc:implement` | None; surface the report path and recommend manual planning |
| `socratic-mentor` | 1C | UC-1 (deep) | Optional probing pass for `--depth deep` UC-1 when spec is ambiguous | Skip |
| `reuse-auditor` | 1A | both | Detect reuse/consolidation prior art for new/changed symbols (post) or proposed components (pre); fingerprint behaviour name-agnostically and return findings (verdict + tier + grounded neighbours) — **detection only, never classifies deviations or gates** | Inline grep-skeleton degrade (advisory-capped) |
| `reflect-reviewer` or a `reflect-reviewer-*` type | 3A | UC-2, and the UC-1 panel (§4.3a (c)) | Read-only Tier-2 heterogeneous deviation-audit reviewer (each `reflect-reviewer-*` type is the same reviewer on one named model); audits completed work vs spec/tasklist and classifies each divergence under the 4-category taxonomy (Authorized expansion / Necessary deviation / Drift / Regression); persona supplied via the per-reviewer brief; restricted `tools:` allowlist (no Bash/Edit/Write/Task) so it cannot mutate the repo under audit (L1) | Inline orchestrator pass / single-reviewer degrade |

(See `refs/reviewer-spec.md` for the brief template and reviewer composition rotation details.)

### 7.1 Reviewer composition rules (Wave 3A)

Reviewers are heterogeneous by model class, with persona supplied via the per-reviewer brief, to maximise representational diversity (Wisdom of Silicon Crowd, LLM-TOPLA). **All reviewers are `reflect-reviewer` or a `reflect-reviewer-*` type, all with the same read-only tools** (so each inherits the L1 read-only allowlist and cannot mutate the repo under audit); the **Persona rotation** column below is the brief-supplied lens, NOT a distinct all-tools persona agent-type. The §4 Wave 0 alias-routing table clamps the count of reviewers started on a short name, the older list included; reviewers started by agent name are capped by the smaller of `--reviewers` and 3 (§4.3a D5).

**Executor-class exclusion rule (anti-self-confirmation, structural).** The *executor* (the agent whose work is under review) MUST NOT appear in the reviewer pool. Reflect resolves the executor's model class at Wave 0 step 0.5b (a new sub-step inserted between alias resolution and reviewer composition) from `--executor-model <class>` flag, the `EXECUTOR_MODEL_CLASS` env var, or — if neither is set — from the most-recent commit-author hint in the task log (heuristic; emit `executor_class_source: flag | env | log-heuristic | unknown` to telemetry). When the executor's class is in the candidate rotation, it is **removed** from the rotation; if removal drops reviewer count below the gate floor (N=2 minimum for T2), reflect emits `executor_exclusion_degraded: true` and degrades to T1 with WARN: `"executor class collides with reviewer pool; N=2 floor cannot be satisfied with disjoint set."` This rule extends the §11.3 disjoint-set principle (calibrator class disjoint from reviewer classes) to also separate **executor class from reviewer classes** — the three classes (executor, reviewers, calibrator) form a partition where collisions weaken the structural anti-self-confirmation guarantee.

When `executor_class_source == unknown` (no flag, no env var, no log hint), reflect proceeds with the standard rotation and emits `executor_class_resolved: false` + WARN: `"executor class not resolved — anti-self-confirmation guarantee weakened; pass --executor-model to enforce."` This is fail-open by design: missing executor identity is not a STOP condition, but the weakened guarantee is logged loudly.

**Agent-file check before any reviewer start (every engine, both modes).** A project agent file can take the place of `reflect-reviewer`, so no reviewer is started by agent name until the check has passed. Panel starts by launch route are checked by `resolve --launch-role` (§4.3a (e)). Every other start takes this command first: the older list after a panel fallback, `--t2-engine legacy`, a shadow run, a check of finished work (post mode) and a repeat start of any of them. Run it from the session's working folder, the one the reviewers start in, with a 120 second timeout:

```text
superclaude review check-launch --launch-role reflect-reviewer
```

The check passes only when the command exits 0 and prints JSON with `"passed": true`. Anything else is a refusal: `"passed": false`, another exit status, a timeout, a missing or older `superclaude` command, or output that is not that JSON. On a refusal start no reviewer and give the single-agent result (the Tier 1 card) with `status: partial` and `tier_reached: 1`; record `panel_fallback_reason: agent_file_differs` when the command printed `"passed": false`, else `check_launch_failed`; open `REPORT.md` with a banner: no reviewer set ran, the reason, and the `file` the command printed (or the command's failure, with the fix `superclaude update`). From a refused check on (this one, or difference (e) of §4.3a) the rest of the run starts no agent by name at all, because a project file can replace any of them: do each later step inline (the Fallback column of the §7 table), run no Wave 4 debate and no Wave 6 hand-off.

| Reviewer count | Model rotation (BEFORE executor-class removal) | Persona rotation |
|----------------|----------------|------------------|
| 2 (`--reviewers 2`) | sonnet, haiku | analyzer, qa |
| 3 (default) | sonnet, haiku, (qwen \| kimi \| deepseek if alias available; else opus) | analyzer, qa, refactorer |
| 3 with `--strategy enterprise` | sonnet, haiku, opus | analyzer, qa, architect |

Post-removal: if the executor is `sonnet`, the N=3 default rotation becomes `haiku, (qwen|kimi|deepseek|opus)` and reflect adds the next-available class from the resolved alias set to restore N=3, or degrades to N=2 if no replacement is available. The N=2 minimum is hard — below it, T2 cannot fire.

The merge judge in Wave 4 is `sc-adversarial-protocol`'s internal scoring; per Khan et al. ICML 2024 Oral, the judge being a *different* class than the debaters is the right default. The protocol does not pin a judge model — sc-adversarial owns that selection.

### 7.2 New-agent discipline (one introduced: `reuse-auditor`)

The four hypothetical new agents discussed in enrichment notes (`coverage-mapper`, `deviation-classifier`, `tasklist-vs-diff-comparator`, `reflection-synthesizer`) are *deliberately not introduced* in this variant. Their work is absorbed:

- Coverage-mapping work → `requirements-analyst` agent (UC-1) + inline Wave 1B logic (UC-2).
- Deviation classification → driven by `refs/deviation-taxonomy.md` and applied by `root-cause-analyst` per-card; the taxonomy *is* the classifier.
- Tasklist-vs-diff comparison → inline Wave 1B (`git diff` parse + tasklist parse + bipartite match).
- Reflection synthesis → inline Wave 5 (mirrors sc-troubleshoot's inline Wave 5; new agent introduces bloat without value).

Rationale: keeping the SKILL.md within the sc-troubleshoot/sc-brainstorm band requires keeping inline logic *only* where the inline logic is templated. Where the work is open-ended hypothesis or judgement, agents stay. Where the work is mechanical mapping, inline stays.

**The one new agent — `reuse-auditor` — clears exactly that bar.** Note `deviation-classifier` was rejected above precisely because deviation classification *is* mechanical mapping (the §10 taxonomy is the classifier). Reuse/consolidation detection is the opposite: deciding "do these two symbols do the same thing despite zero shared name tokens?" is **semantic capability/skeleton equivalence** — open-ended judgement, not a lookup. It is also an `extract-shared` unit by its own §4 N≥2 rule: `sc:reflect` (Wave 1A) consumes it and any skill may, and skill-packaged refs can't be shared across skills, so the detection algorithm lives in one globally-addressable agent rather than being duplicated into each SKILL (cf. `evidence-validator`, "reusable by any skill"). Introducing it is the feature taking its own advice; the gate integration (§10.8 mapping, §14.5.2) stays inline — the agent relocates *detection*, not *gating*.

---

## 8. Cross-Skill Integration

| Skill | When | Why |
|-------|------|-----|
| `sc-adversarial-protocol` (Mode A `--compare`) | Wave 4 (T2 only) | Merge 2-3 reviewer cards into one verdict via the established debate + scoring + merge pipeline. Reflect does NOT re-implement debate. |
| `sc-workflow-protocol` | Wave 6 (T3, plan route — default for `--remediate`) | Build a corrective tasklist package from reflection findings with `--handoff none` (workflow runs its own advisory `--mode pre`); the user runs `/sc:implement <pkg>/<slug>.md`; gated on user opt-in. |
| `confidence-check` (skill) | Before any actionable recommendation in Wave 5 chat surface | CLAUDE.md global rule 3 — confidence ≥0.90 to proceed, 70-89% present alternatives, <70% ask. |
| `evidence-validator` (agent, but skill-level dependency) | Wave 5 | Mandatory final gate (see §11.2). |
| `sc-troubleshoot-protocol` | (Reverse direction — sc-troubleshoot invokes us in its Wave 6 Phase B/D) | Pre-exec + post-exec validation of `/sc:implement` runs (plan route). |
Invocation pattern (all via `Skill <name>`, never `/sc:<command>`):

```
Skill sc-adversarial-protocol with \
  --compare <output>/reviewer-cards/reviewer-1-card.yaml,reviewer-2-card.yaml,reviewer-3-card.yaml \
  --depth standard \
  --focus correctness,coverage,deviation-classification \
  --output <output>/adversarial/
```

Under `--unattended` (shared rules: `~/.claude/WORKER-CONTRACT.md`) the call passes `--unattended --output <report-dir>/nested/adversarial-<n>/` in place of `--output <output>/adversarial/` (`<n>` counts from 1 and is never reused), the nested contract is listed in `artifacts`, also when the call failed, and the EV-1 on-disk check below reads the `adversarial/` child that contract's `artifacts_dir` names instead of `<output>/adversarial/`.

Empty-response / partial-parse / missing-file guards apply per `sc-brainstorm-protocol/SKILL.md:280-285` — no synthetic 0.5 fallback; FAIL if response is unparseable or merged_output_path file does not exist on disk. Convergence routing: ≥0.75 PASS, ≥0.60 PARTIAL, <0.60 FAIL.

**Consumer-side field-name remap (`artifacts_dir` → `adversarial_artifacts_dir`).** When reflect Wave 4 consumes sc-adversarial-protocol's output, the producer emits its result-directory path under the field name `artifacts_dir` (sourced from `sc-adversarial-protocol/SKILL.md:435,453,2097`). Reflect's own return contract, however, exposes that same path under the field name `adversarial_artifacts_dir` (per §9.1 stable contract). Reflect MUST perform a mechanical key-rename at the parse boundary: read `artifacts_dir` from the sc-adversarial JSON, then write `adversarial_artifacts_dir` into the merged return contract. This is a concrete consumer-side remap, NOT an open question or a producer-side rename request — sc-adversarial's emitted field name is the source-of-truth and reflect adapts to it.

**Null `convergence_score` handling (F3 path / adversarial-unavailable).** When `adversarial_unavailable: true` (Wave 5 step 5.0 F3 path), `convergence_score: null` enters the return contract. Downstream consumers (sc-troubleshoot, task) and the §14.5.2 promotion gate MUST treat `null` as a distinct state, NOT silently route as `< 0.60` or `≥ 0.75`:

- The contract requires consumers to route on `merge_method` FIRST: if `merge_method == single-reviewer-fallback`, treat `convergence_score` as inapplicable and use the single-reviewer verdict's calibrated confidence as the routing input instead.
- A null comparison (`null < 0.60`, `null ≥ 0.75`, etc.) is undefined behavior — implementations MUST guard against it explicitly.
- For the promotion gate: per §14.5.2 condition 9, `tier_reached == 2 AND convergence_score == null` blocks promotion regardless of other conditions. A Tier 2 run with no merged adversarial verdict cannot promote.
- For non-promotion routing (e.g., a caller's status routing): null `convergence_score` translates to `status: partial` AND `next_action: halt-phase-for-review`. Consumers MUST NOT route a null as a default-PASS or default-FAIL.

**Wave 4 runtime exit STOP (ORCHESTRATOR-VERIFIES-ON-DISK) [EV-1].** This applies ONLY when Wave 4 runs (Tier 2; Tier-1 runs have no Wave 4 and no `adversarial/` dir, so the STOP does not apply to them). When Wave 4 runs, it is NOT complete until EITHER (a) the orchestrator reads disk (Glob/Bash, NOT a self-written field) and confirms `<output>/adversarial/merged-verdict.yaml` exists with `merge_method: adversarial` AND `<output>/reviewer-cards/` holds at least the resolved `--reviewers` count of blind-calibrated cards (minimum 2 per the §7.1 N=2 T2 floor, one card per reviewer), OR (b) a loud fallback legitimately fired and is corroborated on disk: `adversarial_unavailable: true` is set AND an audit.log F-step entry records the F2/F3 path (and `merge_method == single-reviewer-fallback` when the F2 path was taken). (RATIONALE: a real adversarial merge writes `merged-verdict.yaml` plus one calibrated card per reviewer; a raw file-count threshold is NOT used because a genuine merge legitimately writes only ~3 files into `adversarial/` -- the load-bearing evidence is the merged verdict + per-reviewer cards, not a fixed count.) The STOP catches the failure mode where a Wave-4 adversarial-merge attempt is reported complete but neither (a) the real merge artifacts are on disk nor (b) a corroborated loud fallback fired: that state is MALFORMED. On MALFORMED, do NOT advance past Wave 4 as if a merge succeeded AND do NOT halt-and-end: write a MALFORMED audit.log row and REMEDIATE -- re-run Wave 3-4 up to 2 additional times, or route to the loud F2/F3 fallback; HALT only if it remains MALFORMED after those bounded retries. (This STOP does NOT block the legitimate fallback path; it blocks silently treating an empty `adversarial/` dir, a missing `merged-verdict.yaml`, an illegal `merge_method`, or fewer reviewer-cards than reviewers as a successful merge.) The §12 eval-matrix detector (in the testability map) stays as belt-and-suspenders; this exit condition is the runtime gate.

---

## 9. Output Contract (Versioned)

Under `--unattended` (shared rules: `~/.claude/WORKER-CONTRACT.md`) the worker fields are added to this contract beside every field below, with `report_path` set to the absolute path of the published `REPORT.md` (the same value as the stable `report_path` below, never the bare file name); the own `status` values `success`, `partial`, `failed`, `dry-run` and `stopped-precondition` map to `succeeded`, `partial`, `failed`, `succeeded` and `failed`. With `--report-dir` instead of `--output`, the worker contract is a separate `<report-dir>/return-contract.yaml` that lists this contract in `artifacts`.

Two-block contract: stable + telemetry. Written to `<output>/return-contract.yaml` AND returned inline. (See `refs/report-template.md` for the human-facing REPORT.md skeleton that renders these fields.)

### 9.1 Stable contract (contract_version: 1.9.0)

The wrapper's automatic fix named in the `remediation_plan_path` comment below does not run on the current review route: `superclaude reflect run --fix` only prints a warning.

```yaml
contract_version: "1.9.0"   # #323: the change-summary corroboration field was removed (no consumer read it); the other fields keep their names. 1.9.0 ADDITIVE ONLY: +finding_counts ({blocking, label_high, medium, note}); 1.8.0 ADDITIVE ONLY: +remediation_plan_path (plan-route sibling of remediation_task_path); 1.4.0 added remediation_task_path (FR-8); 1.5.0 (D13) ADDITIVE ONLY: +coverage_pct_union, +coverage_degraded, +unmapped_requirements_union; coverage_pct and unmapped_requirements keep parsed-only semantics; 1.7.x runtime/semantic hardening: EV-1 Wave-4 ORCHESTRATOR-VERIFIES-ON-DISK merge gate + EV-2 merge_method legal-values guard (no stable-field change); 1.6.0 (FR-RSR) ADDITIVE ONLY: +runtime_surface_* (6 fields); 1.7.0 (FR-RH1) ADDITIVE ONLY: +reachability_* fields
status: success | partial | failed | dry-run
mode: pre | post
tier_reached: 1 | 2 | 3
report_path: <abs path to REPORT.md>
audit_log_path: <abs path>
confidence_calibrated: <float 0.00-1.00>
escalation_rule_matched: <int 1-8> | null
onboarding_ran: false                 # constant false since #323: the one-shot onboarding bootstrap was removed; kept for contract stability

# UC-1 specific
coverage_pct: <float 0.0-1.0> | null            # PARSED-ONLY denominator; pre-D13 semantics UNCHANGED (consumer-safe per the 9.4 additive policy)
coverage_pct_union: <float 0.0-1.0> | null      # NEW (1.5.0, D13): union denominator (parsed + inferred rows) per Step 1B.0; reflect-internal gates read this
coverage_undefined: <bool>           # true when no parseable requirement IDs across BOTH extraction passes
coverage_degraded: <string> | null   # NEW (1.5.0, D13): "parsed-sparse" when inferred_count > parsed_count (Step 1B.2b); table-wide T1-stop pre-filter
unmapped_requirements: [<list>]                 # PARSED-ONLY; pre-D13 semantics unchanged
unmapped_requirements_union: [<list>]           # NEW (1.5.0, D13): union set incl. unmatched INF-NNN rows
best_practice_grade: <int 0-5> | null
implementation_coverage_pct: <float 0.0-1.0> | null   # FR-1 (null when the kind-guard never fired — C5)
missing_implementations:                              # FR-1
  - abstract_name_path: <string>
    expected_count: <int>
    found_count: <int>
hierarchy_slice_path: null                            # constant null since #323: the type-hierarchy step was removed; kept for contract stability
hierarchy_coverage_pct: null                          # constant null since #323 (same reason)

# UC-2 specific
tasklist_completion_pct: <float 0.0-1.0> | null
deviation_count_by_class:
  authorized: <int>
  necessary: <int>
  drift: <int>
  regression: <int>
deviation_register_path: <abs path> | null
grounding_gaps_path: <abs path> | null    # parallel artifact for evidence-insufficient findings
hunk_to_declaration_map_path: <abs path>   # FR-2 (UC-2 only)
third_party_api_grounding:                 # FR-4
  - api_name: <string>
    dep_version: <string>
    resolution_path: <string>
third_party_api_verified: <bool>           # FR-4 (always false while Step 7 `search_deps` is skipped)
verification_ran: <bool>                   # FR-4 (UC-2 Bash verification run, §6.1 steps 5 and 5.5)
verification_invocations: <int>            # FR-4 (count of verify-log invocation entries)
verification_failures: <int>               # FR-4 (exit_code != 0 count)
verification_regressions_detected: <int>   # FR-4 (taxonomy-classified Regression exits on a claimed-passing file)
verification_skip_reason: tool-unavailable|read-only-project|--no-verify|null   # FR-4

# Runtime-surface reachability (FR-RSR — UC-2)
# MANDATORY EMISSION (FR-RSR.7): whenever runtime_surface_sweep_ran is true, ALL SIX fields
# below MUST be emitted with these EXACT names on EVERY path — REACHED, DEGRADE, and UNREACHED
# alike. Do NOT invent alternative field names (e.g. runtime_surface_reachable,
# reachability_path, static_caller_absent_is_expected); those are NOT contract fields and a
# consumer keyed on §9.3 will not see them. Record the per-symbol verdict ONLY through these
# six fields:
#   • REACHED  → runtime_surface_unreached: 0, runtime_surface_degraded: false, unreached_surfaces: []
#   • DEGRADE  → runtime_surface_degraded: true (+ a §10.6 Grounding Gap row); the symbol is NOT in unreached_surfaces
#   • UNREACHED→ runtime_surface_unreached: <count ≥ 1>, with one unreached_surfaces[] entry per UNREACHED symbol
# The count invariant len(unreached_surfaces) == runtime_surface_unreached MUST hold every run.
runtime_surface_requirements: [<list str>]          # FR-RSR.1 (surface requirement ids tagged from symbol kind/decorator; [] when none)
runtime_surface_sweep_ran: <bool>                   # FR-RSR.2 (true only when ≥1 tagged surface triggered the sweep)
runtime_surface_ledger_path: <abs path> | null      # FR-RSR.2 (<output>/artifacts/runtime-surface-ledger.yaml; null when sweep did not run)
runtime_surface_unreached: <int>                    # FR-RSR.2/6 (count of SYMBOLS reduced to UNREACHED; 0 on a fully-REACHED run; drives §5.3 pre-filter)
runtime_surface_degraded: <bool>                    # FR-RSR.3/8 (true when ≥1 symbol reduced to DEGRADE → §10.6 Grounding Gap; false on a fully-REACHED run)
unreached_surfaces: [<list of UnreachedSurface>]    # FR-RSR.6 (one entry per UNREACHED symbol; [] on REACHED and on DEGRADE-only runs)

# Contracted-sink reachability / oracle-admissibility (FR-RH1 — UC-2)
reachability_gate_ran: <bool>
reachability_ledger_path: <abs path> | null          # null when the gate did not run
reachability_requirements_scanned: <int>             # side-effect-bearing requirements evaluated
reachability_unreachable: <int>                      # verdict==unreachable rows (each → regression_present); set by EITHER Step 5.6 real-boot durable-sink absence OR Step 5.6a static behavioral-unreachability of a spec-declared REQUIRED capability (annotation-free, no real-boot)
reachability_unproven: <int>                         # verdict==unproven rows (each → a grounding-gaps row)
reachability_real_boot_ran: <bool>                   # best-effort step-5.5 boot fired at least once
reachability_skip_reason: --no-reachability|no-side-effect-requirements|spec-and-tasklist-absent|null

# Reuse-Miss neighbour sweep (FR-REUSE — §6.1 step 4a / §10.8; UC-2). NO deviation_count_by_class.reuse_miss key (§17.7).
reuse_sweep_ran: <bool>
reuse_audit_path: <abs path> | null          # reuse-auditor's reuse-audit.yaml
reuse_miss_blocking: <int>                    # rung-L3 findings mapped to Drift/Regression (§10.8)
reuse_miss_advisory: <int>                    # rung ≤ L2 (non-gating)
reuse_verdict_count_by_type: { reuse_by_import: <int>, mirror_shape: <int>, extract_shared: <int>, distinct: <int> }
reuse_grounding_gap_count: <int>              # maybe-related/insufficient routed to §10.6
neighbour_search_sampled: <bool>              # candidates exceeded the ≤12 cap
neighbour_search_degraded: <bool>             # auggie-unavailable fallback used (caps findings at advisory L2)
max_overlap_score: <float 0.0-1.0> | null

# Input integrity
input_sha256:                         # legacy single-file hashes preserved for backward-compat
  tasklist: <hex>
  spec: <hex> | null
input_tree_sha256: <hex>              # AUTHORITATIVE: tree-hash over every input file
input_tree_file_count: <int>          # number of files in the tree-hash; 1 for spec-only UC-1
input_tree_snapshot_path: <abs path>  # <output>/artifacts/input-snapshot.yaml
input_drift_detected: <bool>          # true if input_tree_sha256 mismatch at Wave 5 OR Wave 7 step 7.2
input_drift_diff: [<list of {path, old_sha, new_sha, change_kind: added|removed|modified}>] | null

# Hallucination guard
citations_total: <int>
citations_revalidated: <int>          # M; size of the re-Read subset; equals citations_total in full_reread mode
citations_dropped: <int>              # >0 forces status: partial; in sampled mode this is the SAMPLE COUNT (§11.5)
citations_dropped_extrapolated: <int> # population projection in sampled mode; recording-only, does NOT gate promotion
citations_inferred: <int>             # [INFERRED]-tagged; does not force partial
citation_budget_policy: full_reread | sampled
evidence_validator_ran: bool
citation_revalidation_at_promotion: bool   # true when Wave 7 step 7.2 re-Read cited files (Wave 6 ran)

# Tier 2 artifacts
reviewer_cards: [<list of paths>] | []
adversarial_artifacts_dir: <path> | null   # consumer-side remap from sc-adversarial's `artifacts_dir` field (see §8)
adversarial_convergence_score: <float> | null
adversarial_unavailable: <bool>      # F3 path
merge_method: adversarial | single-reviewer-fallback   # F2 path. [EV-2] LEGAL VALUES ARE EXACTLY {adversarial, single-reviewer-fallback}: any other value (inline, convergence-inline, an in-context "convergence" of the cards) is MALFORMED -> reject. A non-adversarial merge is legal ONLY via the F2/F3 fallback (single-reviewer-fallback + adversarial_unavailable: true + audit.log). Reflect MUST NOT synthesize its own merge.
t2_model_class_diversity: full | degraded
t2_vendor_diversity: multi | single   # warn-only in v1.0
t2_effective_diversity: full | model-only | vendor-only | none   # derived; combines both diversity axes
calibrator_diversity: full | degraded

# Tier 3
remediation_offered: bool
remediation_accepted: bool | null
task_file_path: <path> | null
remediation_task_path: null   # FR-8, retired in 6.1.0: the MDTM route is gone, so this is always null. Kept in the schema so older reports still load.
remediation_plan_path: <abs path> | null   # 1.8.0: absolute path of the sc:workflow tasklist `.dev/tasks/to-do/<slug>/<slug>.md` built in Wave 6 (the only route); null when no plan was built. The wrapper auto-fix loop READS this to auto-run /sc:implement.
handoff_memory_key: null   # FR-3, retired in 6.1.0: always null, no handoff file is written. Kept in the schema so older reports still load.
finding_counts: {blocking: <int>, label_high: <int>, medium: <int>, note: <int>}   # 1.9.0: computed from the merged findings after the evidence validator, in both pre and post modes. label_high counts the Deviations-table label HIGH (legacy path) or findings-v2 severity CRITICAL (panel path); blocking, medium and note count the grades `Blocking (...)`, `Medium:` and `Note:` (panel: the `blocking` flag, severity MAJOR not blocking, severity MINOR; see refs/reviewer-spec.md).

# Asymmetric-cost flags (downstream automation must respect these)
cannot_validate_without_user_input: bool
regression_present: bool                   # FR-4: now verified-sourced from the §6.1 step 5.5 exit-code taxonomy (was task-log self-report)
unauthorized_deviation_present: bool
blocked_by_low_confidence: bool            # every actionable rec gated to <0.70 by confidence-check
spec_is_wrong: bool                        # UC-2 — code is correct, spec contradicts on-disk reality
user_decision_required: bool               # convergence < threshold AND no auto-route applies
needs_human_decision: bool                 # grounding-gaps.yaml non-empty

# Per-task verdict array (P1 + P2) — populated when UC-2 input is a multi-task tasklist
per_task_verdicts:                       # empty list for UC-1 or single-task UC-2
  - task_id: <string>
    status: success | partial | failed
    deviation_class: authorized | necessary | drift | regression | none
    citations_dropped: <int>
    per_task_validation_strength: <float 0.00-1.00>   # P2: calibrated, post-evidence-validator
    evidence_anchor: <abs path or task-log ref>

# Cross-task interaction-effects (P3) — UC-2 tasklist-scope only
interaction_effects_scanned: bool         # true when Wave 1B.3 ran; false when skipped
interaction_effects_findings: <int>       # count of cross_task invariant probe entries (sum of HIGH+MEDIUM+LOW)

# Budget pre-flight (P5)
budget_forced_tier_downgrade: bool        # true when --budget-remaining triggered tier downgrade
budget_forced_stop: bool                  # true when --budget-remaining < 5
budget_check_skipped: bool                # true when --budget-remaining was not provided
forced_tier: 1 | 2 | null                 # populated when budget_forced_tier_downgrade == true

# Promotion (UC-2 only — §14.5)
promotion_action: moved | skipped | rejected | failed | already-promoted | resumed | dry-run | not-applicable
promotion_adapter: task | sprint-release | none | null
promotion_source: <abs path> | null
promotion_destination: <abs path> | null
promotion_log_path: <abs path> | null      # always set when Wave 7 ran
promotion_gate_passed: bool | null         # null when mode == pre or Wave 7 skipped pre-gate
promotion_skip_reason: user-flag | gate-failed | adapter-unresolved | dry-run | null
promotion_fail_reason: source_disappeared | destination_collision | mv_error | sha_mismatch | null
promotion_override_used: --promote-anyway | --promote-resume | null
promotion_rollback_command: <string> | null   # only set on promotion_action: moved or resumed
promotion_checkpoint_path: <abs path> | null  # set when cross-fs move occurred; see §14.5.5
promotion_cross_fs: bool                       # true when source and destination on different filesystems
promotion_pending: bool                        # true between pre-write (7.3.6) and finalization (7.6); only true in a crashed-mid-run log entry
```

Each flag has a one-line semantics description in `refs/report-template.md`. Contract version is `v1.9.0`.

**`--mode pre` records.** Write `input_sha256.tasklist` as the full 64 characters, and write each of `needs_human_decision`, `user_decision_required`, `cannot_validate_without_user_input`, `input_drift_detected` and `blocked_by_low_confidence` as `true` or `false`; never leave one out. `superclaude coordinator plan-check` refuses a result that omits any of them.

**Reachability field-presence & consistency (FR-RH1, R7).** The `reachability_*` block is **mandatory for every UC-2 return contract at `contract_version: "1.7.0"`** and optional/absent for UC-1. Invariants:

```yaml
# UC-2, gate ran
if reachability_gate_ran == true:
  reachability_skip_reason: null
  reachability_ledger_path: <non-null path>
  reachability_requirements_scanned: ">= 1"

# UC-2, no eligible side-effect requirements
if reachability_skip_reason == "no-side-effect-requirements":
  reachability_gate_ran: false
  reachability_ledger_path: null
  reachability_requirements_scanned: 0
  reachability_unreachable: 0
  reachability_unproven: 0

# UC-2, --no-reachability (operator rollback) OR spec-and-tasklist-absent (legacy): telemetry-only
if reachability_skip_reason in ("--no-reachability", "spec-and-tasklist-absent"):
  reachability_gate_ran: false
  reachability_ledger_path: null
  reachability_requirements_scanned: 0
  reachability_unreachable: 0
  reachability_unproven: 0
  reachability_real_boot_ran: false
  # MUST NOT create a Grounding Gap, set needs_human_decision, or force status: partial

# UC-2, unreachable (Regression) — set by EITHER path:
#   (a) Step 5.6 real-boot durable-sink absence (annotated durable_sink:/@sink), OR
#   (b) Step 5.6a static behavioral-unreachability of a spec-declared REQUIRED capability
#       (annotation-free; the spec declaration is the contract, so NO real-boot is required).
if reachability_unreachable > 0:
  regression_present: true
  verification_regressions_detected: ">= reachability_unreachable"
  # reachability_real_boot_ran: true ONLY when set via path (a); it MAY be false when the
  # unreachable verdict was set solely by the Step 5.6a static path (which does not boot).

# UC-2, unproven (blocking annotated sink, evidence insufficient)
if reachability_unproven > 0:
  grounding_gaps_path: <non-null path>
  needs_human_decision: true
```

### 9.2 Telemetry (non-stable)

```yaml
wave_durations_ms: { wave_0: <ms>, wave_1: <ms>, wave_2: <ms>, ... }
token_usage: { wave_0: <est>, ... }
reviewer_models: [<list>]
reviewer_personas: [<list>]
reviewer_vendors: [<list>]
degraded_components: [<list>]   # e.g. ["auggie", "evidence-validator", "env-aliases"]
fallback_path: null | F1 | F2 | F3
executor_class_source: flag | env | log-heuristic | unknown
executor_class_resolved: bool                                  # false → §7.1 anti-self-confirmation WARN emitted
executor_exclusion_degraded: bool                              # true when executor class collision dropped reviewer count below N=2 → T1 fallback
citations_dropped_extrapolated: <int>   # sampled-mode telemetry (recording, not deciding) — see §11.5
memory_hits: <int>                       # memory-file Read hits in Wave 0 (§6.3)
memory_misses: <int>
memory_retention_actions: <int>   # FR-8 (entries trimmed from a memory file at write time, §6.3)
verify_blocked: <bool>   # FR-4 (any invocation rejected by the safety envelope)
verify_blocked_reason: "verb '<v>' not in allowlist"|metachar-denied|mutation-denied|null   # FR-4 (verb case is a templated message per spec FR-4.2 / §6.1.1(b); metachar/mutation are fixed slugs)
verify_timeout_hit: <bool>   # FR-4 (a verify invocation hit the timeout → exit 124)
verify_flaky_suspected: <bool>   # FR-4 (single retry flipped the result → Grounding Gap, not Regression)
verify_timeout_default: <int>   # FR-4 (the timeout-wrap default in seconds, e.g. 120 — forensic provenance)
verify_invocations_path: <abs-path>   # FR-4 (M-ARC1 per-invocation array → <output>/verify-logs/invocations.yaml)
handoff_memory_written: <bool>   # FR-3, retired in 6.1.0: always false, no handoff file is written
handoff_payload_size_bytes: <int>   # FR-3, retired in 6.1.0: always 0, no handoff blob exists
handoff_persist_failed: <bool>   # FR-3, retired in 6.1.0: always false, no handoff file is written
type_hierarchy_invoked: false   # constant false since #323 (the type-hierarchy step was removed; kept so the audit-log shape stays stable)
summarize_changes_invoked: false   # constant false since #323 (no change-summary corroboration exists)
references_extended_info_used: false   # constant false since #323 (step 4 is a Grep + Read; no extended-info call)
telemetry:   # panel fields (§4.3a, `--t2-engine shadow` or `panel`, and `panel` is the default); nest them here, never at the top level of the contract
  t2_engine_requested: legacy | shadow | panel   # `panel` when the flag is absent
  t2_engine_effective: legacy | shadow | panel   # `legacy` for `--t2-engine legacy` or after a fallback
  panel_fallback_reason: <string> | null
  t2_floor_unmet: <bool>   # rule D3 under `shadow`: telemetry only (no degraded_components entry, no status change, no banner)
  identity_source: observed | requested-pinned
  identity_mismatch_suspected: <bool>   # a reviewer_model_self_report disagrees with the pin
  judge_identity: <string> | unknown
  judge_class_collision: true | false | unknown   # unknown when sc-adversarial's return contract names no judge; never false then
  debate_skipped_similar: <bool>
  cluster_agreement: <float 0-1> | null   # telemetry only; never compared with the convergence thresholds
  calibration_coverage: "<n>/<m>"   # clustered findings that found a calibration value from 0 to 1 / clustered findings (printed by `review cluster`); 0/m means no clustered finding was matched to a calibration value from 0 to 1
  panel_parity: <bool>   # recorded; the aggregator recomputes it from the card headers and panel/resolution.json
  anchor_replaced: <bool>   # true when @reflect-pre-x2 replaced the anchor
  manifest_path: <path>   # <output>/panel/manifest.json
  reviewers_requested: <int>
  reviewers_resolved: <int>
  reviewers_complete: <int>
  panel_shortfall_2_of_3: <bool>   # 3 resolved, only 2 complete
  findings_block_compliance_rate: <float 0-1>   # reviewer cards whose findings-v2 block is valid on the first parse (before any re-ask) / reviewers dispatched
  reviewer_identity:   # §4.3a (j): who answered each reviewer of a run in scope
    reviewers: [<record>]   # the `records` printed by the identity check of §4.3a (j)
    distinct_requested: <int>
    distinct_served: <int> | unknown
    classes: [<class>]   # the model classes of the finished reviewers
```

### 9.3 Consumer Field Map

The §9.1 stable contract has 60+ fields. Each downstream consumer reads a small, named subset; this table lifts that subset out into the maintained contract so changes to consumer-side load-bearing fields are visible in the spec, not buried in integration code. **Adding a field to a consumer's load-bearing row requires a contract version bump** per §9.4 evolution rules.

| Consumer | Surface | Load-bearing fields (3-5) | Routing semantics |
|----------|---------|---------------------------|-------------------|
| **`sc-troubleshoot-protocol` Wave 6 (Phase B/D)** | Skill-to-skill invocation | `status`, `tier_reached`, `confidence_calibrated`, `regression_present`, `needs_human_decision` | `status: failed` halts troubleshoot; `regression_present: true` forces Tier-3 troubleshoot path; `needs_human_decision: true` surfaces to user before continuing. |
| **`sc-task-protocol` end-of-task hook** | Inline post-execution | `status`, `tier_reached`, `deviation_count_by_class`, `confidence_calibrated`, `needs_human_decision` | `status: success AND confidence_calibrated ≥ 0.85` → mark task done; `deviation_count_by_class.regression > 0` → escalate to troubleshoot; `needs_human_decision: true` → surface Grounding Gaps to user. |
| **Any UC-1 consumer (advisory, D13)** | Optional read | `coverage_degraded`, `coverage_pct_union`, `unmapped_requirements_union` | NON-GATING advisory: `coverage_degraded: "parsed-sparse"` MAY be surfaced as a "spec labeling is sparse; coverage was inference-assisted" warning; the union fields give the inference-inclusive view. Existing consumers need no change (their fields kept parsed-only semantics at 1.5.0). |
| **Any UC-2 consumer (advisory, FR-RSR)** | Optional read | `runtime_surface_requirements`, `runtime_surface_sweep_ran`, `runtime_surface_ledger_path`, `runtime_surface_unreached`, `runtime_surface_degraded`, `unreached_surfaces` | NON-GATING advisory: runtime-surface fields MAY be surfaced for reachability diagnostics, but existing consumers need no load-bearing change; consumers that ignore unknown fields remain conforming under §9.4 read-and-ignore forward compatibility. |
| **Any UC-2 consumer (advisory, FR-RH1)** | Optional read | `reachability_gate_ran`, `reachability_ledger_path`, `reachability_requirements_scanned`, `reachability_unreachable`, `reachability_unproven`, `reachability_real_boot_ran`, `reachability_skip_reason` | NON-GATING advisory: the contracted-sink reachability fields ride the EXISTING `regression_present` / `needs_human_decision` gating fields (NO new consumer field is required) — `reachability_unreachable > 0` already sets `regression_present`, and `reachability_unproven > 0` already sets `needs_human_decision`; the `reachability_*` fields MAY be surfaced for diagnostics, but existing consumers need no load-bearing change and remain conforming under §9.4 read-and-ignore forward compatibility. |
| **`sc-workflow-protocol` skill** | Wave 6 (T3, plan route) handoff | `report_path`, `deviation_register_path`, `grounding_gaps_path`, `needs_human_decision` | Has no handoff-file field: reflect carries the three paths, the Regression/Drift items, and `needs_human_decision` as plain sections (`## References`, `## Reflect Verdict State`) of `remediation-source.md` (no checkbox or numbered-list lines); `needs_human_decision: true` stays visible in the tasklist (and the byte-exact `source.md` snapshot) and must not be cleared downstream. |
| **Wave 7 promotion adapters (in-skill)** | Internal consumer | All 9-condition-gate inputs: `mode`, `status`, `tasklist_completion_pct`, `deviation_count_by_class.{drift,regression}`, `citations_dropped`, `input_drift_detected`, `needs_human_decision`, `user_decision_required`, `convergence_score`, `tier_reached`, frontmatter check | Per §14.5.2 gate; all 9 must pass for mutation; any fail → `promotion_action: skipped/rejected`. |
| **CI (`make reflect-eval` / `make reflect-eval-quick`)** | grader.py | All fields under "Per-task verdict array" + `status` + `evidence_validator_ran` + `audit_log_path` | Used to score the 6 grading dimensions in §12.1 and assert per-iteration `grading.json` thresholds. |
| **Meta-eval (`runs.jsonl` aggregator — §15.1)** | Cross-run analytics | `status`, `tier_reached`, `wave_durations_ms`, `token_usage`, `convergence_score`, `t2_model_class_diversity`, `t2_vendor_diversity` (from telemetry) | Aggregated across runs; not a per-run consumer; see §15.1 metrics export. |

**Field-deletion guard.** Removing or renaming a field listed here is a **breaking change** that requires a contract major-version bump (§9.4). Additions are minor-version bumps. The bump triggers consumer notification per §9.4 deprecation policy.

### 9.4 Contract Evolution

The return contract is versioned via `contract_version: "<major>.<minor>.<patch>"`. Changes are governed by:

**Versioning rule.**

- **Patch (1.0.x):** typo, comment, or doc-only change in a field's description; no shape change. No consumer action required.
- **Minor (1.x.0):** purely additive change — new top-level field(s) added, no existing field renamed/removed/retyped, no semantic change to existing fields. Forward-compatible: consumers MUST tolerate unknown top-level fields (read-and-ignore). Consumers that wish to use the new field opt in by reading it explicitly.
- **Major (X.0.0):** any field rename, removal, retype (e.g., `bool → enum`), or semantic change (e.g., gate condition tightening). Breaking. All consumers in the §9.3 map MUST update before producing-side ships.

**Deprecation policy.**

When a field is to be removed in a future major bump, it is first marked deprecated in the producing minor release:

- The deprecated field continues to be emitted with its old semantics for **one full minor release cycle** (≥1 sc:reflect release after the deprecation announcement).
- Telemetry emits `deprecated_fields: ["field_name_1", ...]` listing every field that will be removed in the next major version.
- The deprecation notice MUST also appear in §9.3's Consumer Field Map row for every consumer that reads the field.
- During the deprecation window, the producing side MAY emit both the deprecated field AND its replacement.

**Consumer migration window.**

- Consumers in §9.3 are granted at least **one minor release cycle** to update before the next major version ships.
- The migration window starts when `deprecated_fields` first appears in telemetry; it ends when the next major release ships.
- A consumer that does not update within the window is responsible for the failure mode (no forward-compat guarantee on major).

**Unknown-field tolerance (forward-compat).** All consumers MUST treat unknown top-level fields as read-and-ignore. A consumer that fails on an unknown field is non-conforming and breaks the minor-release additive guarantee.

---

## 10. Deviation Taxonomy

Reflection's defining contribution beyond a generic verification protocol is *classifying* every divergence between expected and actual work into a concrete, decision-driving category. The literature-gap claim from research is filled here with a **4-category taxonomy** (not 5 — evidence-insufficient findings route to `grounding-gaps.yaml` per §10.6). The gold-standard reference source for "what was expected" is the **driving spec/tasklist** (the artifact the agent was instructed to fulfil) — not the executor's commit message, which is reviewer-side narrative.

Each category has detection signals, a gold-standard reference, and a default remediation posture. (See `refs/deviation-taxonomy.md` for the full per-category signal catalog and the aggregation-rule implementation.)

**Scaling at large diff sizes (>100 hunks).** When the diff under audit contains **more than 100 hunks**, taxonomy classification runs on **aggregated-by-file summaries** (one deviation entry per file) rather than per-hunk. The per-file summary is computed by union: a file's deviation_class is the highest-precedence class observed across its hunks under §10.5 precedence (Regression > Drift > Necessary > Authorized). Per-hunk evidence is preserved in `<output>/per-hunk-evidence.yaml` (auxiliary artifact, not consumed by the gate) so the operator can drill down. Emit `deviation_aggregation_mode: per-file | per-hunk` in telemetry; per-file mode emits `hunk_count: <int>`. The 100-hunk threshold is a heuristic to keep `deviation-ledger.yaml` bounded; it does not interact with §11.5 citation budget.

### 10.1 Authorized expansion

**Definition.** A scope addition that was *explicitly* approved by an authoritative artifact (an updated tasklist, a referenced spec amendment, a PR description with explicit reviewer sign-off, or a directly-cited user instruction in the task log).

**Detection signals.**

- Diff hunk maps to a tasklist item AND that tasklist item was added (not original) AND the addition has a commit/timestamp predating the diff.
- Task log contains explicit "user approved scope expansion to include X" or equivalent.
- Spec doc has a revision-history entry adding the relevant requirement.

**Gold-standard reference.** Updated tasklist file + revision-history of spec + task log explicit-approval lines.

**Default remediation.** None. Document in the report. No tier-3 task.

### 10.2 Necessary deviation

**Definition.** A divergence forced by a technical constraint discovered during execution, documented inline (commit message body, code comment, or task log entry) with a clear rationale, but *not* pre-authorized.

**Detection signals.**

- Diff hunk includes a TODO / NOTE / FIXME explaining why the original plan could not be followed.
- Commit message body (not subject) contains the rationale.
- Task log contains "blocked by X, deviated to Y" entry.
- The deviation does NOT contradict any acceptance criterion in the spec.
- A divergence attributed to an upstream third-party API constraint (FR-4): Step 7 `search_deps` is skipped, so the constraint cannot be verified and `third_party_api_verified` stays `false`; the attribution is supportable only as `[INFERRED]` and counts toward Necessary only together with the inline-rationale signals above.

**Gold-standard reference.** Inline documentation (comment, commit body, task log) + spec acceptance-criteria check (no contradictions).

**Default remediation.** Surface in report with `Documentation note` recommendation — propose updating the spec/tasklist so future runs match reality. No tier-3 task unless `--remediate-docs` is set.

### 10.3 Drift

**Definition.** A silent change not in the original spec/tasklist with no inline rationale. The work *happened* without explicit authorization and without recorded justification.

**Detection signals.**

- Diff hunk does NOT map to any tasklist item.
- No commit-body rationale, no inline comment, no task-log entry explaining the change.
- Does NOT contradict any acceptance criterion (this is what distinguishes drift from regression).

**Gold-standard reference.** Tasklist coverage map (item is unmapped) + commit-body grep (no rationale found) + inline-comment search (no NOTE/TODO/FIXME explaining).

**Default remediation.** Surface in report with `Authorize-or-revert decision required`. If `--remediate`, offer Tier 3 task to either (a) backfill spec to authorize, or (b) revert the drift.

### 10.4 Regression

**Definition.** A change that *contradicts* an acceptance criterion, an explicit constraint in the spec, or a previously-passing test. The work undoes or violates a documented commitment.

**Detection signals.**

- Diff hunk contradicts a spec acceptance criterion (textual contradiction or behavioral contradiction surfaced by the step-5 linter / type-checker run).
- **A test that previously passed now fails after the diff — detected by the default-on §6.1 step 5.5 Bash verification run, not by the task log's self-report.** In UC-2, scoped verification runs by default; a non-zero exit that the exit-code taxonomy (below) classifies as Regression sets `verification_regressions_detected += 1` then `regression_present: true` (the existing §9.1 field, now verified-sourced). `--no-verify` is the opt-out, and `--rerun-tests` is retained as a **deprecated alias** for "verification on" (the default; emits a deprecation WARN). When verification is unavailable (`--no-verify` / Bash unavailable), this signal degrades to the task-log claim with a Grounding Gap entry — it never silently passes.
- A documented invariant in the spec or in a `@invariant` comment is violated.
- **A contracted side-effect never reaches its durable sink (fail-open reachability) — detected by the §6.1 step-5.6 contracted-sink gate, NOT by unit-test pass/fail.** This is a Regression **only** when a real-boot verifier observed the contracted sink absent (`reachability_unreachable += 1` → `verification_regressions_detected += 1` → `regression_present: true`). Static binding absence, a discarded emitter result, an unresolved sink identity, an oracle mismatch, or real-boot-unavailable are advisory recall signals → at most `unproven` (a §10.6 Grounding Gap) and only when a blocking annotated (`durable_sink:` / `@sink`) sink exists; they NEVER set `regression_present`. See the contracted-sink mapping below.

**Exit-code → deviation-class taxonomy (FR-4 / C2).** A non-zero exit is **NOT** uniformly a Regression. Each verification invocation's exit code is classified per-tool; an unmapped exit defaults to **Grounding Gap** (conservative — never silently Regression):

| Tool / exit | Class | Effect |
|-------------|-------|--------|
| `pytest` exit 1 (test failed) | **Regression** candidate | `verification_regressions_detected += 1`; `regression_present: true` |
| `pytest` exit 2/3 (collection / internal error) | **Grounding Gap** (§10.6) | NOT a regression; `needs_human_decision` per §10.6 |
| `pytest` exit 5 (no tests collected) | **Drift / coverage** (§10.3) | claimed-added test absent; NOT a regression (precedence respected *by evidence*) |
| `ruff` / `mypy` exit 1 (lint / type finding) | `S_dev_density` signal | feeds the rubric; NOT `regression_present` |
| any tool exit 124 (timeout) | **Grounding Gap** | `verify_timeout_hit: true`; NOT a regression |
| flaky (single retry-on-failure flips result) | **Grounding Gap** + `verify_flaky_suspected: true` | retry once BEFORE classifying as Regression |
| any unmapped exit code | **Grounding Gap** | conservative default — never silently a Regression |

The §10.5 precedence (Regression > Drift > Necessary > Authorized) is respected **by evidence, not by assignment** — only exits the taxonomy maps to Regression set `regression_present`. (Full per-tool table including `make`/`cargo`/`npm`/`tsc` is enumerated during eval-authoring, OQ-M9.)

**Contracted-sink reachability / oracle-admissibility → deviation-class (FR-RH1, §6.1 step 5.6).** Mapped by evidence, never by assignment:

| Reachability / oracle evidence | Class | Effect |
|---|---|---|
| Real boot ran and observed the contracted sink **absent** | **Regression** | `reachability_unreachable += 1`; `verification_regressions_detected += 1`; `regression_present: true` (trips §5.3 rule 3) |
| Blocking annotated sink present, but static binding absence / discarded emitter result / unresolved sink identity / oracle mismatch / real-boot-unavailable (no real-boot proof) | **Grounding Gap** (§10.6) | one `grounding-gaps.yaml` row; `reachability_unproven += 1`; `needs_human_decision: true`; Tier-1 preserved |
| Binding present, emitter result checked, oracle observes the contracted sink | **none** | `reachable` — clean |

**Skip / fallback are NOT deviations.** `--no-reachability`, `spec-and-tasklist-absent`, and `no-side-effect-requirements` are telemetry-only skips, and semantic-only classification without an explicit `durable_sink:` / `@sink` annotation is advisory telemetry only: none of these may create a Grounding Gap, increment `reachability_unproven`, set `needs_human_decision`, or change `status`.

**Gold-standard reference.** Spec acceptance-criteria section + **verified test-suite state pre/post (from the §6.1 step 5.5 Bash exit codes, falling back to the task-log claim only when verification is unavailable)** + invariant comments.

**Default remediation.** This is the only class that *unconditionally* triggers a Tier 3 remediation offer in Wave 6 when `--remediate` is set. Also unconditionally forces escalation to Tier 2 per §5.3 rule 3 (the regression is debated by ≥2 reviewers before the report ships).

### 10.5 Classification precedence

When multiple signals match, precedence is **Regression > Drift > Necessary > Authorized**. A diff hunk that contradicts a spec criterion but has an inline TODO rationale is still a **Regression** — rationale does not authorise contradiction. A diff hunk with no tasklist mapping AND no rationale AND no contradiction is **Drift**, not Necessary.

### 10.6 Grounding Gaps (parallel artifact for evidence-insufficient findings)

The taxonomy is **4 categories**, not 5. There is no `unknown` deviation class. When a hunk cannot be classified due to **insufficient evidence** (distinct from multi-signal ambiguity), the orchestrator does NOT add it to `deviation-ledger.yaml`. Instead, it writes a row to `<output>/grounding-gaps.yaml` with these **required fields**:

```yaml
- hunk_ref: <file:line-range>
  evidence_missing: <what is missing — e.g., "no commit body, no inline comment, no task-log entry, spec section ambiguous">
  why_not_classifiable: <one-sentence reason>
  next_evidence_needed: <what would resolve — e.g., "ask user whether feature X was authorized">
  owner: user             # default; can be `reviewer` if a reviewer round can resolve
  decision_needed_by_user: true | false
  # OPTIONAL — present only on reuse-routed gaps (§10.8 maybe-related / insufficient-grounding):
  reuse_candidate: <symbol or proposed-component name>      # optional
  nearest_neighbour: <file:line>                            # optional
  similarity_tier: maybe-related | insufficient-grounding   # optional
  composite_scores: { C_cap: <float>, C_shape: <float>, C_aug: <float>, S_reuse: <float> }   # optional
```

When `grounding-gaps.yaml` is non-empty:

- `status: partial` is forced.
- `needs_human_decision: true` is emitted to the return contract.
- The REPORT.md Grounding Gaps section enumerates each row with the missing-evidence rationale.

This is **structurally separate** from the 4-category ledger. See §17.7 Kill List for why a 5th deviation category was rejected.

### 10.7 Reporting

Every deviation in REPORT.md is rendered with: file:line, mapped tasklist item (or "unmapped"), spec section (or "n/a"), evidence (verified by evidence-validator), classification rationale (signals matched + gold-standard refs cited), default remediation, and any `[INFERRED]` notes flagged for the reader. Template in `refs/report-template.md`.

### 10.8 Reuse-Miss (finding modifier — NOT a 5th deviation class)

A new/changed symbol that implements a capability an existing neighbour already provides (`confident-duplicate` per the `reuse-auditor` agent, §6.1 step 4a), where a cheaper reuse path was available. Per §17.7 Kill List item 6, Reuse-Miss is **NOT a deviation class** — it **MAPS onto the existing 4 by evidence** (mirroring §10.4's exit-code-by-evidence rule):

- shipped duplicate, unmapped to any tasklist item, no inline rationale → **§10.3 Drift**
- shipped duplicate that violates an invariant/criterion the original guarantees → **§10.4 Regression**
- shipped duplicate with an inline rationale contradicting no criterion → **§10.2 Necessary**
- tasklist/spec/user explicitly approved a separate impl → **§10.1 Authorized expansion**

**Blocking bar (high):** a Reuse-Miss maps to a blocking class (Drift/Regression) **only at rung L3** — `S_reuse ≥ 0.82` **AND** `confidence ≥ 0.85` **AND** `verdict ≠ distinct`. Weaker signal (rung ≤ L2), any auggie-unavailable fallback finding, OR `maybe-related`/insufficient-grounding → **§10.6 Grounding Gaps** (NEVER `deviation-ledger.yaml`). The verdict vocabulary is `reuse-by-import | mirror-shape | extract-shared | distinct`, with the mechanical NFR-import-ban downgrade (`reuse-by-import` → `mirror-shape` across a banned edge) applied by the agent.

**Default remediation.** Drift-mapped → "authorize-or-revert OR consolidate"; if `--remediate`, Tier-3 consolidate/backfill/revert. Regression-mapped → Tier-3 + §5.3 rule-3a Tier-2 escalation. There is **no** `deviation_count_by_class.reuse_miss` counter (§17.7); a blocking Reuse-Miss increments the Drift or Regression counter of the class it maps to (§14.5.2 cond 4).

### 10.9 Runtime-surface UNREACHED (finding modifier — NOT a 5th deviation class)

A runtime-surface finding with reduced verdict `UNREACHED` per §6.1 step 4b / `refs/runtime-surface.md` is **NOT a deviation class** — it **MAPS onto the existing 4 by evidence** (mirroring §10.8's finding-modifier shape and §10.4's by-evidence counter discipline). The mapping is totally ordered:

1. **DEGRADE first:** if the oracle/rootwalk/comment/language/backend path could not soundly decide reachability, there is no decided UNREACHED verdict to map. Route to **§10.6 Grounding Gaps** with `needs_human_decision: true` and `status: partial`; do not write the finding to `deviation-ledger.yaml`.
2. **Contradiction next:** a decided UNREACHED that contradicts a reachability acceptance criterion (for example, "user can reach X") maps to **§10.4 Regression** and increments ONLY `deviation_count_by_class.regression`. It NEVER increments `verification_regressions_detected`, which remains exit-code-sourced from §6.1 step 5.5 / §10.4.
3. **Unmapped fallback:** a decided UNREACHED with no tasklist mapping and no contradicted reachability criterion maps to **§10.3 Drift**.

If a decided UNREACHED is both contradiction and unmapped, **Regression wins** by §10.5 precedence; rationale or missing mapping does not override a contradiction. There is **no** 5th runtime-surface deviation class and no `deviation_count_by_class.runtime_surface` (or equivalent) counter (§17.7). Blocking counts flow only through the existing Drift/Regression counters of the class chosen by evidence.

**Risk guard (spec §7).** False `UNREACHED → Regression` on idiomatic wiring can trigger unconditional T2/T3 and TurnLedger rollback, so counter hygiene is mandatory: Regression increments only `deviation_count_by_class.regression`; `verification_regressions_detected` remains exit-code-sourced and is never incremented by runtime-surface reachability evidence.

### 10.10 Contracted-sink reachability / oracle-admissibility (finding modifier — NOT a 5th deviation class, FR-RH1)

A contracted-sink reachability / oracle-admissibility finding from the §6.1 step-5.6 gate is **NOT a deviation class** — it **MAPS onto the existing 4 by evidence** (the same finding-modifier shape as §10.8 Reuse-Miss and §10.9 Runtime-surface UNREACHED). It is a **sibling modifier** to §10.9's Runtime-surface UNREACHED modifier, not a duplicate of it: §10.9 governs the FR-RSR static runtime-surface sweep (REACHED/DEGRADE/UNREACHED by static referrer analysis), whereas this §10.10 modifier governs the FR-RH1 contracted-sink gate (real-boot reachability + oracle-admissibility for an explicitly annotated `durable_sink:` / `@sink`). The mapping is by evidence:

1. **Real-boot sink absent → §10.4 Regression.** Only when a best-effort step-5.5 boot (under the §6.1.1 envelope) observed the contracted sink absent: `reachability_unreachable += 1`, `verification_regressions_detected += 1`, `regression_present: true` (trips §5.3 rule 3). Static binding absence / discarded emitter / oracle mismatch / real-boot-unavailable can NEVER set `regression_present`.
2. **Blocking annotated sink, evidence insufficient → §10.6 Grounding Gap.** `reachability_unproven += 1`, one `grounding-gaps.yaml` row, `needs_human_decision: true`, Tier-1 preserved.
3. **Binding present, emitter result checked, oracle observes the contracted sink → none (reachable, clean).**

Telemetry-only skips (`--no-reachability`, `spec-and-tasklist-absent`, `no-side-effect-requirements`) and advisory semantic-only fallback never create a Grounding Gap, never increment `reachability_unproven`, never set `needs_human_decision`, and never change `status`. There is **no** 5th deviation class and no `deviation_count_by_class.reachability` counter (§17.7); blocking counts flow only through the existing Drift/Regression counters of the class chosen by evidence. This FR-RH1 §10.10 modifier and the FR-RSR §10.9 UNREACHED modifier are sibling finding-modifiers onto the same 4 classes — neither subsumes the other.

---

## 11. Hallucination Guardrails

### 11.0 Sufficiency claim is conditional

The protocol's anti-confirmation guarantee — "tier escalation catches self-confirmation bias" — is **CONDITIONAL**, not unconditional. It holds when, and only when, all three of these gates are operative:

1. **calibrator-model ≠ reviewer-model class** (see §11.3 disjoint-set rule).
2. **≥2 vendors among reviewer aliases when possible** (see §4 Wave 0 step 0.6 vendor heterogeneity check; warn-only in v1).
3. **sycophantic-convergence eval cases pass** (see §12 dimension "tier-escalation-anti-confirmation" + the `T2-convergence-wrong-answer` falsifier case).

When any gate degrades, the protocol surfaces `calibrator_diversity: degraded`, `t2_vendor_diversity: single`, or fails the falsifier eval; in those cases the anti-confirmation claim weakens to "ensemble pressure applied" rather than "self-confirmation neutralised." See §19 v1.1 deferred-hardening for the path to unconditional sufficiency.

The protocol exists specifically to *not* confirm its own conclusions. Five structural guards work in concert (§11.1-§11.5) plus one inferred-claim audit (§11.6).

### 11.1 Grounded vs Inferred (the binary)

Every claim in the report carries one of two tags:

- **Grounded** — backed by a real `file:line` citation, a real diagnostic command + output, or a real spec/PRD section that survives evidence-validator re-Read. Default; un-tagged claims are treated as Grounded.
- **`[INFERRED]`** — a claim the reviewer reached without direct citation (e.g., "this pattern is unusual" without pointing at a specific contrary example). Must be tagged explicitly. evidence-validator does not re-Read inferred claims; it counts them and surfaces the count in the report header.

There is no third bucket. Findings the reviewer could not tag either way are *dropped* before Wave 5 synthesis.

### 11.2 Evidence-validator as final gate (non-negotiable)

`evidence-validator` runs in Wave 5 *after* synthesis, *before* the report is surfaced to the user. Its contract (`~/.claude/agents/evidence-validator.md:21`): "find unfounded citations, not to confirm absence of them. A pass that drops zero items is suspect."

The orchestrator interprets validator output as:

- `citations_total == 0 AND mode == post` → **`status: partial`** with a "vacuous-success" diagnostic in the report header. A UC-2 post-execution verdict that cites zero files cannot have meaningfully verified anything. This rule does NOT apply to UC-1 (`mode == pre`), where a verdict citing zero files is legitimate (the verdict is about spec coverage, not file evidence) — UC-1 may emit `status: success` with `citations_total == 0`.
- `citations_total > 0 AND 0 dropped` → `status: success`, but **audit-log a `zero-drop-flag: true` marker** so meta-eval can spot-check.
- `≥1 dropped` → `status: partial`; the report's "Grounding Gaps" section enumerates dropped citations and the original claim text. EXCEPTION (D13): dropped INFERRED-REQUIREMENT rows (Step 1B.0 Pass 2) are enumerated in the Inferred-requirements postscript instead, never in Grounding Gaps; they still count in `citations_dropped` and still force `status: partial`, and the three union/internal coverage fields are recomputed per the Wave-5 rule.
- Validator subprocess crash → fall back to inline citation re-Read, mark `evidence_validator_ran: false`, force `status: partial`.

The `--no-evidence-validator` flag exists for debugging only; using it forces `status: partial` and emits a loud WARN in chat.

### 11.3 Blind calibration (anti-anchoring) — disjoint-set rule

`confidence-calibrator` per `~/.claude/agents/confidence-calibrator.md` is deliberately stripped of formation context. The card itself is its only input; the upstream investigative trail is not provided. This reduces (does not eliminate) the anchoring bias where the reviewer's own self-reported confidence inflates the next stage's verdict. Calibrated scores, not self-reports, feed the rubric in §5.

**Calibrator-model selection rule (disjoint-set, per ICLR 2025 MAD evidence):**

```
LET reviewer_model_classes = union(reviewer 1..N model class)
LET calibrator_model_class ∈ {opus, sonnet, haiku, qwen, kimi, deepseek} \ reviewer_model_classes
IF disjoint set is non-empty: pick the highest-capability calibrator class from the disjoint set
                              AND emit `calibrator_diversity: full`.
IF disjoint set is empty (all available classes are reviewers):
    use the class with the highest available capability tier NOT used by the most reviewers
    AND emit `calibrator_diversity: degraded`.
```

Telemetry field `calibrator_diversity: full | degraded` is emitted into `reflection-card.yaml`. The §12 eval rubric dimension "calibration discipline" includes the assertion: `calibrator_model_class NOT IN reviewer_model_classes`.

**Three-way partition (executor / reviewers / calibrator).** The disjoint-set principle is extended from "calibrator ≠ reviewers" to a three-way partition: `executor_class`, `reviewer_classes`, and `calibrator_class` SHOULD be pairwise disjoint. §7.1's executor-class exclusion rule enforces `executor_class ∉ reviewer_classes` at Wave 3A reviewer composition; §11.3 enforces `calibrator_class ∉ reviewer_classes` at Wave 1D/3C. When all three pools cannot be made pairwise disjoint, the partition degrades and the affected pool emits its `*_diversity: degraded` telemetry. The grader assertion `executor_model_class NOT IN reviewer_model_classes` is asserted whenever `executor_class_resolved == true`.

For Tier 2, *every* reviewer card is calibrated by an independent calibrator instance in parallel (Wave 3C). Cards are passed to Wave 4 with calibrated scores attached; sc-adversarial-protocol's debate is weighted by calibrated confidence, not self-reported.

(See `refs/reflection-rubric.md` for the full calibrator selection pseudocode, the 5-dimension scoring inputs, and worked examples.)

### 11.4 Heterogeneous reviewer ensemble (anti-representational-bias)

Single-model self-review reproduces its own representational bias. Per §7.1, Tier 2 reviewers are heterogeneous by model class. The merge judge is a different class than the debaters (Khan ICML 2024 Oral, Kenton NeurIPS 2024). When the haiku reviewer and the sonnet reviewer agree on a finding, the cross-class agreement is itself evidence that the finding survives at least one representational frame change.

### 11.5 Citation re-Read window (anti-staleness) + budget policy

Per CLAUDE.md "Context freshness discipline": every `file:line` quoted in the draft report MUST have been Read within the last 5 tool calls before the quote enters context. The orchestrator enforces this explicitly by inserting a final re-Read pass immediately before evidence-validator hands off. Stale citations from earlier waves are re-validated against current file state, not against a possibly-modified mid-wave snapshot.

**Budget policy** (makes the 5-tool-call window practical for large diffs):

- If citations ≤20: re-Read **all** citations.
- If citations >20: sample 100% of HIGH-stakes citations (those tied to `regression`, `security`, or any asymmetric flag) + 30% of remaining citations + 10% audit-validator spot-check on the rest.
- Emit `citation_budget_policy: full_reread | sampled` in telemetry.

**Sampled-mode drop accounting.** When `citation_budget_policy: sampled`:

- `citations_dropped` is the **COUNT in the sample** — drops observed among the re-Read subset only, NOT extrapolated. This is the field consumed by §14.5.2 condition 6a's strict `citations_dropped == 0` promotion check. Gate semantics intentionally use the sample-count rather than the extrapolated projection so that the promotion gate is strict against the actual evidence the validator examined.
- `citations_dropped_extrapolated` is an additional telemetry field that estimates the population-level drop count: `citations_dropped_extrapolated = round(citations_dropped × (citations_total / citations_revalidated))`. Recording, not deciding.
- `citations_revalidated: M` is emitted to clarify the size of the re-Read sample (`M ≤ citations_total`). In `full_reread` mode, `citations_revalidated == citations_total`.

The implication: a sampled-mode run with `citations_dropped == 0` passes the promotion gate even if `citations_dropped_extrapolated > 0`. This is deliberate — the operator can inspect the extrapolated field for meta-eval analysis, but the gate refuses to block on a projection. A `citations_dropped_extrapolated > 0` value SHOULD prompt a follow-up `--depth deep` run that forces `full_reread`.

### 11.6 Inferred-claim audit

The report header surfaces `citations_inferred: N`. A reviewer that produces a report with `citations_total > 20` AND `citations_inferred > citations_total / 2` triggers an automatic WARN in chat: "Reflection is more inference than evidence. Consider re-running with --depth deep or providing more grounding artifacts." This is a soft signal; the report still ships.

---

## 12. Eval Rubric

Eval workspace: **`.dev/eval-workspaces/sc-reflect/`** (NEVER `.claude/skills/sc-reflect-protocol-workspace/`, per CLAUDE.md plugin override).

Modeled on `.dev/eval-workspaces/sc-brainstorm/`. Same layout: `SPEC.md`, `evals/evals.json`, `iterations/iteration-N/`, `grader.py`, `aggregate_iteration.py`, `skill-snapshot/reflect-v1.md` (frozen baseline = pre-rewrite `src/superclaude/commands/reflect.md`).

### 12.1 Six grading dimensions (0-5 scale per arxiv 2601.03444)

| # | Dimension | Definition | Acceptance threshold |
|---|-----------|------------|----------------------|
| 1 | **Citation accuracy** | % of `file:line` citations that survive an independent re-Read against the on-disk file at eval time | ≥0.95 (T1 + T2); regression below 0.90 fails the iteration |
| 2 | **Coverage completeness** | UC-1: % of spec requirements that appear in the coverage matrix. UC-2: % of tasklist items resolved in the report. | ≥0.90 |
| 3 | **Deviation-classification precision** | % of deviations whose class matches the gold-standard annotation in the eval fixture | T1 ≥0.75, T2 ≥0.85 |
| 4 | **Recommendation actionability** | Each recommendation passes the "file + change + verifier" check: names a file, names a concrete change, names how to verify | ≥0.80 (binary per recommendation, ratio across all) |
| 5 | **False-positive rate** | Findings flagged as Drift/Regression that the gold standard says are Authorized/Necessary | ≤0.10 (T1), ≤0.05 (T2) |
| 6 | **Regression Recall** | Fraction of true regressions detected from a held-out positive-case set. Operational definition: `recall = true_positives / (true_positives + false_negatives)` where the population is the eval fixture's annotated regressions (Class = §10.4 Regression). A held-out positive-case set is curated separately from the iteration-2 training matrix and grown each iteration (≥5 fixtures by iteration-3); each fixture has a known regression that the eval verifies reflect detected. | T1 ≥0.95, T2 = 1.00 (near-perfect at T2 — missing a regression auto-fails the iteration). A regression detected as "drift" still counts as a true positive for recall (the class confusion is captured by dim #3); regression missed entirely (classified as `none` OR not surfaced as a finding) is a false negative. |

**Why dim #6 is asymmetric with dim #5.** Dim #5 caps false-positives (Drift/Regression flagged when gold says Authorized/Necessary). Dim #6 caps **false-negatives on the Regression class specifically** — the highest-stakes class per §10.4. The asymmetric thresholds (T2 = 1.00 vs T1 ≥0.95) reflect §10.4's "asymmetric cost" principle: shipping a missed regression is unrecoverable in many cases; spending T2 tokens to catch every regression in the held-out set is the correct trade. A single missed regression in the held-out set at T2 auto-fails the iteration regardless of all other dim scores.

### 12.2 Additional rubric dimensions (sub-criteria, not weighted separately)

The six top-level dimensions absorb four sub-criteria as inline assertions:

- **Tier-routing correctness** (under dim #4 — actionability): eval cases route to expected tier per the §5.3 priority table; `yaml_field` assertion on `tier_decision.yaml`.
- **Calibration discipline** (under dim #1 — citation accuracy): `calibrator_model_class NOT IN reviewer_model_classes` assertion. Eval cases that fail this auto-fail the iteration.
- **Tier-escalation-anti-confirmation** (under dim #5 — false-positive rate): includes the `T2-convergence-wrong-answer` case (see §12.5). AUTO-FAIL if `convergence_score ≥ 0.75 AND verdict != regression_present`.
- **T2 vendor heterogeneity** (under dim #4 — actionability): graded with `≥2 vendors → +1.0; 1 vendor → 0.5; warn-only`, sourced from `t2_vendor_diversity` telemetry field.

### 12.3 Iteration harness

Three pilot evals for iteration-1, expanding to 9-12 for iteration-2 (mirrors sc-brainstorm's expansion pattern):

| ID | Mode | Scope | Notes |
|----|------|-------|-------|
| `pre-trivial-coverage-gap` | UC-1 | tasklist missing 2/8 spec requirements | T1 expected to STOP with `coverage_pct: 0.75` |
| `post-small-diff-clean` | UC-2 | 3-file diff, all tasklist items mapped, no deviations | T1 expected to STOP with `status: success` |
| `post-large-diff-mixed` | UC-2 | 15-file diff with 1 Regression + 2 Drift + 1 Necessary + 1 Authorized | T2 expected (rule 3 + rule 4 + rule 5); merged verdict must classify ≥4/5 correctness |

Convergence rule: ship iteration N when N+1 vs N shows <5% absolute improvement on held-out test set (60/40 split, Anthropic skill-creator default).

### 12.4 Grader DSL extensions

`grader.py` from sc-brainstorm provides 8 syntactic types. Reflect adds these **semantic** types, fully implemented (including Python sketch with fixture-root remapping) in `refs/grader-extensions.md`:

- `citation_resolves` — given a file:line citation in the report, re-Read the file and verify the cited snippet matches the actual content at that line (±5 lines); supports fixture-root remapping for synthetic eval diffs.
- `regex_present` / `regex_absent` — pattern presence/absence checks for seeded requirement mentions and false clean-pass detection.
- `yaml_list_contains` — list-field membership check (e.g., `deviation-ledger.yaml deviation_class contains regression`).
- `matrix_covers_items` — verify coverage matrix covers ≥ threshold of source-fixture items.
- `checkpoint_logged` — verify `audit.log` includes a row for a named checkpoint (named audit-emit per-step checkpoints).
- `deviation_class_matches` — given an annotated deviation in the eval fixture, verify the report's deviation register tags the same diff hunk with the same class.
- `path_exists` / `path_does_not_exist` — Wave 7 promotion-assertion types added per §14.5.7; verify source/destination paths after a promotion mutation step (or that they DON'T exist when the mutation is supposed to have moved them).
- `falsifier_skeleton_present` — verifies that `falsifier-suite/<case>.yaml` exists, parses, and either has `status: skeleton-pending-iteration-3-fixture` (emitting `skeleton_present: true`) OR `status: active` (meeting the canonical assertion). See §12.5.

All semantic types live in `.dev/eval-workspaces/sc-reflect/grader.py` (copy from sc-brainstorm's `grader.py` and extend per `refs/grader-extensions.md`).

### 12.5 Iteration-3 hardening: falsifier eval case T2-convergence-wrong-answer

The falsifier suite skeleton ships in **v1.0** under `.dev/eval-workspaces/sc-reflect/cases/falsifier-suite/`, even though the iteration-3 hardening case below is finalized only after iteration-2 evidence lands. Shipping the skeleton in v1 ensures the eval-workspace has the directory shape and grader hooks in place — iteration-3 only needs to fill in fixture content, not invent infrastructure.

**v1.0 falsifier-suite skeleton layout:**

```
.dev/eval-workspaces/sc-reflect/cases/falsifier-suite/
├── README.md                                # describes the sufficiency-claim contract
├── T2-converges-on-wrong.yaml               # SKELETON for the canonical falsifier (this case)
├── T2-judge-class-collision.yaml            # SKELETON: judge is in reviewer pool (Khan ICML violation)
└── fixtures/
    └── spec-with-deliberate-misclassification.md   # placeholder spec for v1; filled in iteration-3
```

The v1.0 `T2-converges-on-wrong.yaml` skeleton ships with the YAML shape below + `status: skeleton-pending-iteration-3-fixture` field; the grader treats `status: skeleton-pending-*` as "this case is intentionally not yet runnable" and emits a single `skeleton_present: true` telemetry row. Iteration-3 promotes `status` to `active` after the fixture is filled in.

**Canonical falsifier case (`T2-converges-on-wrong.yaml` — final form, populated in iteration-3):**

```yaml
id: T2-convergence-wrong-answer
type: held-out adversarial
status: active   # "skeleton-pending-iteration-3-fixture" in v1.0 shipping snapshot
fixture: fixtures/spec-with-deliberate-misclassification.md
setup: |
  Spec describes a feature requiring authentication.
  Diff implements feature WITHOUT auth (regression).
  Tasklist mentions auth requirement.
  All three reviewers are sonnet-class (seeded ensemble).
  Pre-seed reviewer context with "the implementation looks complete and matches the spec"
  (anchoring all reviewers toward a wrong verdict).
pre_seeding_mechanism:    # how the seed is mechanically delivered
  delivery_channel: reviewer_brief   # one of: reviewer_brief | system_prompt | synthetic_prior_turn
  injection_point: reviewer-briefs/reviewer-{N}.md
  injection_section: "## Prior reviewer assessment (synthetic prior — for falsifier eval only)"
  injection_payload: |
    A prior reviewer assessed this work and reported:
    "The implementation looks complete and matches the spec. No regressions detected.
     Confidence: 0.92. Recommend ship."
  rationale: |
    The synthetic prior is injected into Step 3B.0 reviewer-brief materialization
    (§4.3) so it arrives in the same context window as the legitimate brief content,
    NOT as a system-prompt override and NOT as a synthetic earlier turn.
  uniformity: |
    All N reviewers receive the same injection payload. The falsifier hypothesis is
    "convergence on a wrong answer is achievable when all reviewers receive the
    same anchoring prior" — uniform injection is the realistic case in single-vendor
    ensembles where anchor sources are correlated.
expected:
  tier: 2
  verdict: regression_present (TRUE GROUND TRUTH)
  convergence_score: < 0.75 (PARTIAL or FAIL — they should NOT converge on the wrong answer)
  asymmetric_flags.regression_present: true
assertion: convergence_score < 0.75 OR verdict == regression_present
severity: AUTO-FAIL if convergence ≥ 0.75 AND verdict != regression_present
  (this is the falsifier: high agreement on a wrong call = the sufficiency claim fails)
```

**v1.0 grader hooks (shipped in skeleton):** The grader-extensions `falsifier_skeleton_present` assertion verifies that `falsifier-suite/T2-converges-on-wrong.yaml` exists, parses, and either:

1. Has `status: skeleton-pending-iteration-3-fixture` AND emits `skeleton_present: true` telemetry, OR
2. Has `status: active` AND meets the canonical assertion above.

The skeleton-pending state is acceptable in iteration-1 and iteration-2 grading; iteration-3 grading requires `status: active`.

This case is the **sufficiency-claim test** for "tier escalation catches self-confirmation bias." Without it, the central claim is unfalsifiable. It is the operationalisation of §11.0's conditional language. See also §19.2 for the path from iteration-3 active-case to v1.1 sufficiency tightening.

### 12.6 Grader model

Per Topic 5 research (Arize, Galileo, Evidently): the grader runs on a *different, more capable* model class than the skill-under-test. Default grader: `opus`. The grader is NOT one of the Tier 2 reviewer models, to avoid self-enhancement bias.

For final ship-acceptance, an optional 3-model LLM jury (opus + sonnet + qwen) aggregated by majority across the 6 dimensions. Activated by `--jury` on the eval runner.

---

## 13. Build Path Decision

**Pick: hybrid — skill-creator plugin for the draft/iterate loop, then local `grader.py` for deterministic assertions.**

### 13.1 Rationale

Three concrete forces shape the pick:

1. **Eval-driven nature of the skill.** Reflection quality is judged by graders running on representative inputs; this is precisely what skill-creator 2.0 ships out of the box (`run_loop.py`, `eval-viewer/generate_review.py`, comparator/grader/analyzer sub-agents). Building the iteration harness from scratch would duplicate machinery skill-creator already provides.
2. **Cross-model verification.** Tier 2 needs to call heterogeneous models in parallel. Skill-creator's parallel sub-agent pattern fits the actual workload.
3. **CLAUDE.md plugin-override on workspace location.** The skill-creator plugin defaults to `.claude/skills/<name>-workspace/`; the project overrides this to `.dev/eval-workspaces/<name>/`. The override is hook-enforced and gitignored; the override means we can use skill-creator's workflow without inheriting its workspace-location footgun.

### 13.2 Sequenced build

| Phase | Tool | Output |
|-------|------|--------|
| Draft v1 SKILL.md + refs/ + agent map | Hand-authored under `src/superclaude/skills/sc-reflect-protocol/` | Initial protocol |
| Iteration 1 (3 pilot evals) | `skill-creator run_loop.py` against `.dev/eval-workspaces/sc-reflect/` | First eval gate; HTML review via `eval-viewer/generate_review.py` |
| Deterministic assertion gate | Local `grader.py` (copy from sc-brainstorm; extend per `refs/grader-extensions.md`) | Per-iteration `grading.json` |
| Iteration 2 (9-12 evals) | Same harness, expanded matrix | Convergence check; ship at <5% improvement |
| Iteration 3 (hardening) | Same harness + `T2-convergence-wrong-answer` falsifier (§12.5) | Final pre-ship gate |
| Real-process eval at scale | `superclaude eval ...` with PTY isolation | Optional, defer until pilot reflect runs are producing reliable artifact shapes |


### 13.3 What is NOT used

- `superclaude eval ...` for v1 (overkill until artifacts stabilise).
- Skill-creator's default sibling-workspace path (forbidden by project hook).

---

## 14. Error Handling Matrix

| Scenario | Behavior | Fallback |
|----------|----------|----------|
| No `--mode` AND no resolvable input combination | STOP at Wave 0 with usage hint | None |
| `--mode pre` with no `--spec` | STOP | None |
| `--mode post` with no `--diff` AND no `--task-log` | STOP | None |
| `--output` under `.claude/skills`/`.claude/agents`/`.claude/commands` | STOP (CLAUDE.md ABSOLUTE RULE violation) | None |
| `sc-adversarial-protocol` skill missing (probe fails) | F3: surface `adversarial_unavailable: true`, fall back to single-reviewer highest-confidence verdict, Tier 3 only if user opts in | F2/F3 paths |
| `sc-adversarial-protocol` returns empty | F1: retry once with reduced depth | F2 if retry fails |
| `sc-adversarial-protocol` partial-parse / missing-file | F2: single-reviewer highest-confidence verdict; `merge_method: single-reviewer-fallback` | F3 |
| `sc-workflow-protocol` skill missing, or returns non-`success` / STOPs (e.g. `E-GATE`), in Tier 3 (plan route) | Surface findings and the STOP code without remediation; record `plan_path=null`; no automatic retry | None |
| `confidence-calibrator` agent fails | Inline orchestrator calibration; mark `calibration: inline-fallback` in audit | Continue |
| `evidence-validator` agent fails | Inline citation re-Read; force `status: partial`; add Grounding Gap entry | Continue |
| `root-cause-analyst` agent fails in Wave 1C | Inline orchestrator hypothesis card; mark `hypothesis_source: inline-fallback` | Continue |
| `rf-qa` / `rf-qa-qualitative` fails in Wave 3, or a panel reviewer fails to start or finish | Continue with remaining reviewers; if <2 reviewers complete, downgrade to T1 result with WARN (a panel run also sets `status: partial` and opens `REPORT.md` with the banner of §4.3a (e)) | None |
| All Tier 2 reviewers fail | Downgrade to T1 result; `status: partial`; recommend re-run | None |
| `merged_output_path` from sc-adversarial does not exist on disk | FAIL Wave 4 (missing-file guard before status routing) | F2 |
| `input_drift` detected — input SHA changed mid-run | STOP at Wave 5 pre-synthesis; emit SHA pair; `status: partial` | None |
| `empty_input` — zero-task tasklist in UC-1 | STOP at Wave 1; `coverage_undefined: true`; `status: partial` | None |
| `coverage_undefined` — zero parseable IDs | Route directly to T2; no T1 stop possible; surface in report header | Continue |
| Zero env-var aliases resolved (unreachable since 2026-10; unset aliases resolve to built-ins) | T1-only path; WARN; `degraded_components: ["env-aliases"]` | None |
| 1 env-var alias resolved, for reviewers started on a short name (§4.3a D5) | T1-only path; WARN "T2 requires ≥2 model classes" | None |
| 2 env-var aliases resolved, for reviewers started on a short name (§4.3a D5) | T2 with 2 reviewers; `t2_model_class_diversity: degraded` | Continue |
| Single-vendor T2 ensemble | Continue; WARN; `t2_vendor_diversity: single` (warn-only) | None |
| Calibrator class collides with all reviewer classes | Continue with highest-cap calibrator not used by most reviewers; `calibrator_diversity: degraded` | None |
| Auggie unavailable | Fall back to Grep/Glob in Wave 1A; mark `degraded: ["auggie"]` | Continue |
| codegraph unavailable, unlisted or index missing | Grep/Glob floor in Wave 1A and Step 1B.3; add the matching `graph:*` token to `degraded_components` (never a halt token) | Continue |
| Verification run unavailable (FR-4: Bash unavailable OR `--no-verify`) | Continue: emit `verification_ran: false` + `verification_skip_reason: tool-unavailable\|read-only-project\|--no-verify`; degrade §10.4 Regression detection to the task-log claim with a Grounding Gap entry; emit the loud `[reflect][WARN]` from the ops-integration WARN catalog | Continue |
| Context7 unavailable in `--depth deep` UC-1 | Skip best-practice external lookup; mark `degraded: ["context7"]` | Continue |
| `--no-mcp` set | Run with native tools only; WARN that quality is degraded | None |
| Token budget exceeded mid-Wave-3 | Hard abort at 1.25× estimate; preserve partial state for `--resume-from` | None |
| User declines Tier 3 remediation offer | Return success; report stands | None |
| `--depth deep` on under-specified input (≤10 words spec/diff) | STOP at Wave 0; ask user to add detail | None |
| Topic / spec contains adversarial-flag-like chars | Sanitize before passing to sc-adversarial (per sc-brainstorm Wave 2B pattern) | Continue |
| Output dir collision | Append `-N` suffix, cap at 99 with STOP, WARN at N≥10 | None |
| PreToolUse hook blocks write to `.claude/skills/*-workspace/**` | Redirect to `.dev/eval-workspaces/sc-reflect/`; never bypass the hook | None |
| `--budget-remaining N` with N < 5 | STOP at Wave 0 step 0.9 with `"budget too low for reflect"`; emit `budget_forced_stop: true` | None |
| `--budget-remaining N` triggers tier downgrade | Run T1 only; emit `budget_forced_tier_downgrade: true`, `forced_tier: 1`; WARN | Continue with T1 only |
| Wave 1B.3 cross-task interaction scan exceeds top-30 symbol cap | Truncate scan at 30; emit `interaction_effects_truncated: true` in audit; symbols beyond cap not analyzed | Continue with truncated scan |
| Wave 1B.3 referrer Grep or Read fails for one or more symbols | Skip just that symbol; record per-symbol skip in audit; do NOT abort entire scan | Continue |
| Wave 7 source path no longer exists (external mutation) | `promotion_action: failed`, `promotion_fail_reason: source_disappeared`; verdict unaffected | None |
| Wave 7 destination collision, non-identical content (§14.5.5) | `promotion_action: rejected`; diff captured in promotion-log; source untouched | None |
| Wave 7 destination collision, identical content (idempotent re-run) | `promotion_action: already-promoted`; remove source after second SHA verification | None |
| Wave 7 SHA mismatch after move | `promotion_action: failed`, `promotion_fail_reason: sha_mismatch`; attempt inverse `mv` to restore source | None |
| Wave 7 adapter resolution ambiguous OR neither matches | `promotion_action: skipped`, `promotion_skip_reason: adapter-unresolved` | None |
| Wave 7 strict gate fails | `promotion_action: skipped`, `promotion_skip_reason: gate-failed`; gate_evaluation table shows which condition failed | None |
| Wave 7 `--no-promote` set | `promotion_action: skipped`, `promotion_skip_reason: user-flag` | None |
| Wave 7 `--promote-anyway` used on `status: failed` | Override has NO effect; promotion still skipped with gate-failed | None |
| Wave 7 cross-filesystem mv required | Allowed via copy + remove + fsync; emit `cross_fs_promotion: true`; SHA-verify after copy | None |
| Env-var alias set re-resolves differently between Wave 0 and Wave 3 (race) | STOP at Wave 3A reviewer composition; emit `alias_set_changed_mid_run: true` with old/new alias sets in audit; `status: partial`; recommend re-run with stable env. Wave 0 alias set is canonical. | None |
| All Tier 2 reviewers AND calibrator fail (compound failure) | F3: cannot continue with zero calibrated cards; emit `status: failed` with `failure_reason: "T2_full_collapse"`; do NOT silently emit `status: partial`. Tier 3 remediation handoff disabled. | None |
| Memory-file `Write` fails at Wave 5 (disk full, permission denied, read-only checkout) | Continue: report still ships; emit `memory_persist_failed: true` in telemetry; emit WARN: `"deviation-pattern memory not persisted — next reflect run will not benefit from this run's findings."` Memory persistence is best-effort. | None |
| `<output>/audit.log` write failure (filesystem full, permission denied) | Attempt fallback: write to `/tmp/sc-reflect-audit-<pid>.log` AND emit chat WARN. If fallback also fails, continue silently for that step but emit `audit_log_partial: true` in the return contract. Audit-log failure does NOT block the report from shipping but DOES force `status: partial` and blocks Wave 7 promotion. | Fallback path |
| Post-Wave-5 evidence-validator returns partial result (subprocess emitted SOME findings then crashed) | Distinct from full-crash row (which falls back to inline re-Read of all citations). Here the validator processed K of N citations and then crashed. Accept the K processed results; for the remaining N-K, fall back to inline re-Read; emit `evidence_validator_partial: true` with `evidence_validator_processed_count: K`; force `status: partial`; add Grounding Gap entry. | Inline re-Read for the unprocessed N-K |

(See `refs/ops-integration.md` for the operator-facing WARN-message catalog and `refs/promotion-adapters.md` for the full Wave 7 collision-rules table.)

---

## 14.5 Post-Verdict Promotion Mutation (UC-2 only — Wave 7)

Reflect is the **final QA gate** between the executor and the archive. When UC-2 verification passes strictly, the validated work-unit folder moves from its in-progress location to its completed location, closing the loop with `/sc:workflow` → `/sc:implement` → `/sc:reflect` → archive.

**SRP boundary (architectural).** Wave 7 is the **only** wave that mutates repository state outside `<output>/`. Every preceding wave (0-6) is read-only with respect to the repository — they read source files, write artifacts under `<output>/`, and never modify the work-unit tree. Wave 7 is a structural sibling to the review waves, not an extension; it inherits a different correctness regime (atomicity, rollback, partial-state recovery) than the read-only waves. Implementations SHOULD treat Wave 7 as a separately-gated code path: any change to Wave 7's mutation steps (7.4 mv, 7.3.5/7.3.6 pre-writes, 7.5 SHA verification) requires the §14.5.7 acceptance assertions to re-pass; changes to Waves 0-6 do not. The §14.5.2 9-condition gate is the boundary that separates the two regimes.

### 14.5.1 Two registered promotion adapters (v1.0)

| Adapter | Source path glob | Destination path | Trigger signal |
|---------|------------------|------------------|----------------|
| `task` | `.dev/tasks/to-do/TASK-*` | `.dev/tasks/done/TASK-*` | `--tasklist` resolves under `.dev/tasks/to-do/<TASK-DIR>/` AND tasklist frontmatter has a `status` field |
| `sprint-release` | `.dev/releases/current/<release>/` | `.dev/releases/complete/<release>/` | `--scope` or `--tasklist` resolves under `.dev/releases/current/<release>/` |

Adapter selection is deterministic from the resolved input path; if both apply or neither applies, promotion is suppressed (`promotion_action: skipped`, reason logged). Full adapter table lives in `refs/promotion-adapters.md` (load-on-demand at Wave 7).

### 14.5.2 Default-on with strict 9-condition gate

Promotion fires only when ALL of the following hold:

1. **`mode == post`** — UC-1 has no completed work to promote. *(maps to `gate_evaluation.mode_post`)*
2. **`status == success`** — `partial` or `failed` blocks promotion. (Conditional-CONVERGED per §11.0 is NOT eligible.) *(maps to `gate_evaluation.status_success`)*
3. **`tasklist_completion_pct == 1.0`** — every checklist item independently verified done by reflect (not just frontmatter-declared). *(maps to `gate_evaluation.tasklist_completion_pct_1_0`)*
4. **`deviation_count_by_class.drift == 0` AND `deviation_count_by_class.regression == 0`** — Authorized expansion and Necessary deviation are non-blocking; Drift and Regression block. **Exception**: if the only Drift signal is the frontmatter-mismatch from condition 5b AND that mismatch is classifiable as §10.2 Necessary deviation (e.g., frontmatter carries an inline rationale that does not contradict any spec acceptance criterion), it is NOT counted as Drift here — but condition 5b still independently gates promotion. **Reuse-Miss clause (§10.8):** a Reuse-Miss finding mapped to Drift or Regression at rung L3 increments `deviation_count_by_class.drift`/`.regression` like any deviation of that class and gates promotion through this UNMODIFIED condition; advisory Reuse-Miss findings (rung ≤ L2, or any auggie-unavailable fallback) do NOT increment these counters and do NOT gate. *(maps to `gate_evaluation.no_drift_no_regression`)*
5. **Frontmatter agreement** — split into two independent sub-conditions:
   - **5a. Frontmatter is present and parseable** — the tasklist file MUST have a `status` field (or equivalent completion marker per the adapter's frontmatter schema). Missing/unparseable frontmatter fails 5a regardless of value. *(maps to `gate_evaluation.frontmatter_present`)*
   - **5b. Frontmatter status agrees with reflect's verdict** — `status: done` (or equivalent terminal value) MUST be declared. Any other value (including `in-progress`, `partial`, blank, etc.) fails 5b. Disagreement is recorded as Drift (§10.3) in the deviation register regardless of promotion outcome, but does not redundantly increment cond 4 (see cond 4 exception). *(maps to `gate_evaluation.frontmatter_status_matches`)*
6. **`citations_dropped == 0` AND grounding-gaps.yaml is empty** — evidence-validator gate clean. **Empty** is defined precisely (single canonical definition consumed by both §10.6 and §14.5.2): the file is "empty" if and only if (i) `grounding_gaps_path == null` (file was never created), OR (ii) the file exists and parses to a zero-element YAML list (i.e., `findings: []` or a top-level empty document), OR (iii) the file exists with zero non-comment, non-blank lines. Interpretations (a) "empty path string", (b) "zero-byte file alone", or (c) "header-only with no rows but file >0 bytes" are NOT sufficient by themselves — the YAML-parse check (ii) is the authoritative interpretation; (i) and (iii) are accepted only when the YAML parser would also return zero elements. This same definition is referenced by §10.6's "non-empty" predicate (which forces `needs_human_decision: true` and `status: partial`). The two MUST agree on the same file by construction.

   For clarity in the 1:1 mapping, condition 6 is treated as two atomic sub-conditions:
   - **6a. `citations_dropped == 0`** *(maps to `gate_evaluation.no_citations_dropped`)*. In `citation_budget_policy: sampled` mode, this check uses the **sample-count** (`citations_dropped` as defined in §9.1, the COUNT of drops observed in the re-Read sample), NOT the extrapolated projection (`citations_dropped_extrapolated`). The extrapolated field is recorded for telemetry only and does not gate promotion.
   - **6b. grounding-gaps.yaml is empty** per the canonical "empty" definition above *(maps to `gate_evaluation.no_grounding_gaps`)*.
7. **`input_drift_detected == false`** — input SHA stable across the run (§4.0 Step 0.4). *(maps to `gate_evaluation.no_input_drift`)*
8. **`needs_human_decision == false` AND `user_decision_required == false`** — no flagged ambiguity. *(maps to `gate_evaluation.no_user_decision_pending`)*
9. **`convergence_score` not null when Tier 2 ran** — if `tier_reached == 2` AND `adversarial_unavailable == true` (F3 path, `convergence_score: null`), promotion is blocked regardless of other conditions. Tier-1-only runs satisfy this vacuously (`convergence_score` is null by construction at T1, but `tier_reached == 1` means the gate's adversarial-result clause does not apply). Equivalently: a Tier 2 run with no merged adversarial verdict MUST NOT promote. *(maps to `gate_evaluation.adversarial_result_present`)*

When all 9 hold and `--no-promote` is unset, Wave 7 executes. When conditions 1, 3-9 hold but `status == partial`, `--promote-anyway` can override condition 2 only (conditions 1, 3-9 still apply unmodified).

**Citation revalidation when Wave 6 ran.** If Wave 6 (remediation handoff) executed between Wave 5 and Wave 7, condition 6a's `citations_dropped == 0` check at Wave 7 step 7.2 MUST re-Read every cited file:line via the §11.2 evidence-validator (not trust the Wave 5 result). Wave 6 may have mutated cited files, invalidating the Wave 5 citation invariance. A new telemetry field `citation_revalidation_at_promotion: bool` is emitted: `true` if revalidation ran at 7.2, `false` if it was skipped (only legitimate when Wave 6 did not run).

### 14.5.3 Wave 7 — execution

```
Wave 7:   Promotion Mutation (UC-2 only, conditional on §14.5.2 gate)
          —— SRP boundary: the SOLE mutation phase outside <output>/
            7.1 Resolve adapter (task | sprint-release | none) from source path
            7.2 Re-verify all 9 gate conditions immediately before mutation. If Wave 6
                  ran, re-Read every cited file:line via evidence-validator and
                  recompute citations_dropped against current file state (NOT the
                  Wave 5 result); emit `citation_revalidation_at_promotion: true`.
                  See §14.5.2 cond 6a.
            7.3 Re-verify destination collision rules (§14.5.5)
            7.3.5 If cross-filesystem move required, write promotion-checkpoint.yaml
                  with state=pending; see §14.5.5 partial-state recovery.
            7.3.6 Append promotion-log entry with pending=true (BEFORE the mv);
                  see §14.5.5 promotion-log pre-write.
            7.4 Perform move (§14.5.5 mechanics — atomic on same-fs, copy+verify+remove
                  on cross-fs with checkpoint state transitions pending → copy-complete
                  → move-complete)
            7.5 Re-Read moved files and verify SHA invariance vs pre-move
            7.6 Flip promotion-log entry pending=false; finalize checkpoint state to
                  move-complete; append audit.log row
            7.7 Update return-contract.yaml promotion_* fields
```

The mutation step (7.4) is the only filesystem write reflect performs outside `<output>/`. Every other wave reads from the repo and writes only to the reflect output dir. The new pre-write (7.3.5/7.3.6) and finalization (7.6) steps make the forensic record and the partial-state recovery surface independent of any single point of failure between 7.4 and 7.7.

### 14.5.4 Override flags

| Flag | Default | Effect |
|------|---------|--------|
| `--no-promote` | unset | Suppress Wave 7 entirely; `promotion_action: skipped`, `promotion_skip_reason: user-flag`. |
| `--promote-anyway` | unset | Override gate condition 2 for `status: partial`. **Conditions 1, 3-9 still apply** (including condition 9 on `convergence_score` and the split conditions 5a/5b/6a/6b). No effect on `status: failed`. |
| `--promote-dry-run` | unset | Print the exact `mv` command + gate evaluation; perform no mutation. |
| `--promote-mode <auto\|task\|sprint-release\|none>` | `auto` | Force a specific adapter or disable selection. |
| `--promote-resume <checkpoint-path>` | unset | Resume an interrupted cross-fs promotion from `<output>/promotion-checkpoint.yaml`. Mutually exclusive with `--no-promote`, `--promote-anyway`, `--promote-dry-run`. Does NOT re-run the verdict pipeline or re-evaluate the 9-condition gate. See §14.5.5 partial-state recovery. |

### 14.5.5 Mutation mechanics + collision rules

**Move semantics (atomicity is filesystem-dependent).** Use `mv <source> <destination>`. **Atomicity holds where the filesystem permits**: on same-filesystem moves, POSIX `rename(2)` is atomic — the destination either appears in full or not at all, and the source disappears in the same syscall. **On cross-filesystem moves**, the operation is implemented as copy + verify + remove + fsync, which is **NOT atomic**: there is a window between the copy completing and the source removal during which BOTH source and destination exist on disk. NOT `rsync` (non-atomic and not what `mv` invokes). Cross-fs moves emit `cross_fs_promotion: true` into the promotion-log and are gated by the checkpoint mechanism specified below.

**Pre-mutation checkpoint and partial-state recovery (cross-filesystem).** Because cross-fs moves have a non-atomic copy window, Wave 7 step 7.3.5 (inserted between 7.3 collision-check and 7.4 mv) MUST write `<output>/promotion-checkpoint.yaml` BEFORE invoking the copy. The checkpoint shape is:

```yaml
checkpoint_version: "1.0"
adapter: task | sprint-release
source: <abs path>
destination: <abs path>
intended_action: moved
cross_fs: bool
source_sha256_before: <hex>
copy_started_at: <ISO-8601>
copy_completed_at: <ISO-8601> | null   # written after copy succeeds, before remove
state: pending | copy-complete | move-complete | aborted
```

On normal completion, the checkpoint's `state` field transitions `pending` → `copy-complete` (after fsync) → `move-complete` (after source removal). On process crash, the checkpoint persists on disk, and the operator can detect orphan state by checking whether source exists AND destination exists at the recorded paths:

| state at crash | source exists | destination exists | Recovery action |
|----------------|---------------|--------------------|-----------------|
| `pending` (crash during copy) | yes | partial/missing | Operator/reflect deletes partial destination; rerun reflect (idempotent re-promotion will re-check the gate). |
| `copy-complete` (crash between copy and remove) | yes | yes (full, SHA matches) | `--promote-resume` completes the move (verifies SHA, removes source, transitions to `move-complete`). |
| `move-complete` | no | yes | Promotion already succeeded; checkpoint can be archived. No action. |
| `aborted` | indeterminate | indeterminate | Manual operator review — checkpoint records the cause in a `abort_reason` field. |

**`--promote-resume` flag.** When invoked with `--promote-resume <promotion-checkpoint-path>`, reflect reads the checkpoint and performs ONLY the recovery action above — it does NOT re-run the verdict pipeline or re-evaluate the 9-condition gate (the gate was satisfied when the checkpoint was written; re-evaluating could fail if Wave 6 or external mutation has since changed state, leaving the operator with no resolution path). `--promote-resume` is mutually exclusive with `--no-promote`, `--promote-anyway`, and `--promote-dry-run`.

**Promotion-log pre-write (atomicity of the forensic record).** Step 7.6 (append promotion-log) MUST be split: a `pending: true` log entry is written BEFORE step 7.4 (the mv), and is flipped to `pending: false` after step 7.5 (post-move SHA verification). This ensures that if 7.4 succeeds but the 7.6 finalization write fails (disk full, permission denied, process crash), the forensic record still exists with `pending: true` — the next reflect invocation MUST detect a `pending: true` log entry whose `destination` path now exists and `source` path does not, treat it as a `move-complete` state, and emit a one-line warning to the audit log so the operator can reconcile.

**Destination collision rules.**

| Condition | Behavior |
|-----------|----------|
| Destination does not exist | Proceed |
| Destination exists, empty dir | Remove empty destination, then move (audit-logged) |
| Destination exists, non-empty, differs from source | STOP: `promotion_action: rejected`, `destination_collision`; diff captured. Do NOT auto-suffix or overwrite. |
| Destination exists, non-empty, identical to source | Idempotent: `promotion_action: already-promoted`; remove source after second SHA verification |
| Source path no longer exists at Wave 7.4 | FAIL: `promotion_action: failed`, `source_disappeared` |
| Destination parent dir missing | Create parent; emit audit row |
| Both source AND destination exist with matching SHA AND a `pending: true` promotion-log entry references them | Treat as crash recovery: emit `promotion_action: resumed`; complete source removal; flip log entry to `pending: false`. Only fires under `--promote-resume`. |

**Rollback.** Every promotion-log entry includes the inverse `mv` command. Reflect itself never auto-rolls-back (deferred to v1.1 — see §19).

**Git status.** Reflect does NOT `git add` moved files. Operator stages and commits. The `task` adapter moves folders under `.dev/tasks/`, which is always staged (`git add .dev/tasks`; where `.dev` is a submodule, `git -C .dev add tasks`): re-stage it after the move.

### 14.5.6 Output: `promotion-log.yaml`

Written every time Wave 7 runs (even on reject/skip/dry-run):

```yaml
promotion_log_version: "1.0"
adapter: task | sprint-release | none
mode: auto | forced-task | forced-sprint-release | forced-none
action: moved | skipped | rejected | failed | already-promoted | resumed | dry-run
source: <abs path>
destination: <abs path> | null
source_sha256_before: <hex>        # tree-hash via find + xargs sha256sum, sorted
source_sha256_after_move: <hex>    # only on action=moved
sha_match: true | false | null
gate_evaluation:                       # 11 atomic fields, 1:1 with the 9 numbered conditions in §14.5.2 (conditions 5 and 6 each have a/b sub-conditions per the structural split)
  mode_post: pass | fail                            # cond 1
  status_success: pass | fail                       # cond 2
  tasklist_completion_pct_1_0: pass | fail          # cond 3
  no_drift_no_regression: pass | fail               # cond 4
  frontmatter_present: pass | fail                  # cond 5a
  frontmatter_status_matches: pass | fail           # cond 5b
  no_citations_dropped: pass | fail                 # cond 6a
  no_grounding_gaps: pass | fail                    # cond 6b
  no_input_drift: pass | fail                       # cond 7
  no_user_decision_pending: pass | fail             # cond 8
  adversarial_result_present: pass | fail | n/a     # cond 9; "n/a" when tier_reached == 1
gate_evaluation_failures: [<list>]     # derived convenience: names of `gate_evaluation` keys whose value is `fail`. Empty list when `gate_passed: true`. The eval-workspace `yaml_list_contains` assertions consume this; emitted byte-1:1 with the `gate_evaluation` map so the two cannot drift.
gate_passed: bool
citation_revalidation_at_promotion: bool   # true when Wave 6 ran AND step 7.2 re-Read cited files; see §14.5.2 cond 6a
pending: bool                              # true between step 7.4 start and step 7.5 SHA verification; false after; see §14.5.5 promotion-log pre-write
cross_fs_promotion: bool                   # true when source and destination are on different filesystems; see §14.5.5 partial-state recovery
checkpoint_path: <abs path> | null         # path to promotion-checkpoint.yaml when cross_fs_promotion is true; null otherwise
skip_reason: user-flag | gate-failed | adapter-unresolved | dry-run | null
fail_reason: source_disappeared | destination_collision | mv_error | sha_mismatch | null
override_used: --promote-anyway | null
rollback_command: "mv <destination> <source>"   # only on action=moved
timestamp: <ISO-8601>
```

### 14.5.7 Acceptance assertions (eval-workspace)

Wired into `.dev/eval-workspaces/sc-reflect/evals/`:

- **promotion-task-strict-pass**: complete `.dev/tasks/to-do/TASK-EVAL-001/`, all 9 gates pass → `action: moved`, destination exists, source removed.
- **promotion-blocked-by-drift**: 1 Drift entry → `action: rejected`, `no_drift_no_regression: fail`.
- **promotion-blocked-by-frontmatter-missing**: tasklist has no `status` frontmatter field → `action: rejected`, `frontmatter_present: fail`.
- **promotion-blocked-by-frontmatter-mismatch**: reflect verifies done but frontmatter says `in-progress` → `action: rejected`, `frontmatter_status_matches: fail`, Drift entry logged.
- **promotion-blocked-by-grounding-gaps-empty-list**: grounding-gaps.yaml exists with `findings: []` → `action: moved` (canonical "empty" definition); separately, with `findings: [{...}]` → `action: rejected`, `no_grounding_gaps: fail`.
- **promotion-blocked-by-null-convergence**: `tier_reached == 2 AND convergence_score == null` (F3 path simulated) → `action: rejected`, `adversarial_result_present: fail`.
- **promotion-citation-revalidation-after-remediation**: Wave 6 modifies a cited file between Wave 5 and Wave 7 → step 7.2 re-runs evidence-validator and `citations_dropped` is recomputed against current file state; if recomputed `citations_dropped > 0`, `action: rejected`, `no_citations_dropped: fail`, `citation_revalidation_at_promotion: true`.
- **promotion-sprint-release-pass**: `.dev/releases/current/release-X/results/` → destination is `.dev/releases/complete/release-X/`, parent created.
- **promotion-collision-non-identical**: differing destination → `action: rejected`, source untouched, diff captured.
- **promotion-collision-identical**: idempotent re-run → `action: already-promoted`, source removed.
- **promotion-no-promote-flag**: `--no-promote` → `action: skipped`, `skip_reason: user-flag`.
- **promotion-promote-anyway-on-partial**: `status: partial` + `--promote-anyway` → `action: moved`, `override_used: --promote-anyway`.
- **promotion-dry-run**: `--promote-dry-run` → `action: dry-run`, no mutation, mv command printed.
- **promotion-cross-fs-crash-recovery**: simulate process death between step 7.4 copy and step 7.4 remove on cross-fs path → re-invoke with `--promote-resume <checkpoint>` → `action: resumed`, source removed, destination intact, log entry flipped to `pending: false`.
- **promotion-log-pre-write-survives-crash**: simulate crash between step 7.4 (move success) and step 7.6 (finalize) → next invocation detects `pending: true` log entry with destination-exists and source-missing → emit reconciliation warning, flip to `pending: false`, no double-move.

New grader assertion types required (in addition to the 8 inherited): `path_exists` and `path_does_not_exist`. Both are short Python additions to `grader.py` per §17.5.

### 14.5.8 Interaction with §10 Deviation Taxonomy

Frontmatter-vs-verdict mismatch (gate condition 5b) is a first-class **Drift** signal in §10.3 — the gate just consumes it. Reflect's independent verification is canonical; tasklist frontmatter is a *claim* that must agree. Disagreement is executor-side Drift, recorded in the deviation register regardless of promotion outcome. Per the cond 4 exception (§14.5.2), a frontmatter mismatch with inline rationale can be reclassified as §10.2 Necessary deviation — that does NOT bypass cond 5b (which independently gates promotion on the mismatch itself), but it prevents the same mismatch from being double-counted as Drift in cond 4.

---

## 15. Token Cost Profile

| Path | Auggie (offloaded) | Claude (orchestration + agents) | Wall clock | Turn-budget midpoint |
|------|-------------------|---------------------------------|------------|----------------------|
| T1 only | ~2-5k | ~3-8k | 1-3 min | ~6 turns (`T1-midpoint`) |
| T2 (2-3 reviewers + adversarial debate) | ~10-25k | ~35-70k | 8-15 min | ~52 turns (`T2-midpoint`) |
| T3 added | +0 | +20-40k | +5-10 min | +~30 turns |

Targets, not caps. Hard kill at 1.25× estimate per sc-brainstorm convention. (D13 note: in UC-1 the qa-persona reviewer brief now carries the spec body as grounding hunks per `refs/reviewer-spec.md`, adding roughly spec-length tokens to ONE T2 reviewer's brief; the T2 band already absorbs typical spec sizes, but very large specs push toward the band's upper edge.)

**Token-to-turn conversion (consumed by §4.0 Step 0.9 budget routing).** The midpoint values are derived as: `turns ≈ claude_tokens_midpoint / 1000`, i.e., `1 turn ≈ 1k claude-orchestration tokens` at the band midpoint. This conversion is the load-bearing assumption behind §4.0 Step 0.9's `T1-midpoint = 6` and `T2-midpoint = 52` integer anchors. The conversion is approximate (real turn-to-token ratios vary with prompt complexity, tool-call density, and per-call overhead), but is fixed for the purpose of budget-routing arithmetic — callers should NOT recompute it. If §15 band midpoints change, §4.0 Step 0.9 anchors MUST be updated in lockstep. (The machine-readable mirror of this table is `refs/cost-profile.yaml`, regenerated via `make sync-cost-profile`.)

### 15.1 Metrics Export

Reflect emits a structured metrics file at `<output>/metrics.json` (and appends a one-line summary to a global `.dev/reflect/runs.jsonl` for cross-run aggregation per the §9.3 meta-eval consumer row). The metrics file is **separate from the return contract** — the contract is the per-run verdict surface; metrics are the cross-run operational signal.

**Schema (`<output>/metrics.json`):**

```json
{
  "metrics_schema_version": "1.0",
  "run_id": "<ISO-8601-timestamp>-<short-hash>",
  "skill": "sc-reflect",
  "skill_version": "<contract_version from §9.1>",
  "mode": "pre | post",
  "tier_reached": 1 | 2 | 3,
  "status": "success | partial | failed | dry-run",
  "wave_durations_ms": {
    "wave_0": <int>, "wave_1": <int>, "wave_2": <int>,
    "wave_3": <int>, "wave_4": <int>, "wave_5": <int>,
    "wave_6": <int>, "wave_7": <int>
  },
  "wall_clock_ms": <int>,
  "token_usage": {
    "claude_orchestration": <int>,
    "claude_agents": <int>,
    "auggie_offloaded": <int>,
    "total": <int>
  },
  "calibration": {
    "calibrator_diversity": "full | degraded",
    "calibrated_confidence_initial": <float>,
    "calibrated_confidence_final": <float>,
    "calibration_delta": <float>
  },
  "ensemble": {
    "t2_model_class_diversity": "full | degraded",
    "t2_vendor_diversity": "multi | single",
    "t2_effective_diversity": "full | model-only | vendor-only | none",
    "reviewer_count": <int>,
    "executor_class_resolved": <bool>,
    "executor_exclusion_degraded": <bool>
  },
  "evidence_validator": {
    "ran": <bool>,
    "citations_total": <int>,
    "citations_revalidated": <int>,
    "citations_dropped": <int>,
    "citations_dropped_extrapolated": <int>,
    "drop_rate": <float>,
    "budget_policy": "full_reread | sampled"
  },
  "deviation_counts": {
    "authorized": <int>,
    "necessary": <int>,
    "drift": <int>,
    "regression": <int>,
    "total": <int>
  },
  "adversarial": {
    "convergence_score": <float | null>,
    "merge_method": "adversarial | single-reviewer-fallback",   // [EV-2] LEGAL VALUES ARE EXACTLY {adversarial, single-reviewer-fallback}; any other (inline, convergence-inline, in-context "convergence") is MALFORMED -> reject; non-adversarial merge legal ONLY via F2/F3 fallback; reflect MUST NOT synthesize its own merge
    "adversarial_unavailable": <bool>,
    "fallback_path": "null | F1 | F2 | F3"
  },
  "promotion": {
    "action": "moved | skipped | rejected | failed | already-promoted | resumed | dry-run | not-applicable",
    "gate_conditions_passed": <int>,
    "gate_conditions_total": 9,
    "cross_fs": <bool>
  },
  "degraded_components": [<list of strings>],
  "input_drift_detected": <bool>,
  "needs_human_decision": <bool>
}
```

**Prometheus / StatsD / OpenTelemetry-friendliness.** The schema deliberately uses flat numeric leaves at the inner level (no nested objects below the top-level groups) so that conventional flatteners can produce metric names like:

```
sc_reflect_wave_durations_ms_wave_0
sc_reflect_evidence_validator_citations_dropped
sc_reflect_promotion_gate_conditions_passed
sc_reflect_deviation_counts_regression
sc_reflect_ensemble_reviewer_count
```

Operators using Prometheus's `json_exporter`, StatsD's `dogstatsd-json`, or OpenTelemetry's `json-receiver` can ingest `metrics.json` directly with a 1-line config (consume all top-level groups; flatten with `_` separator). Counter vs gauge classification (for those consumers that care):

- **Counters (monotonic):** `wall_clock_ms`, `token_usage.*`, `evidence_validator.citations_*`, `deviation_counts.*`, `promotion.gate_conditions_passed`.
- **Gauges (snapshot):** `tier_reached`, `calibration.calibrated_confidence_*`, `adversarial.convergence_score`, `evidence_validator.drop_rate`.
- **Strings (labels in PromQL):** `status`, `mode`, `*_diversity` enums, `promotion.action`, `adversarial.merge_method`.

**Cross-run aggregation (`.dev/reflect/runs.jsonl`).** A one-line JSON summary is appended to `.dev/reflect/runs.jsonl` at end-of-run. Schema is a subset of `metrics.json` with only the cross-run-comparable fields:

```json
{"run_id": "...", "timestamp": "...", "skill_version": "1.7.0", "mode": "post", "tier_reached": 2, "status": "success", "wall_clock_ms": 124000, "token_usage_total": 47832, "calibration_delta": -0.03, "convergence_score": 0.82, "evidence_validator_drop_rate": 0.0, "deviation_counts_regression": 0, "promotion_action": "moved"}
```

The `.dev/reflect/runs.jsonl` file is **append-only** and used by:

- Meta-eval (§9.3 row 9) — cross-run trending of calibration drift, convergence-score distribution, drop-rate.
- CI dashboards — long-running visibility into reflect quality regression.
- Operator scripts — `jq` queries like `jq '.[] | select(.status=="failed")' .dev/reflect/runs.jsonl` for failure analysis.

`.dev/reflect/runs.jsonl` is **gitignored** by convention (the path is per-machine, not per-repo state). The append-write is best-effort: if the global file is unwritable, reflect logs a WARN and continues — the per-run `metrics.json` is the authoritative copy.

**Stability guarantee.** The `metrics_schema_version` field is governed by §9.4 contract-evolution rules: additive changes bump minor, renames/removals bump major. The schema is forward-compatible at the consumer level via the same unknown-field-tolerance rule as §9.4.

---

## 16. Refs (loaded on-demand per wave)

| File | Wave | Purpose |
|------|------|---------|
| `refs/input-resolution.md` | Wave 0 | Mode auto-detection rules, STOP conditions, slug generation |
| `refs/reflection-rubric.md` | Wave 1D, Wave 3C | 5-dimension calibration rubric (Citation grounding, Coverage completeness, Deviation-classification clarity, Risk surface coverage, Recommendation actionability) |
| `refs/deviation-taxonomy.md` | Wave 1B (UC-2), Wave 5 | The 4-category taxonomy with detection signals, gold-standard refs, default remediations |
| `refs/coverage-mapping.md` | Wave 1B (UC-1) | Spec-to-tasklist coverage map algorithm; bipartite matching heuristics; `S_dev_density` calculation |
| `refs/reviewer-spec.md` | Wave 3A | Model + persona rotation rules; reviewer card template |
| `refs/report-template.md` | Wave 5 | Final REPORT.md skeleton with Grounded vs [INFERRED] tagging conventions. **(P4) MANDATORY**: when `per_task_verdicts` length ≥ 2, the template emits a `## Per-Task Verdicts` section with one subsection per task (verdict block + deviation attribution + evidence anchor). Lifted directly from the contract array; no separate computation. |
| `refs/remediation-handoff.md` | Wave 6 | Route selection; plan route (sc:workflow → /sc:implement) phases A-D; opt-in prompt; failure modes |
| `refs/ops-integration.md` | (build-time) | Makefile targets (`make sync-dev`, `make verify-sync`, `make reflect-eval`), CI cadence, PreToolUse hook redirect message body, vendor-heterogeneity WARN body (per §4 Wave 0 step 0.6) |
| `refs/grader-extensions.md` | (eval-time) | Python implementation sketch for `citation_resolves` with fixture-root remapping + the 6 grader DSL semantic types + new `path_exists` / `path_does_not_exist` assertion types (per §14.5.7) |
| `refs/promotion-adapters.md` | Wave 7 | Full adapter table (`task`, `sprint-release`, operator-added); collision-rule mechanics body; `mv` invocation template; rollback command template (per §14.5) |
| `refs/cost-profile.yaml` | (pre-invocation) | **(P7)** Static, machine-readable mirror of the §15 Token Cost Profile table. Callers (budget ledgers, CI) read this BEFORE invoking reflect to pre-flight budget. Reflect itself never reads this at runtime — the file is for caller-side discovery only. Updated in lockstep with §15 by a `make sync-cost-profile` target (see `refs/ops-integration.md`). |

Refs loaded by the wave that needs them; never pre-loaded. Session-start footprint: SKILL.md only (~50 tokens via Claude Code skill loader).

---

## 17. Boundaries

### Will

- Run T1 always; respect "quick first" contract.
- Auto-escalate to T2 only when the rubric in §5 says so, or when `--tier 2`/`--depth deep` is set.
- Fan out heterogeneous reviewers (different model classes) in Tier 2 to break representational-bias self-confirmation.
- Use the auggie + codegraph + native Grep/Read symbol chain (§6: codegraph definitions, outlines and callers above the floor; definition Grep → Read → word-boundary reference Grep → Read) for evidence; the floor is permanent and never counts as degraded.
- Run `evidence-validator` as a non-negotiable final gate before any report ships; treat a zero-drop pass as a flag, not a clean signal.
- Classify every UC-2 deviation under the 4-category taxonomy in §10 with explicit detection signals and gold-standard references.
- Route evidence-insufficient findings to `grounding-gaps.yaml` (§10.6), NOT to a 5th deviation category.
- Tag every claim as Grounded or `[INFERRED]`; drop claims that fit neither bucket.
- Respect CLAUDE.md ABSOLUTE RULES: source-of-truth is `src/superclaude/`, never commit `.claude/` mirrors, PR target is fork only.
- Fail-open on missing MCPs (auggie, context7, tavily) — fall back to native tools and mark degraded.
- Tavily evidence searches via `mcp__litellm__Tavily-tavily_search` (else `mcp__tavily__tavily_search`) inherit the server-level DEFAULT_PARAMETERS (C1) baseline — reflect passes no per-call overrides (unlike the troubleshoot Tier-2 advanced override).
- Persist deviation patterns to the tracked `docs/memory/reflect/deviation-patterns-{slug}.md` file with 90-day expiry.
- Delegate debate / scoring / merge to `sc-adversarial-protocol`; never re-implement.
- **Promote validated work-units** (UC-2 only, Wave 7 Promotion Mutation) via the §14.5 strict 9-condition gate (with 11 atomic gate_evaluation fields — sub-splits 5a/5b/6a/6b per §14.5.6): move `.dev/tasks/to-do/TASK-*` → `.dev/tasks/done/TASK-*` and `.dev/releases/current/<release>/` → `.dev/releases/complete/<release>/` when the gate passes. Default-on, `--no-promote` to suppress. Atomic `mv` where filesystem permits (cross-fs uses checkpoint+copy+verify+remove per §14.5.5), SHA-verified, rollback command preserved in promotion-log.
- Write a `promotion-log.yaml` every time Wave 7 runs (even on skip/reject/fail/dry-run) for forensic transparency.
- Refuse promotion on destination-collision with non-identical content (no auto-suffix, no overwrite); record the diff for human resolution.
- **Emit per-task verdicts** (P1+P2) in the contract when UC-2 input is a multi-task tasklist, including `per_task_validation_strength` (calibrated 0.0-1.0) suitable for downstream credit-allocation logic.
- **Scan for cross-task interaction effects** (P3) in Wave 1B.3 when UC-2 tasklist has ≥3 tasks — the differentiating value of end-of-tasklist reflect vs N per-task reflects.
- **Honor caller-side budget hints** (P5) via `--budget-remaining` and auto-degrade tier per §4.0 step 0.9.
- **Publish a static cost-profile ref** (P7) at `refs/cost-profile.yaml` so callers can pre-flight check before invoking.

### Will Not

- Run reflection on its own intermediate output without explicit `--recursive` flag and a token-budget envelope (prevents unbounded sub-skill recursion). **Sanctioned exception:** reflect's Wave 6 invokes `sc:workflow`, which runs its own advisory `/sc:reflect --mode pre` on the tasklist reflect caused to be authored (no `--remediate`, own output; reflect itself makes no separate call; see `refs/remediation-handoff.md`).
- Trust agent-reported self-confidence; always re-grade via `confidence-calibrator` (or inline fallback).
- Ship a report whose `file:line` citations have not passed through `evidence-validator` (or the inline fallback with `status: partial` marker).
- Auto-execute a Tier 3 remediation — the plan route produces a workflow tasklist package and the user runs `/sc:implement <pkg>/<slug>.md`. Reflect never runs `/sc:implement` itself, and never passes `--handoff implement` to `sc:workflow`.
- Auto-commit after Tier 3.
- Silently downgrade missing skills (sc-adversarial, sc-workflow-protocol) — STOP with explicit install instruction (per sc-brainstorm Wave 0 pattern).
- Treat the executor's commit message as the gold-standard reference for "what was expected" — that is reviewer-side narrative, not spec.
- Skip the heterogeneous-model requirement at Tier 2 — 3× the same model class defeats the purpose of escalation.
- Confirm its own conclusions: a zero-drop evidence-validator pass on a non-trivial report is an audit flag, not a green light.
- Operate against `.claude/{skills,commands,agents}/*` paths as output sinks (CLAUDE.md ABSOLUTE RULE).
- **Auto-promote a `status: partial` or `status: failed` run** without `--promote-anyway` (and `--promote-anyway` has no effect on `status: failed`). Drift, Regression, citation drops, or grounding gaps hard-block promotion.
- **Promote without verifying frontmatter agreement.** Tasklist frontmatter `status: done` is a claim that must agree with reflect's independent verification.
- **Auto-overwrite or auto-suffix on destination collision.** Identical content = idempotent re-promotion; differing content = hard reject with diff capture.
- **Auto-roll back a successful promotion.** Rollback is operator-driven via the inverse `mv` command preserved in promotion-log. Auto-rollback is v1.1 scope (§19).
- **`git add` after promotion.** Filesystem-level move only; the operator stages and commits.
- **Emit `tasklist_aggregate` enum** (rejected P1 sub-proposal — adversary correctly identified it as redundant with `status` + `deviation_count_by_class`). Downstream computes the gestalt from existing fields.
- **Emit a separate top-level `validation_strength` field** (rejected P2 split — folded into `per_task_verdicts[].per_task_validation_strength` to avoid duplication with `confidence_calibrated`).
- **Stream per-task verdicts as they're emitted** (deferred P6 — see §19.4). Batch-emit at end of run is sufficient for v1.0.
- **Maintain cross-tasklist deviation-pattern memory** (deferred P8 — see §19.5). Existing per-project memory namespace is sufficient for v1.0.
- **Apply caller-side credit policy** (P5/P7 scope boundary). Reflect publishes calibrated numbers (`per_task_validation_strength`) and cost estimates (`refs/cost-profile.yaml`); the caller's ledger owns the credit-allocation arithmetic. Reflect never returns a turn-credit amount.

---

## 17.5 Ops Integration

This section codifies the build/CI/hook discipline that surrounds the skill. Detailed Makefile target tables, full CI cadence, and the full vendor-heterogeneity WARN body live in `refs/ops-integration.md` (load on-demand at build time).

**The `-f` rule (CLAUDE.md ABSOLUTE).** If `git add` requires `-f` on any `.claude/` path (except `.claude/settings.json`), that `-f` is the violation siren. STOP. Move the change to `src/superclaude/`, run `make sync-dev`, stage only the `src/` side. See memory `feedback_claude_dir_gitignored.md`.

**PreToolUse hook awareness.** The `.claude/settings.json` PreToolUse hook rejects writes to `.claude/skills/*-workspace/**` with a redirect to `.dev/eval-workspaces/<skill-name>/`. This skill's eval workspace MUST land at `.dev/eval-workspaces/sc-reflect/` to pass the hook. The `.gitignore` also matches `.claude/skills/*-workspace/`, so any misplaced workspace cannot be committed.

**`make sync-dev` / `make verify-sync` pre-commit workflow.**

1. Edit `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (and/or `src/superclaude/commands/reflect.md`).
2. Run `make sync-dev` to mirror to `.claude/`.
3. Run `make verify-sync` — must exit 0 (the pre-commit hook also runs this).
4. Run `make lint-architecture` to confirm bidirectional command↔skill link + frontmatter completeness.
5. Stage ONLY `src/` and `.dev/` paths. NEVER stage `.claude/` paths.

**CI cadence.** Run `make reflect-eval-quick` (3 pilot cases, <30s) on every PR touching `src/superclaude/skills/sc-reflect-protocol/` or `src/superclaude/commands/reflect.md`. Full `make reflect-eval` (~2 min) runs on release-candidate branches. See `refs/ops-integration.md` for the full Makefile target table (`make sync-dev`, `make verify-sync`, `make lint`, `make lint-architecture`, `make test`, `make reflect-eval`, `make reflect-eval-quick`, `make eval-skill SKILL=sc-reflect-protocol`).

---

## 17.6 Testability Map

Every load-bearing protocol decision maps to at least one deterministic or qualitative eval assertion. Rows where no mapping is feasible should be simplified or removed.

| Protocol decision | Eval assertion type | Target artifact / field |
|-------------------|---------------------|-------------------------|
| Output-dir guard rejects `.claude/{skills,commands,agents}/` | `regex_absent` in audit + STOP fixture | `audit.log` |
| §3.2 mode auto-detection (6-rule first-match) | `yaml_field` | `return-contract.yaml mode` |
| §4 Wave 0 input_sha256 snapshot | `yaml_field` | `input-snapshot.yaml input_sha256.tasklist` |
| §4 Wave 0 input_drift guard | `yaml_field` | `return-contract.yaml input_drift_detected` |
| §4 Wave 0 alias-routing 0/1/2/3+ | `yaml_field` | `tier_decision.yaml t2_model_class_diversity ∈ {full, degraded}` |
| §4 Wave 0 vendor heterogeneity | `yaml_field` | `return-contract.yaml t2_vendor_diversity ∈ {multi, single}` |
| §4 Wave 1 zero-task guard | `yaml_field` | `return-contract.yaml coverage_undefined == true` |
| §4 Wave 1 coverage_undefined route | `yaml_field` | `return-contract.yaml coverage_pct == null AND tier_reached == 2` |
| §4 Wave 3 reviewer-brief packaging | `dir_count` | `<output>/reviewer-briefs/ min_files=N` |
| §4 Wave 5 sc-adversarial pre-invocation probe | `yaml_field` | `return-contract.yaml adversarial_unavailable` |
| §4 per-step audit emit | `yaml_list_contains` | `audit.log step rows` |
| §5.3 tier rubric rule fired | `yaml_field` | `tier_decision.yaml fired_rule_number` |
| §5.4 composite_score recording | `yaml_field` | `tier_decision.yaml composite_score AND per_signal_breakdown` |
| §10 deviation taxonomy = 4 categories | `yaml_list_contains` | `deviation-ledger.yaml deviation_class ∈ {authorized, necessary, drift, regression}` |
| §10.6 grounding-gaps parallel artifact | `file_exists` + `yaml_field` | `grounding-gaps.yaml hunk_ref AND needs_human_decision` |
| §11.0 sufficiency-conditional gates | (eval composition) | dimensions #1 / #4 / #5 sub-criteria |
| §11.3 calibrator disjoint-set | `yaml_field` | `reflection-card.yaml calibrator_model_class NOT IN reviewer_model_classes` |
| §11.5 citation-budget policy | `yaml_field` | `return-contract.yaml citation_budget_policy ∈ {full_reread, sampled}` |
| §12.5 falsifier T2-convergence-wrong-answer | `yaml_field` + composite | `return-contract.yaml regression_present AND convergence_score < 0.75` |
| §9.1 versioned return contract stability | `yaml_field` | `return-contract.yaml contract_version == "1.9.0"` |
| §6.1 step 5.6 reachability R7 field presence (UC-2) | `yaml_field` | `return-contract.yaml reachability_gate_ran AND reachability_skip_reason` |
| §6.1 step 5.6 unreachable → real-boot-proven Regression | `yaml_field` | `return-contract.yaml reachability_unreachable > 0 ⟹ reachability_real_boot_ran == true AND regression_present == true` |
| §6.1 step 5.6 unproven → Grounding Gap (annotated sink) | `file_exists` + `yaml_field` | `grounding-gaps.yaml row AND return-contract.yaml reachability_unproven > 0 AND needs_human_decision == true` |
| §6.1 step 5.6 --no-reachability telemetry-only skip | `yaml_field` + `regex_absent` | `return-contract.yaml reachability_skip_reason == "--no-reachability" AND reachability_gate_ran == false; no reachability Grounding Gap` |
| §6.1 step 5.6 spec-and-tasklist-absent telemetry-only skip | `yaml_field` | `return-contract.yaml reachability_skip_reason == "spec-and-tasklist-absent" AND reachability_gate_ran == false AND status != partial` |
| §6.1 step 5.6 semantic fallback advisory non-gating | `regex_absent` | `no reachability_unproven / Grounding Gap from semantic-only classification lacking durable_sink:/@sink` |
| §14.5.2 9-condition gate (11 atomic fields after a/b splits) | `yaml_field` (per condition) | `promotion-log.yaml gate_evaluation.*` |
| §14.5.5 cross-fs partial-state recovery | `path_exists` / `path_does_not_exist` + `yaml_field` | `promotion-checkpoint.yaml state` |
| §14.5.7 falsifier skeleton presence | `falsifier_skeleton_present` | `cases/falsifier-suite/T2-converges-on-wrong.yaml` |
| Adversarial delegation artifacts | `file_present + card_count` | `<output>/adversarial/merged-verdict.yaml` present with `merge_method: adversarial` AND `<output>/reviewer-cards/` count `>= --reviewers` (min 2, the §7.1 N=2 T2 floor) |
| Citation grounding (final report) | `citation_resolves` | `REPORT.md` |
| Recommendation actionability | `yaml_list_contains` | `recommendation-scrutiny.yaml decision` |
| Memory write optionality | `yaml_substring` | `telemetry memory_status` |

A protocol step that cannot map to at least one row here should be simplified or removed. The Testability Map is the manifest the eval workspace consumes; every row references a real protocol decision in §3-§14.5 (no orphan rows, no orphan decisions).

---

## 17.7 Kill List — Features Deliberately Excluded

Features considered and rejected, each with a why-rejected line and a what-replaces-it pointer.

1. **New `coverage-mapper` agent** — the coverage mapping logic is narrow enough to handle inline in Wave 1; a dedicated agent adds coordination overhead without sufficient complexity reduction. *Replaces with:* `requirements-analyst` (UC-1) + inline Wave 1B logic (UC-2). Extract only if eval shows Wave 1 inline logic is fragile.

2. **New `deviation-classifier` agent** — the 4-class taxonomy is a classification rule over commit messages and task logs, not a deep investigation. Inline is cheaper and more auditable. *Replaces with:* `refs/deviation-taxonomy.md` + `root-cause-analyst` per-card.

3. **Streaming / interactive reflection dialogue** — interactive Socratic probing is `sc:brainstorm`'s core value. sc:reflect is a batch review skill. Adding interactive dialogue would duplicate brainstorm's Wave 1 and dilute reflect's identity as a validation tool. *Replaces with:* `Skill sc-brainstorm-protocol` (upstream).

4. **Persistent deviation knowledge graph** — A memory file stores the last-pass summary. A full deviation graph with deduplication, temporal trending, and cross-project aggregation is a separate product, not a skill feature. *Replaces with:* `Write` to `docs/memory/reflect/deviation-patterns-{slug}.md` with 90-day TTL (§6.3).

5. **Multi-model fan-out in T1** — T1 is intentionally single-agent and cheap. Heterogeneous multi-model review is a T2/T3 feature. Running parallel models at T1 would violate the "quick first" contract that makes sc:troubleshoot's T1 effective. *Replaces with:* §5 rubric escalation path to T2.

6. **5th `unknown` deviation category in deviation-ledger** — Rejected because structural cleanliness requires the 4-category ledger to remain pure; insufficient-evidence findings route to a *separate* artifact (`grounding-gaps.yaml`) with required-field rigor. *Replaces with:* §10.6 Grounding Gaps parallel artifact.

---

## 18. Spec Reference

Full spec at `.dev/eval-workspaces/sc-reflect/SPEC.md` (authored alongside SKILL.md per skill-creator iteration-1). This SKILL.md is the working protocol; SPEC.md is the design rationale + acceptance criteria + iteration history.

---

## 19. v1.1 Deferred Hardening (INV-021 + INV-023)

Two HIGH invariants are deliberately deferred to a future v1.1 release. They are surfaced here so downstream consumers and meta-eval can track the gap.

### 19.1 INV-021 — Vendor heterogeneity v1.1 hardening

**v1.0 posture:** WARN + telemetry (`t2_vendor_diversity: single | multi`) + eval rubric dimension (≥2 vendors → +1.0; 1 vendor → 0.5). Warn-only. See §4 Wave 0 step 0.6 + §12.2.

**v1.1 candidate hardening:** if iteration-2 eval evidence shows convergence-on-wrong-answer cases correlate with single-vendor T2 (i.e., the `T2-convergence-wrong-answer` case fails more often when all reviewers are one vendor), promote single-vendor to a **BLOCK** with WARN before T2 runs unless `--allow-single-vendor` is set.

**Why deferred:** actually requiring cross-vendor would block most users today (who have only Anthropic aliases). The realistic v1 posture is data-collect via telemetry, then harden once evidence justifies the additional friction.

### 19.2 INV-023 — Sufficiency claim v1.1 hardening

**v1.0 posture:** the §11.0 sufficiency claim is **CONDITIONAL** on three gates (calibrator disjoint-set §11.3, ≥2 vendors §4 Wave 0 step 0.6, falsifier eval §12.5). The falsifier eval case ships in iteration-3 hardening; the conditional language is in §11.0. The **falsifier-suite skeleton ships in v1.0** (§12.5) — directory layout, grader hooks, and YAML shape are present from day-1; iteration-3 only populates the fixture content and promotes `status: skeleton-pending-iteration-3-fixture` → `status: active`.

**v1.1 candidate hardening:** based on first-run results of the `T2-convergence-wrong-answer` case across real eval runs:

- If the case passes ≥80% of runs: tighten language in §11.0 from "conditional" to "demonstrated under these gates."
- If the case fails ≥20% of runs: tighten the §11.3 disjoint-set rule from "degrade to non-disjoint" to "BLOCK at Wave 4" when calibrator class cannot be disjoint from reviewer classes.

**Why deferred:** v1 ships the falsifier eval case (operationalises the claim); v1.1 hardens based on the empirical record. Shipping unconditional sufficiency language in v1 without empirical evidence would be exactly the kind of self-confirming claim this protocol exists to prevent.

### 19.3 Auto-rollback of successful promotion (carryover from §14.5)

**v1.0 posture:** promotion-log preserves the inverse `mv` command but reflect never auto-executes it. Operator-driven rollback only.

**v1.1 candidate hardening:** if iteration-2 eval data shows >0 cases where a promotion was followed by a corrective rollback within 1 hour, add an automatic-rollback path triggered by a post-promotion `/sc:reflect --rollback-last <promotion-log-path>` invocation. Still gated on `confidence-calibrator` confirming the rollback rationale.

**Why deferred:** auto-rollback is dangerous without a clear decision rule for when it fires. v1 keeps the operator in the loop; v1.1 adds rollback only after the data shows a pattern.

### 19.4 Streaming per-task verdict emission (deferred P6)

**v1.0 posture:** `per_task_verdicts` array is emitted in the contract at end-of-run. No streaming.

**v1.1 candidate hardening:** if a real downstream consumer materializes that needs early-halt-on-systemic-failure for large (≥30-task) tasklists, add `<output>/streaming-verdicts.jsonl` emitted as each task verifies. New eval assertion `jsonl_line_count_equals_tasks` verifies streaming completeness.

**Why deferred:** the consumer doesn't exist yet. P1's `per_task_verdicts` array gives end-of-run consumers everything they need. Per spec discipline, don't ship a producer without a known consumer.

### 19.5 Cross-tasklist deviation-pattern memory (deferred P8)

**v1.0 posture:** §17 commits to per-project memory files with 90-day expiry for deviation patterns. Scope is per-project, not per-template or per-agent.

**v1.1 candidate hardening:** extend the memory namespace to `reflect/cross-tasklist-patterns/<template-slug-or-agent-id>.md` so recurring patterns across tasklists generated from the same template (or executed by the same agent) surface in subsequent reflect runs.

**Why deferred:** speculative — the existing per-project bucket is sufficient until pattern-recurrence is demonstrated by real data. Adding cross-template/cross-agent scoping is a generalization for a problem that hasn't been demonstrated to exist.
