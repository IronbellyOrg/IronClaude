# Diff Analysis: reflect reviewer-card Comparison (second review of the issue 618 plan)

## Metadata
- Generated: 2026-12-22T03:27:00Z
- Variants compared: 2 (V1 = variant-1-original: reviewer 1, analyzer lens, haiku class, calibrated C 0.69; V2 = variant-2-original: reviewer 2, qa lens, opus class, calibrated C 0.80)
- Total differences found: 22 (plus 2 promoted shared assumptions)
- Categories: structural (3), content (15), contradictions (4), unique (7), shared assumptions (3 listed, 2 promoted: A-001, A-002)

Both cards audit the regenerated plan (`.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-030727/TASK-WF-designSpecRev1-20261222-030727.md`, cited as `plan:N`, 238 lines) against its spec (`source.md` in the same folder, cited as `spec:N`, 213 lines). They agree that the first review's findings are mostly resolved and that the plan contradicts itself on staging (`plan:28` against `plan:59`). They differ on how many further defects exist (3 rows against 14) and on the grade of two findings.

Facts checked for this analysis (live files, read in this run): `plan:28` says "No task stages or commits anything" and `plan:59` runs `git add scripts/ruff.sh`; `plan:164` is `Depends on: Task 1` while `plan:174` runs `scripts/ruff.sh`; `plan:218` limits the changes of Task 11 to seven paths, `plan:221` writes `./artifacts/t11-vg4-forms.log` and `plan:229` says the decision record is "in this package"; `plan:221` says the VG-4 item is "on line 356" of the pr-submit `SKILL.md`, a file that Task 11 reformats (`plan:212`).

## Structural Differences

| # | Area | V1 | V2 | Severity |
|---|------|----|----|----------|
| S-001 | Section set | Header, Deviations table, Adherence summary (with the 11 earlier findings), Notes | Same four, plus a row-by-row map of the 14 verification rows of spec section 9 | Low |
| S-002 | Size and grading detail | 3 rows: 2 Blocking, 1 Note | 14 rows: 2 Blocking, 9 Medium, 3 Note | Medium |
| S-003 | Calibration block | C 0.69 (risk coverage 0.55, actionability 0.55) | C 0.80 (actionability 0.62) | Low |

## Content Differences

| # | Topic | V1 approach | V2 approach | Severity |
|---|-------|-------------|-------------|----------|
| C-001 | Staging contradiction, `plan:28` against `plan:59` | Blocking (Decision) | Blocking (Decision); proposes an exception sentence at `plan:28` | Low (agreed on the defect; grade disputed by the calibrator as overstated) |
| C-002 | Task 11's seven-path check against its evidence log (`plan:218`, `plan:221`) | Blocking (Decision): the log is not one of the seven paths | Medium (row 7): the log path `./artifacts/...` is ambiguous and could land in the root `artifacts/` folder | High |
| C-003 | Task 8 dependency line (`plan:164`, `plan:174`) | Note | Medium | Low |
| C-004 | Task 11 finds the VG-4 item "on line 356" after reformatting `SKILL.md` (`plan:221`, `plan:212`) | not raised; B4 marked resolved | Blocking (Decision): the reformat moves the line | High |
| C-005 | Task 5's hook check on `tests/cli/eval/test_ban_import_rule.py` that Task 6 edits (`plan:123`, `plan:130`) | not raised | Medium | Medium |
| C-006 | The "no letter Z" stderr check against random temporary directory names (`plan:62`) | not raised | Medium | Medium |
| C-007 | The shellcheck fallback command `uvx shellcheck-py ...` (`plan:66`) | not raised | Medium | Medium |
| C-008 | Expected observation "log shows ruff 0.17.7" against spec:193 and the missing "green" (`plan:229`, `plan:235`) | not raised | Medium | Medium |
| C-009 | No `ruff check` on the two edited test files; `import sys` left unused (`plan:136`, `plan:144`) | not raised | Medium | Medium |
| C-010 | Spec rules with no check: no env override, writes nothing, no Markdown exclude (`plan:157`, spec:39, spec:46, spec:15) | not raised | Medium | Medium |
| C-011 | No method for the "clean copy of origin/integration" (`plan:223`) | not raised | Medium | Medium |
| C-012 | Documentation-file count three, not four (`spec:212`, `spec:16`) | not raised | Note | Low |
| C-013 | Missing-uvx PATH setup omits `bash` (`plan:64`) | judged not a defect | Note | Low |
| C-014 | README line numbers can shift (`plan:197`, `plan:202`) | not raised | Note | Low |
| C-015 | Status of earlier findings | 10 resolved, M5 partly resolved | 10 resolved, B4 partly resolved, M5 resolved but conflicting | Medium |

## Contradictions

| # | Point of Conflict | V1 Position | V2 Position | Impact |
|---|-------------------|-------------|-------------|--------|
| X-001 | Is earlier finding B4 resolved? | "Resolved (B4)": the wording task checks the exact quoted command and Task 11 runs both forms | "Partly resolved": the line-356 locator breaks after the reformat | High |
| X-002 | Can Task 11's seven-path check and its evidence log both be satisfied? | No: the log is outside the seven paths, so the task cannot pass its own check | Yes in principle (the package log is under `.gitignore` re-include and tracked source is what counts); the real risk is a log written to the root `artifacts/` folder | Medium |
| X-003 | Grade of the Task 8 dependency omission | Note: "not a failure under sequential execution" | Medium: "passes only if tasks run in number order" | Low |
| X-004 | Is the staging contradiction blocking? | Blocking (Decision) | Blocking (Decision); fix "add an explicit exception" | Medium (same grade, but the calibrators call it one-sentence repairable) |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | V2 | Line-356 locator breaks after the Task 11 reformat (C-004) | High |
| U-002 | V2 | Task 5 and Task 6 share a file with no ordering edge (C-005) | Medium |
| U-003 | V2 | Fallback command for shell lint names the wrong executable (C-007) | Medium |
| U-004 | V2 | Spec section 9 row map: which plan bullet checks each of the 14 rows and whether it can pass where it sits | High |
| U-005 | V2 | Markdown-exclude loophole: a `*.md` entry in `extend-exclude` passes Task 7 and Task 11 (C-010) | High |
| U-006 | V1 | Task 11's evidence log versus its own seven-path limit, stated as a Blocking contradiction (C-002) | Medium |
| U-007 | V2 | Clean-copy method for the failure comparison collides with the worktree rule of the project CLAUDE.md (C-011) | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Classification | Status |
|-------|------------|------------------|--------|----------------|--------|
| A-001 | "The changes this task made" at `plan:218` means the difference of tracked files from the executor's task-start snapshot (`git diff "$start"`), so untracked package artifacts and ignored `.claude/` mirrors are outside it (decides C-002 and X-002) | V1 and V2 both reason from the seven-path bullet without stating how the executor measures it | High | UNSTATED | Promoted, [SHARED-ASSUMPTION] |
| A-002 | Each acceptance bullet runs at the end of its own task, in file order, by the `/sc:implement` executor (decides C-003, C-005 and the ordering claims) | V2 states "passes only if tasks run in number order"; V1 states "sequential execution" | Medium | UNSTATED as an executor fact (neither card cites the executor protocol) | Promoted |
| A-003 | The reviewers' reading of the live worktree equals the state the executor will see (no snapshot, `reviewer_isolation: disabled`) | both state "live worktree" | Low | STATED | Not promoted |

## Summary
- Total structural differences: 3
- Total content differences: 15
- Total contradictions: 4
- Total unique contributions: 7
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-002, C-004, X-001, U-001, U-004, U-005
