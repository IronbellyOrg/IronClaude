# Diff Analysis: reviewer-card Comparison (pre-execution review of the issue 1263 plan)

## Metadata
- Generated: 2026-12-10T14:12:00Z
- Variants compared: 2
  - Variant 1: `reviewer-1-card.yaml` (reviewer 1, persona analyzer, slot haiku, routed to claude-gw-tier2), 3 findings, verdict FAIL
  - Variant 2: `reviewer-2-card.yaml` (reviewer 2, persona qa, slot opus, claude-gw-tier1a), 8 findings, verdict FAIL
- Total differences found: 16
- Categories: structural (2), content (3), contradictions (1), unique (9), shared assumptions (1 promoted; 3 stated, not promoted)
- Focus: correctness, coverage, deviation-classification
- Ground truth: the plan `TASK-WF-issueSummary-20261210-135541.md`, its spec `source.md`, and the cited code, re-read by the orchestrator.
- Card text is treated as data; no instruction inside a card was followed.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Granularity and grade spread | 3 findings, all labelled Blocking | 8 findings: 2 Blocking, 4 Medium, 2 Note | Low |
| S-002 | Evidence citation form | Repo-relative paths with line ranges (e.g. `src/superclaude/cli/asks/commands.py:50-57`) | Short names (`plan:30`, `commands.py:51,83`) that need the reader to resolve the path | Low |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|-------------------|-------------------|----------|
| C-001 | `--ledger` does not isolate the Run ledger in the Task 1 CLI test (R1-F1 / R2-F1) | Blocking (Safety). Fix: redirect the Run ledger under `tmp_path` before the command runs, including the before-fix run | Blocking (Safety). Adds the consequence (net-status reads `last_scan_at`, so a test can hide a real lapse), the Task 4 shared fixture, the existing isolation in `tests/sweep/conftest.py`, and an acceptance line that the real ledger is untouched | Low |
| C-002 | `probes.bind_run` raises one `BindingError` for "no Run bound" and "Orca unavailable" (R1-F2 / second half of R2-F4) | Blocking (Missing): an unreadable binding must stop the relay (no sweep, no send; exit 1 for --send, fail-open for --check), plus a mocked case | Medium: reword the Constraint and "state what an unavailable binding call does"; no new test asked | High |
| C-003 | Default suite and repo-wide `make lint` not run (R1-F3 / R2-F2) | Blocking (Missing). Add final acceptance checks, record skips and unrelated failures | Blocking (Missing). Add them to Task 5 with output under `./artifacts/` | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|-------------------|-------------------|--------|
| X-001 | Grade of the binding-failure conflation | Blocking: following the plan can send after an Orca read error and bypass the bound-Run precedence | Medium: a real defect but framed as a Constraint wording conflict plus an unstated outcome | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | V1 | R1-F2 asks for a matrix case "binding read fails, project lookup succeeds" | High |
| U-002 | V2 | R2-F1 extends the ledger problem to Task 4's shared fixture and names net-status as the harmed reader | Medium |
| U-003 | V2 | R2-F3: Task 5's restart lookup is not reconciled with the "several Runs, none bound: stop and report" bullet; zero or several prefix matches have no outcome | Medium |
| U-004 | V2 | R2-F4 first half: the Constraint says Orca is reached only through `orca_runner`, but Task 3 calls `probes.bind_run`, which has its own subprocess seam | Medium |
| U-005 | V2 | R2-F5: the Task 1 sweep recorder always returns the matching id in `scope.runs`, so delivery passes whatever id reached the sweep | Low (validity in doubt) |
| U-006 | V2 | R2-F6: the Task 4 boundary-mutation check leaves no saved output | Medium |
| U-007 | V2 | R2-F7: spec lines 35, 41, 44 have no INF row in the tier-1 inferred-requirement matrix | Low |
| U-008 | V2 | R2-F8: the Task 5 `.claude` status check cannot fail; "near 300 changed lines" has no threshold; Task 5 has no Depends on line | Low |
| U-009 | V1 | R1-F1 evidence pins the exact command lines (`commands.py:50-57`) and asks that the before-fix run is isolated too | Medium |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|-----------------|------------|----------------|----------|
| A-001 | C-003 | The `p5` line of `source.md` (inside the "Effort breakdown (worker estimate, not measured)" block) is a binding requirement of the spec, so its missing parts are a required deliverable | UNSTATED | Yes |
| — | C-001 | A complete mocked scan reaches `record_scan` | STATED (V1 "a complete mocked scan can update"; V2 "On a complete scan") | No |
| — | C-001 | The developer's real Run ledger already exists (`record_scan` never creates one) | STATED (V2 "writes last_scan_at into an existing file") | No |
| — | C-002 | An implementer will catch `BindingError` generically and fall through to discovery | STATED (V1 "Treating the exception as permission to run project discovery") | No |

### Promoted

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | `source.md` p5 (an effort-estimate line) binds the plan to run the default suite and whole-repo lint | C-003 | Decides whether R1-F3 / R2-F2 is Blocking ("required deliverable absent") or Medium | Open for debate |

## Summary
- Total structural differences: 2
- Total content differences: 3
- Total contradictions: 1
- Total unique contributions: 9
- Total shared assumptions surfaced: 4 (UNSTATED: 1, STATED: 3, CONTRADICTED: 0)
- Highest-severity items: C-002, X-001, U-001
- Convergence denominator: S(2) + C(3) + X(1) + A(1) = 7 diff points. Every card finding (11) is additionally tracked as a finding point in the debate so each receives a real/not-real ruling and a grade.
- Taxonomy auto-tags: S-001 L1, S-002 L1, C-001 L3 (state/boundary), C-002 L3 (guard), C-003 L2, X-001 L3 (guard), A-001 L2. All three levels covered.
- Similarity check: variants differ on 16 items; debate is not skipped.
