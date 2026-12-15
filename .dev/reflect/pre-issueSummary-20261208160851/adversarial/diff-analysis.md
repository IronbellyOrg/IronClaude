# Diff Analysis: UC-1 reviewer-card Comparison

## Metadata
- Generated: 2026-12-08T16:16:30Z
- Variants compared: 3
  - Variant 1 = `reviewer-1-card.md` (persona analyzer, model class sonnet, calibrated confidence 0.80; self 0.82)
  - Variant 2 = `reviewer-2-card.md` (persona qa, model class haiku, calibrated confidence 0.82; self 0.94)
  - Variant 3 = `reviewer-3-card.md` (persona refactorer, model class opus, calibrated confidence 0.77; self 0.82; calibrator class is also opus, so calibrator diversity is degraded for this card)
- Plan under review: `.dev/tasks/to-do/TASK-WF-issueSummary-20261208-160723/TASK-WF-issueSummary-20261208-160723.md` (spec `source.md` in the same folder)
- Focus: correctness, coverage, deviation-classification
- Total differences found: 22
- Categories: structural (3), content (8), contradictions (4), unique (9), shared assumptions (3, all UNSTATED and promoted)

Orchestrator pre-check (read-only, before the debate): the plan's grep at plan line 31 was run on this checkout and returns hits at `tests/paid/test_harness.py:1606,1686,1769,1770,1786,1962,2003,2097,2120`, `tests/paid/test_terminal_asks_real.py:152`, `tests/skills/test_confirmation_channels.py:125,240`, plus binary `__pycache__` matches. C4's capture calls sit at `tests/paid/test_terminal_asks_real.py:508-510` (after the assertion at 504) and `:544` (after the assertions at 522-543). `print_relay` is called only at `:164`, after both witnesses. The suite's `work` folder (ledger `asks.json`) is `tmp_path_factory.mktemp("paid-work")` (`test_terminal_asks_real.py:72`); evidence comes from `IRONCLAUDE_PAID_EVIDENCE` (`:68-70`). Advocates must still re-Read these lines themselves.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|------|-----------|-----------|-----------|----------|
| S-001 | Sections | Findings, "Checked and found sound", Coverage verdicts | Findings, Coverage verdicts | Findings, Answers (sizing, order, scope, coverage) | Low |
| S-002 | Severity vocabulary | CRITICAL/MAJOR/MEDIUM/NOTE plus blocking flag with class (Decision/Missing) | Deviation taxonomy (Drift) plus MAJOR plus blocking flag | CRITICAL/MAJOR/MINOR/NOTE plus a separate "Medium" grade | Medium |
| S-003 | Finding count and granularity | 7 findings | 3 findings | 8 findings | Low |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|-------|-----------|-----------|-----------|----------|
| C-001 | Free-gate grep at plan line 31 / criterion line 36 | F1 CRITICAL blocking (Decision): hits on `delivery_seconds` and pin tests; fix: drop the name, scope to `tests/paid/*.py` minus `test_harness.py`, or rely on pin tests | F1 MAJOR blocking (Decision): hit at `test_harness.py:1606`; fix: check definitions and calls only | F1 CRITICAL blocking (Decision): adds `relay_counts` hits in `tests/skills/test_confirmation_channels.py:125,240`; fix: `def`-only grep, pin tests, or list expected hits | Low |
| C-002 | Task 1 criterion 2 requires C4-only files unconditionally (plan line 37) | F2 MAJOR blocking: `titles/at-end-*` at 544 after assertions 525-543; `relay-messages.txt` only after both witnesses (`:164`) | F2 MAJOR blocking: also the free-gate-stop branch leaves no `run-1.log` that Task 2 then reads | F2 MAJOR blocking: all four capture paths only inside C4 (504, 508-510, 522-545); passing would need a forbidden rerun for captures | Low |
| C-003 | Task 4 ignores `attempt-2/` captures (plan lines 46, 70) | F4 MAJOR, not blocking | F3 MAJOR, blocking (Missing): U3 decision omits valid captures | F4 MAJOR, Medium (conditional) | High |
| C-004 | Task 3 asks for values the run does not save (plan line 59) | F3 MAJOR blocking (Missing): row `delivery`/`receipt` only in assertion messages; ledger in temp dir; V2 push `type` not saved (only `push_seconds`); V3 not fillable; no fallback | (not raised) | F5 MINOR, Medium: ledger-row witness and V3 not recorded; fix: copy `asks.json` or say "not recorded" | High |
| C-005 | Coverage verdicts | INF-001..004 covered; INF-002 weakened by F1, F2, F4; INF-003 rests on F3 | INF-005, 006, 008 covered; INF-007 partial; INF-001 constraint-only | INF-002 partial (F1); INF-004, INF-008 covered | Medium |
| C-006 | Best-practice grade | 3/5 | 3/5 | 3/5 | Low |
| C-007 | Overall verdict | no explicit verdict word; three blocking findings | FAIL | FAIL (two blocking) | Low |
| C-008 | Sweep capture writes outside `./artifacts/` (`harness.py:702`) | F7 NOTE | (not raised) | F6 NOTE, adds `.gitignore:256` | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Variant 3 Position | Impact |
|---|-------------------|--------------------|--------------------|--------------------|--------|
| X-001 | Blocking status of the attempt-2 capture gap | "not blocking" (F4) | "blocking (Missing)" (F3) | "Medium (conditional)" (F4) | Medium |
| X-002 | Blocking status of the unsaved Task 3 values | "blocking (Missing)" (F3) | silent | "Medium (not blocking)" (F5) | Medium |
| X-003 | INF-002 coverage | "covered ... but weakened" | (not graded) | "partial" | Low |
| X-004 | Severity label of the free-gate defect | CRITICAL | MAJOR | CRITICAL (all agree it blocks) | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | Variant 1 | F5: per-attempt vs cumulative cost is ambiguous because `IRONCLAUDE_PAID_SPENT_*` carry-over enters `total_usd` (`harness.py:726-730,752`) | Medium |
| U-002 | Variant 1 | F6: the gate outcome set (plan line 70) is not closed over design 5.6 (complete capture, title prefix lost) | Medium |
| U-003 | Variant 1 | "Checked and found sound" list of verified plan citations and budget names | Medium |
| U-004 | Variant 2 | Free-gate-stop branch: Task 2 reads a `run-1.log` that may not exist; Task 1 criterion 2 is unconditional | Medium |
| U-005 | Variant 2 | INF-007 partial: preservation of settlement, option order, duplicate and concurrency checks is only indirectly checked | Medium |
| U-006 | Variant 3 | F3: design 8.5 lists "one paid rerun" as a decision the implementer may not change; Task 2's attempt 2 and `tests/paid` edits have no named approver or PR landing route | High |
| U-007 | Variant 3 | F7: `pytest tests/paid --collect-only -q` lists every test in `tests/paid`, not seven paid cases | Medium |
| U-008 | Variant 3 | F8: Task 2 names three helper callers as if the fix target were known | Low |
| U-009 | Variant 3 | Sizing and dependency-order answer (8-hour estimate, no forward dependency) | Low |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | C-003, C-002 (all treat halts and FAILs as separable) | A stop-rule halt (HarnessError, BudgetStop, Opus id, unknown cost) can be told apart from an assertion FAIL from `run-1.log` and the case JSON, so Task 2's "halt vs finding" split is executable | UNSTATED | Yes |
| A-002 | C-001 (all three call the grep blocking) | The executor applies acceptance criterion line 36 literally ("no hit") and has no licence to judge expected hits harmless | UNSTATED | Yes |
| A-003 | C-001, C-002 (all grade a broken acceptance check "Decision" blocking) | An acceptance check that a correct execution cannot meet changes a named decision (paid run starts / Task 1 passes), so it is blocking under the merge rule rather than medium | UNSTATED | Yes |
| (not promoted) | C-002 | C4 can record a legitimate FAIL in this run | STATED (Variant 3: "as in the prior record") | No |
| (not promoted) | C-004 | `suite.work` is a pytest temp folder outside the evidence folder | STATED (Variant 1, Variant 3) | No |

Promoted [SHARED-ASSUMPTION] points:

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | Halt vs FAIL is distinguishable from the run's output | C-002, C-003 | Medium | Open for debate |
| A-002 | Criterion line 36 is applied literally | C-001 | High | Open for debate |
| A-003 | A check a correct run cannot pass is "blocking" under the merge rule | C-001, C-002 | High | Open for debate |

## Taxonomy tags (for the debate)

L1 surface: S-001, S-003, C-006, C-008, X-004. L2 structural: S-002, C-005, C-007, X-003, A-003. L3 state mechanics (guard, boundary, state, validation rule): C-001, C-002, C-003, C-004, X-001, X-002, A-001, A-002.

## Summary
- Total structural differences: 3
- Total content differences: 8
- Total contradictions: 4
- Total unique contributions: 9
- Total shared assumptions surfaced: 5 (UNSTATED: 3, STATED: 2, CONTRADICTED: 0)
- Highest-severity items: C-003, C-004, U-006, A-002, A-003
- Convergence denominator (S + C + X + A): 3 + 8 + 4 + 3 = 18
