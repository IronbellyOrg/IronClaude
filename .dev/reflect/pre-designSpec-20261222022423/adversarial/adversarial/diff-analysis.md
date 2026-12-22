# Diff Analysis: reflect reviewer-card Comparison

## Metadata
- Generated: 2026-12-22T02:46:00Z
- Variants compared: 2 (V1 = variant-1-original: reviewer 1, analyzer lens, haiku class, calibrated C 0.73; V2 = variant-2-original: reviewer 2, qa lens, opus class, calibrated C 0.70)
- Total differences found: 24 (plus 2 promoted shared assumptions)
- Categories: structural (3), content (16), contradictions (5), unique (8), shared assumptions (3 listed, 2 promoted: A-001, A-002)

Both cards audit the same plan (`.dev/tasks/to-do/TASK-WF-designSpec-20261222-022013/TASK-WF-designSpec-20261222-022013.md`, cited as `plan:N`) against its spec (`source.md` in the same folder, cited as `spec:N`). They agree on the core defect (Task 5's hook check sits before the reformat task) and on the missing VG-4 gate exercise. They differ on how many further defects exist (5 against 16 rows) and on the grade of four findings.

Facts checked for this analysis: `/sc:implement` snapshots the tree at each task start (`Q0`, `~/.claude/skills/sc-implement-protocol/SKILL.md` lines 129-147) and reviews with `git diff "$start"` (`Q2`), so the executor has a task-relative baseline; the project rule against bare `python -m` is in the repository `CLAUDE.md`; `plan:116`, `plan:77`, `plan:209`, `plan:210`, `plan:57` hold the text both cards quote.

## Structural Differences

| # | Area | V1 | V2 | Severity |
|---|------|----|----|----------|
| S-001 | Section set | Header, Deviations table, Adherence summary, Notes | Same four, plus a per-criterion "how each issue criterion is delivered and checked" list | Low |
| S-002 | Size and grading detail | 5 rows, all graded Blocking | 16 rows: 3 Blocking, 8 Medium, 5 Note | Medium |
| S-003 | Calibration block | C 0.73 (risk coverage 0.60, actionability 0.60) | C 0.70 (actionability 0.45) | Low |

## Content Differences

| # | Topic | V1 approach | V2 approach | Severity |
|---|-------|-------------|-------------|----------|
| C-001 | Task 5 hook run before the reformat (`plan:116`) | Blocking (Decision) | Blocking (Decision); adds that an early run reformats `SKILL.md` before Task 8 edits it | Low (agreed) |
| C-002 | Task 11 `git diff --stat` bullet (`plan:209`) | Not an impossible check: the executor gives each task a start snapshot | Blocking (Decision): no baseline, earlier tasks' edits are in the tree | High |
| C-003 | Task 3 pull-request job-log bullet (`plan:77`) | Blocking (Decision) | Medium; adds that the log does not prove version 0.17.7 | Medium |
| C-004 | Full-suite run absent (`spec:153`) | Blocking (Missing) | Medium; adds that targeted tests miss `tests/skills/test_worker_contract.py` | Medium |
| C-005 | Mode `100755` check absent (`spec:150`) | Blocking (Missing) | Medium; adds that nothing stages the file until Task 11 | Medium |
| C-006 | VG-4 gate never exercised in both forms (`spec:155`) | Blocking (Missing) | Blocking (Missing); adds that Task 8's third bullet is circular | Low (agreed) |
| C-007 | `python -m py_compile` (`plan:210`) | Not substantiated (it runs through uv) | Note (project rule) | Low |
| C-008 | Launcher behaviours with no check (symlink root, no cd, exit 127, 40-character message) | not raised | Medium (`plan:48-50`, `plan:57-60`) | Medium |
| C-009 | Task 7 grep needs Task 5's edit (`plan:146`, `plan:139`) | not raised | Medium | Medium |
| C-010 | Python edits of Tasks 6 and 8 never format-checked before Task 11 (`plan:208`) | not raised | Medium | Medium |
| C-011 | Literal criterion command never run (`plan:146-149`, `plan:207-212`) | not raised | Medium | Medium |
| C-012 | Owner confirmation of the version-flow direction not a Task 12 bullet (`plan:223-225`) | notes it stays open at `spec:170` and `plan:218` | Medium | Medium |
| C-013 | Coverage-matrix mapping errors | REQ-1 and REQ-13 are extraction artifacts | also lists nine false-negative unmapped rows and five wrong mappings | Low |
| C-014 | Spec says "four documentation files", lists three (`spec:16`) | not raised | Note | Low |
| C-015 | Acceptance bullets that cannot be checked (`plan:39`, `plan:61`, `plan:118`, `plan:167`) | not raised | Note | Low |
| C-016 | Deviation category used | Drift for every row | Drift for every row | Low (agreed) |

## Contradictions

| # | Point of Conflict | V1 Position | V2 Position | Impact |
|---|-------------------|-------------|-------------|--------|
| X-001 | Can Task 11's diff bullet pass as written? | "The executor provides a starting snapshot for every task and defines the task-relative comparison" | "The plan never commits between tasks ... the check fails as written" | High |
| X-002 | Grade of the missing full-suite run | Blocking (Missing) | Medium | Medium |
| X-003 | Grade of the missing mode check | Blocking (Missing) | Medium | Medium |
| X-004 | Grade of the pull-request-log bullet | Blocking (Decision) | Medium | Medium |
| X-005 | Is `uv run python -m py_compile` a defect? | "not substantiated. The command ... runs through UV" | "conflicts with the project rule against `python -m`" | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | V2 | Launcher behaviours the spec states but no bullet checks (C-008) | Medium |
| U-002 | V2 | Task 7's grep depends on Task 5 although Task 7 declares only Task 6 (C-009) | High |
| U-003 | V2 | Nothing owns the format of the Python files edited in Tasks 6 and 8 (C-010) | Medium |
| U-004 | V2 | The VG-4 gate bullet is circular (C-006 detail) | High |
| U-005 | V2 | `tests/skills/test_worker_contract.py:3433-3481` as a possible dependent of the skill edit (C-004 detail; calibrator: misleading, it pins prose bullets with gh/git verbs, not VG-4) | Low |
| U-006 | V2 | Nothing stages `scripts/ruff.sh` or `.ruff-version` (calibrator addition, `plan:203`) | Medium |
| U-007 | V1 | Evidence from the executor protocol for the task-relative baseline (`sc-implement-protocol/SKILL.md` lines 118, 129-159, 178-192) | High |
| U-008 | V1 | Every `Depends on:` line checked, all existing edit targets and the absent files confirmed | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Classification | Status |
|-------|------------|------------------|--------|----------------|--------|
| A-001 | Each acceptance bullet is run at the end of its own task, in file order, by the `/sc:implement` executor (this decides the ordering findings C-001, C-009 and the task-relative baseline of C-002) | both reason from "when Task N is done" | High | UNSTATED as a premise (V2 lists "whether the executor commits after each task" as unchecked) | Promoted, [SHARED-ASSUMPTION] |
| A-002 | "Drift" is an adequate deviation category for plan defects such as an unrunnable check, a missing check or an ordering error | both label all rows Drift | Medium: the category feeds `deviation_count_by_class` and the promotion gate | UNSTATED | Promoted |
| A-003 | The reviewers' reading of the live worktree equals the state the executor will see (no snapshot, `reviewer_isolation: disabled`) | both state "live worktree" | Low | STATED | Not promoted |

## Summary
- Total structural differences: 3
- Total content differences: 16
- Total contradictions: 5
- Total unique contributions: 8
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-002, X-001, U-002, U-004, U-007
