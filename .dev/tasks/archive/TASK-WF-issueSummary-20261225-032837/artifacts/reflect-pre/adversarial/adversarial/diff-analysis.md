# Diff Analysis: reviewer card Comparison

Variant 1 is the analyzer card (`variant-1-original.md`, sonnet:analyzer, 6 findings). Variant 2 is the qa card (`variant-2-original.md`, haiku:qa, 1 finding). Both review the same plan (`TASK-WF-issueSummary-20261225-032837.md`, called "the plan") against the same spec (`source.md`). The comparison is about which findings are true and how each must be graded, not about prose.

## Metadata
- Generated: 2026-12-25T03:47:12Z
- Variants compared: 2
- Total differences found: 19
- Categories: structural (2), content (8), contradictions (1), unique (5), shared assumptions (3)
- Focus areas: correctness, coverage, deviation-classification

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Size of the findings block | 6 findings (F1 to F6), three graded blocking | 1 finding (F1), not blocking | Low |
| S-002 | What the citations point at | Plan lines and one spec line; the repository files are named only inside the claim text | The review's own coverage matrix (`artifacts/coverage-union.json`), given the role "plan", plus plan and spec lines | Medium |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|-------------------|-------------------|----------|
| C-001 | Overall result of the review | Three blocking findings, so the plan fails | No blocking finding, so the plan passes with a note | High |
| C-002 | The allowed-commands table grows from three rows to six | F1, CRITICAL, blocking: `tests/skills/test_coordinator_decide_step.py` line 111 asserts three rows, no task edits that file, and Task 4 requires it to pass | Not raised | High |
| C-003 | The "Not in the block yet" section of the result reference file | F2, MAJOR, blocking: the kept second sentence "Do not add either one before those issues land." still makes the Run id field wait for issue 786, against the acceptance check of plan line 82 | Not raised | High |
| C-004 | Other user guides that say only the first step is built | F3, MAJOR, blocking: `docs/user-guide/flags.md` line 323 and `docs/user-guide/orchestrator-mode.md` line 105 stay wrong and Task 6 forbids changing them | Not raised | High |
| C-005 | The quoted command-file sentence | F4, MINOR: the guide quotes "Wave 0 is built." but the command file reads "Wave 0 is built: it reads ..."; Task 6's fallback covers it | Not raised | Low |
| C-006 | First start against resume in the Run rule step | F5, MINOR: no way given to tell a first start from a resume; always rebinding is safe | Not raised | Low |
| C-007 | How the proxy port is read | F6, MINOR: the rule says where the port comes from but not how the coordinator reads it | Not raised | Low |
| C-008 | Task labels in the review's coverage matrix | Not raised | F1, MINOR: two rows (INF-015, INF-022) are matched to the wrong task; nothing about the build changes | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|-------------------|-------------------|--------|
| X-001 | Can every acceptance check named in the plan pass when the plan is followed as written? | No. F1: "Task 4's required pass of that file cannot happen." | Yes, by implication. Its only finding says "This is a mapping-only error, not missing implementation", and its narrative card says "no blocking implementation omission". | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | Variant 1 | F1: an existing test that the plan makes fail and no task edits | High |
| U-002 | Variant 1 | F2: a kept sentence that contradicts the rewritten one beside it | High |
| U-003 | Variant 1 | F3: two more user guide files with the statement Task 6 corrects | Medium |
| U-004 | Variant 1 | F4, F5, F6: three small gaps in wording | Low |
| U-005 | Variant 2 | F1: two wrong task labels in the review's coverage matrix | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | Both cards grade "blocking" by one rule (a fix would change what is built or what a named check accepts), but neither states the rule it used | Both cards carry a `blocking` flag on every finding and neither disputes the other's flags | High: C-004 turns on it | UNSTATED, promoted |
| A-002 | The state of the repository files stays as the plan's line numbers describe it between tasks (Task 4 cites lines of the skill file that Task 2 has already moved by inserting a section) | Neither card questions the line numbers in Tasks 4 to 6 | Medium: a guard on which row or sentence a later task edits | UNSTATED, promoted |
| A-003 | No test outside the files named in the plan pins text that Tasks 2, 4, 5 and 6 rewrite (a validation rule that would fail after the build) | Variant 1 found one such test (F1) and says for F3 "No test found pins either sentence"; Variant 2 reports no failing check at all; neither ran the tests | High: a second unlisted test would be a second blocker | UNSTATED, promoted |

## Summary
- Total structural differences: 2
- Total content differences: 8
- Total contradictions: 1
- Total unique contributions: 5
- Total shared assumptions surfaced: 3 (UNSTATED: 3, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, C-003, C-004, X-001

## Debate level of each point

| Level | Points |
|---|---|
| L1 (wording and labels) | S-001, C-005, C-008 |
| L2 (structure) | S-002, C-001, C-004, C-007, X-001, A-001 |
| L3 (state, guards, validation rules) | C-002, C-003, C-006, A-002, A-003 |

Similarity check: 19 differences over 7 findings is far above the 10% line, so the debate runs.
