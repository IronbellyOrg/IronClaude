# Diff Analysis: review-card Comparison (plan TASK-WF-issueSummary-20261203-223214)

## Metadata
- Generated: 2026-12-03T22:58:00Z
- Variants compared: 2 (variant-1 = reviewer-1 card, haiku alias; variant-2 = reviewer-2 card, opus alias)
- Total differences found: 17
- Categories: structural (3), content (8), contradictions (2), unique (4), shared assumptions (4)
- Mode: A (compare existing files). Focus: correctness, coverage, deviation-classification. Depth: standard.
- Extra diff point supplied by the caller (independent blind calibrator): candidate "Task 1 acceptance bans the word interrupt but SKILL.md:105 already has it" (same defect as variant-1 F1). Recorded as C-001 and verified by the orchestrator by Read (see Orchestrator verification notes).

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Findings count and shape | 2 findings (F1, F2), both Blocking (Decision); 3 "checked and found sound" candidates folded in as C1 and C3 | 2 Blocking (R2-1, R2-2) plus 5 Notes (R2-3 to R2-7); 7 findings in one table | Medium |
| S-002 | Deviation classification section | Has a "Deviations" section that classifies each finding (F1 Regression HIGH, F2 Drift MEDIUM) | No deviation classification; only grade labels | Medium |
| S-003 | Self-confidence and tooling statement | 0.94, no statement of index state | 0.82, states code index stale and Read/Grep/Glob only | Low |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|--------------------|--------------------|----------|
| C-001 | Task 1 acceptance "no word interrupt" in SKILL.md (plan:35) | Raised as F1, Blocking (Decision): the AC cannot coexist with SKILL.md:105 and check_text_rules | Not raised. States Task 1 leaves check_text_rules satisfied (the edit is) but does not read the AC sentence literally | High |
| C-002 | Task 5 last AC, `git status --short` lists only planned paths (plan:87) | F2, Blocking (Decision), marked INFERRED; fix: compare against the starting status | R2-2, Blocking (Decision), marked INFERRED; names `.dev/issues/787/` (8 files) and the reflect folder; fix: `git status --short -- src tests` | High |
| C-003 | Task 5 negative tests for worker-stop, terminal send, run-create without a row (plan:82) | Not raised; says deny list "documented in Constraints" sound | R2-1, Blocking (Decision): fixtures have no table row so the allowed-table check raises first and the tests pass even with no deny branch | High |
| C-004 | "A thirteenth table row added" (plan:72) | "Checked and found sound" (C1): wording clarification only | R2-3 Note: test must add 11 rows | Low |
| C-005 | WORKER_ACTOR_RE defined only by example phrases (plan:59) | "Checked, not a confirmed defect" (C3) | R2-4 Note: Task 3 "passes on the real skill" catches a loose regex | Low |
| C-006 | Rule for where command words stop (plan:46) | Not raised | R2-5 Note: token after worker-start is a backtick-comma; loader has `2>/dev/null`; positive test with exact tuples forces correctness | Low |
| C-007 | Coverage matrix of the source | Not raised (reviewer 1 says reduced scope preserved) | R2-6 Note: "coverage matrix omits 3 requirement-bearing parts of the source; the plan covers all three" | Low |
| C-008 | Blanket `terminal send` rejection vs source "terminal send to a worker" | Found sound; documented in Constraints | R2-7 Note: stricter than source, plan states the choice | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Does Task 1 as written pass the existing skill-text tests? | No: AC bans "interrupt" while check_text_rules requires "Interrupt a worker" in Will Not Do | Yes: check_text_rules and check_boundaries "remain satisfied by the planned edit" | High |
| X-002 | Are the Task 5 negative tests adequate for the deny list? | Implicit yes (Task 5 not criticised beyond the git status AC) | No: three of the seven fixtures cannot prove the deny branch | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|-----------------|
| U-001 | 1 | F1 interrupt AC defect, with the line pairs (SKILL.md:105, test lines 234-243, command test 83-90) | High |
| U-002 | 2 | R2-1 deny-list tests are not discriminating; names the fix options (call check_orca_deny directly, add a table row, or match the message) | High |
| U-003 | 1 | Deviation classification (Regression / Drift) with severity per finding | Medium |
| U-004 | 2 | Checked-sound list verifying existing checks, readers and the lowercase-orca hit list (4 files) with line numbers | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|-----------|------------------|--------|--------|
| A-001 | The grading rule "a wrong acceptance check blocks" applies to an acceptance check that fails because of the starting environment (untracked folders), not only to text defects | C-002 (both cards grade it Blocking (Decision)) | Decides Blocking vs Medium for C-002 | UNSTATED, promoted |
| A-002 | `check_orca_deny` is reached only through `check_orca_commands`, after the allowed-table check (plan:59 "call it from check_orca_commands") | C-003 and the Task 5 fixture list | Decides whether C-003 is real | UNSTATED, promoted |
| A-003 | A grep for the word "interrupt" in SKILL.md (plan:35) is meant literally and runs over the whole file including Will Not Do | C-001 | Decides whether C-001 is real | UNSTATED, promoted |
| A-004 | Both cards read the plan at the state of this worktree (HEAD d06928211), which is the same commit the source says it was checked against | all points | None if true | STATED (source.md:16) |

## Summary
- Total structural differences: 3
- Total content differences: 8
- Total contradictions: 2
- Total unique contributions: 4
- Total shared assumptions surfaced: 4 (UNSTATED: 3, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, C-003, X-001, X-002

## Orchestrator verification notes (read-only checks made before the debate)
- Read `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`: line 105 is "- Interrupt a worker or answer any of its permission prompts." under `## Will Not Do`.
- Read `tests/skills/test_coordinator_protocol.py`: `check_text_rules` lines 229-244 require "Interrupt a worker" in Will Not Do and ban the word only outside that section; `tests/commands/test_coordinator_command.py:83-90` `check_boundaries` requires the skill's Will Not Do bullets to equal the command's.
- Plan lines 35 and 87 read as quoted by both cards. `git status --short` at the start shows three untracked folders: `.dev/issues/787/`, `.dev/reflect/pre-issueSummary-20261203224736/`, `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-223214/`.
- Lowercase `orca` hits in the skill folder: SKILL.md:61, refs/start-worker.md:6, refs/watch.md:6, scripts/load-guide.sh:17 (plus capitalised or path forms that the Task 2 regex excludes).
