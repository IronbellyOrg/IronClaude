---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-074148
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1790, part 1 of 4: release test records

Source: ./source.md
Goal: Release audit logs are tracked, the retention rule is written down, the first two borrowed guides are maintained under docs/testing/release/guides/, and each of the 25 audit findings has a stated outcome.

## Constraints

- The work is split into numbered parts inside issue 1790, one pull request per part, no sub-issues, because the 11 borrowed guides hold 5,316 lines and each pull request stays under 1,500 changed lines (deleted files not counted). This plan is part 1 only.
- Part 1: audit log rule, retention rule, guides D07 and D12, findings outcomes. Part 2: guides D06, D09, D14. Part 3: guides D03, D05, D16. Part 4: guides D08, E01, E02, and the statement in docs/designs/sc-release-testing.md about where guides live. The count of old-folder `reuse:` lines reaches 0 only after part 4, so the part 1 pull request says `Refs`, not `Fixes`.
- Retention rule used: keep every release record in the tree and delete none. This is an agent-accepted default, not an owner decision: the coordinator was asked and replied that the worker should decide.
- Do not edit old records under docs/testing/v*/ or docs/testing/master-51f0c9a1/. Do not delete or move any file.
- File no follow-up issues. What is left open is written as a known note.
- Change nothing under src/.

## Phase 1: Record rules

## Task 1: Track release audit logs

Covers: REQ-1790005

Add the line `!docs/testing/**/audit.log` to `.gitignore`, directly after the `!.dev/tasks/**/*.log` exception (line 92 today; the blanket `*.log` rule is line 86), with a one-line comment saying the post-release record includes `audit.log`. `src/superclaude/skills/sc-post-release-protocol/SKILL.md` and its `scripts/resolve.py` keep requiring the file. Add a test to `tests/skills/test_release_testing_step_files.py`.

Acceptance criteria:
- `git check-ignore docs/testing/v6.5.0/audit.log` (without `-v`, which also prints un-ignore rules) prints nothing and exits 1, so the file is not ignored.
- A new test runs `git check-ignore -q --no-index` on a `docs/testing/v9.9.9/audit.log` path and expects exit 1; it fails when the new `.gitignore` line is removed.
- `*.log` files outside the existing exceptions, for example `docs/testing/v9.9.9/other.log`, are still ignored, and the test checks this.

## Task 2: Write the retention rule

Create `docs/testing/README.md`: every release record folder stays in the tree and none is deleted; old records are history and are changed only for a warning banner or a model-name fix that a test forces; `release/` is the maintained release test. In `docs/testing/release/README.md`, section `## Reusing the 5.0.0 guides`, replace the sentence that says the old guides are never edited with that same allowance, and say that maintained copies live in `release/guides/`, that a `reuse:` line names the copy when one exists, and that guides not yet copied are still read from `v5.0.0/`.

Acceptance criteria:
- `docs/testing/README.md` states the keep-every-record rule and names what may change in an old record.
- `docs/testing/release/README.md` no longer says that the old guides are never edited.
- The `reuse:` example line in that section still names a file that exists.

## Phase 2: First two maintained guides

## Task 3: Move the release test to copies of D07 and D12

Depends on: Task 2

Covers: REQ-1790002, REQ-1790003, REQ-1790004

Copy `docs/testing/v5.0.0/user/D07-pr-submit.md` and `docs/testing/v5.0.0/user/D12-reflect.md` byte for byte to `docs/testing/release/guides/` under the same names, leaving the originals in place. Repoint the `reuse:` line in `docs/testing/release/G06-pr-git-closeout.md` (line 64) and the three in `docs/testing/release/G03-review-reflect.md` (lines 19, 341, 448) to the copies, keeping the step numbers and the rest of each line. In `tests/skills/test_model_alias_policy.py`, make `test_d12_manual_test_does_not_pin_the_old_reflect_model` check both the original and the copy. Add a test to `tests/skills/test_release_testing_step_files.py` for the reuse targets. Before editing, save the output of `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` for both file names to `./artifacts/t3-references.md`.

Acceptance criteria:
- `cmp` reports no difference between each copy and its original.
- `grep -rn 'reuse:' docs/testing/release | grep -c 'v5.0.0'` prints 37 (41 before this change).
- A new test asserts that every path on a `reuse:` line under `docs/testing/release/*.md` exists and that no such line names the `v5.0.0` copy of a guide present in `release/guides/`; it fails when one of the four lines is reverted.
- The model alias test fails if the copy of D12 names `claude-opus-4-8`.
- `tests/docs/test_post_release_docs.py` and `tests/skills/test_release_prep_runs_post_release.py`, which read the G06 file, pass.
- `./artifacts/t3-references.md` shows the two reference searches; no file is removed, moved or merged.

## Phase 3: Outcomes

## Task 4: Record one outcome per audit finding

Depends on: Task 3

Covers: REQ-1790001, REQ-1790006, REQ-1790007

Write `./artifacts/t4-findings.md`, the text for the pull request description: one line per finding number, each marked fixed (with the file), not a defect (with the line that shows it) or known note. Known note replaces the source's "moved to a follow-up issue", because no follow-up issues are filed. Read each named file before stating its outcome. Expected outcomes, to be confirmed against the files:
- fixed: C-0328, C-0329, C-0330, C-1510 (Task 1); C-1508 (Task 2, retention rule; guide sets with no reader are kept); C-1511 (Task 2).
- not a defect (records are kept as history): C-0133, C-0134, C-0135, C-0136, C-0137, C-0138, C-0139.
- known note: C-1509 (part 1 of 4); C-1514 and C-1515 (the 6.4.1 and 6.5.0 audit logs were never committed and are not reconstructed); C-1501, C-1504, C-1505, C-1506 (old records are not edited); C-1502, C-1503, C-0131, C-0132 (files are not moved or deleted); C-1507 (the long log stays).

Acceptance criteria:
- The artifact holds exactly 25 finding lines, one for each number listed above, and states the part 1 of 4 split and the retention default with who chose it.
- It names issue 1790 on exactly one line, as `Refs IronbellyOrg/IronClaude#1790`, ready for the pull request opened through `/sc:pr-submit --monitor 3`.
- `uv run pytest tests/skills tests/docs -q -k 'release or post_release or testing'`, `make lint` and `make sync-dev && make verify-sync` pass, summarized in `./artifacts/t4-checks.md`.
- The changed files are only `.gitignore`, files under `docs/testing/`, the two test files named in Tasks 1 and 3, and `.dev/tasks/`.
