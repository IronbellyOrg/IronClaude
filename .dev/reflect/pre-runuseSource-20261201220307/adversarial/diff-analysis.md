# Diff Analysis: reviewer-card Comparison (UC-1 pre-execution review of the run-use test plan)

## Metadata
- Generated: 2026-12-01T22:12:00Z
- Variants compared: 2 (variant-1 = reviewer 1, analyzer, opus class, 10 findings; variant-2 = reviewer 2, qa, haiku class, 2 findings)
- Total differences found: 17
- Categories: structural (1), content (11), contradictions (2), unique (10, listed for reference, not debate points), shared assumptions (3 promoted)
- Debate points (S + C + X + A): 17
- Note: the two cards carry complementary persona slices by design (analyzer: root cause and deviation; qa: coverage and acceptance). Contributions that exist in only one card are therefore expected and are not contradictions.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Level |
|---|---|---|---|---|---|
| S-001 | Card layout | Findings table with 10 rows, 4 claim verdicts (C-01 to C-04), Checked, Risks | Findings table with 2 rows, 6 claim verdicts (C-05 to C-10), Checked with a FAIL verdict line, Risks | Low | L1 |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity | Level |
|---|---|---|---|---|---|
| C-001 | Task 3 `_check_procedure` (the line check for `env -i`) | F1 Blocking (Decision): the check is too strict and fails on a correct procedure; fix by limiting it to fenced code lines | F1 Blocking (Missing): the check is too weak; it does not require the two guard commands (`orca status --json`, `run-list --json`) | High | L3 |
| C-002 | The guard step | F2 Medium: the guard cannot pass before the second runtime exists, so the order in the procedure is wrong as written | F1: the guard body is not tested at all, only its heading | High | L3 |
| C-003 | Which verbs count as mutating | F3 Medium: list omits `check --ack`, plain `check`, `terminal create`, `task-create`, Run close | Not examined | Medium | L3 |
| C-004 | Live Run ids "must not appear" | F4 Medium: test checks only that the ids are present, so a procedure that tells the reader to use them would pass | F1 text and F2 mention "forbidden-id wording" as a source requirement missing from the matrix | Medium | L3 |
| C-005 | Coverage matrix completeness | Not examined | F2 Medium: the 31 matrix rows omit several requirement-bearing clauses; the plan carries most of them | Medium | L2 |
| C-006 | T1 claim C-05 (7 matcher misses) | Not examined | Refined: all seven are covered by the plan in other words, but "no source requirement absent" overlooks the guard-check gap | Low | L2 |
| C-007 | Step count in Task 1 | F7 Note: "eight steps" is wrong, the list has seven | Not examined | Low | L1 |
| C-008 | Result-file `Verdict:` handling | F5 Medium: Task 2 allows more than one `Verdict:` mention while Task 4 requires exactly one | C-06 refined: blank fields are fine for NOT RUN; no verdict-line check | Medium | L2 |
| C-009 | Task 6 index placement and dependencies | F10 Note: the list sits under a section labelled "Design Notes (5.0.0)" | Checked: Task 6's test command uses work from Tasks 3 to 5 without listing them as dependencies, but sequential order makes it work | Low | L1 |
| C-010 | T1 claim C-04 (stale runtime-id literal) | Refined to Note: the guard also checks the data path and the Run ids | Not examined | Low | L3 |
| C-011 | Where the new test file lives (T1 claim C-08) | Not examined | Refined: the source itself suggests `tests/skills/`, no change | Low | L1 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|---|---|---|---|
| X-001 | Grade of "a deterministic check is weaker than the source requires" | F4 (the "must not appear" wording is not tested) is Medium because Task 1's acceptance check still requires the wording | F1 (the guard commands are not tested) is Blocking (Missing) although Task 1 acceptance criteria also name the guard step | High: the same kind of defect is graded Medium in one card and Blocking in the other; the final grade decides whether the plan passes |
| X-002 | Scope of F2 of variant 2 | n/a | F2 is graded Medium and located in `coverage-matrix.json`, a Wave 1 artifact of the review, not in the plan | Medium: if the matrix is not part of the plan, the finding is about the review's own tooling and no plan text changes when it is corrected |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | 1 | F1: names the repo's own fix, `_fenced_lines` in `tests/docs/test_release_procedure.py:55` | High |
| U-002 | 1 | F2: guard-before-serve ordering | Medium |
| U-003 | 1 | F3: live-drain risk of `check --ack` run from the live session | Medium |
| U-004 | 1 | F4: presence-only check of the four live ids | Medium |
| U-005 | 1 | F5: `Verdict:` single-line conflict | Medium |
| U-006 | 1 | F6: pid selection for cleanup (tagged [INFERRED]) | Low |
| U-007 | 1 | F8, F9: unverified `deliveryId` null, sentence-splitting risk (both [INFERRED] Notes) | Low |
| U-008 | 1 | Check that the contract sentence Task 4 pins exists on line 94 | Medium |
| U-009 | 2 | F1: guard commands not required by any assertion | High |
| U-010 | 2 | Task 6 dependency observation; `src/superclaude/skills/sc-implement-protocol/SKILL.md:115` sequential-order rule | Low |

## Shared Assumptions

| # | Agreement source | Assumption | Classification | Promoted |
|---|---|---|---|---|
| A-001 | Both cards audit the plan's tests as text-pattern checks on a Markdown procedure | A text-pattern check on the procedure document is an adequate deterministic stand-in for the safety content of a procedure that will later be run by hand | UNSTATED | yes |
| A-002 | Both cards list the runtime-isolation premise as unverified | The isolation of the second runtime (`ORCA_USER_DATA_PATH` selects a separate runtime) is outside what this plan can prove | STATED (both "Risks not covered") | no |
| A-003 | Both cards grade by consequence | The Decision, Missing and Safety definitions of "blocking" given in the briefs are the right grading rule for the plan; neither card questions them | UNSTATED | yes |
| A-004 | Both cards treat the source as complete | The source (`source.md`) lists every requirement; neither card asks whether the source itself omits a needed check (for example, who confirms the live `run-list` before and after) | UNSTATED | yes |

## Summary
- Total structural differences: 1
- Total content differences: 11
- Total contradictions: 2
- Total unique contributions: 10
- Total shared assumptions surfaced: 4 (UNSTATED: 3, STATED: 1, CONTRADICTED: 0); promoted as debate points: A-001, A-003, A-004
- Highest-severity items: C-001, C-002, X-001
