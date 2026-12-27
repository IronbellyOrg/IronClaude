---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-080254
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1790, part 1 of 5: release test records

Source: ./source.md
Goal: Release audit logs are tracked, the retention rule is written down, the release test reads maintained copies of the D07 and D12 guides, and each of the 25 audit findings has a stated outcome.

## Constraints

- The work is split into numbered parts inside issue 1790, one pull request per part, no sub-issues, because the 11 borrowed guides hold 5,316 lines and each pull request stays under 1,500 changed lines of delivery files (guides, docs, tests, ignore rule; deleted files not counted). The `.dev/tasks` records that the repository requires to be staged are not counted: (R1:R1) this is this plan's reading of the issue's limit (the issue names only deleted files), and the pull request description says so and states their size. This plan is part 1 only.
- Part 1: audit log rule, retention rule, guides D07 and D12, findings outcomes. Part 2: guides D09 and D14, rewording the sentence on line 5 of release/G15-freshness-hooks.md and (R1:R4) line 5 of release/G09-swarm.md. Part 3: guides D03 and D16, and (R1:R4) rewording line 5 of release/G12-graph-context.md. Part 4: guides D05, D06 and E01. Part 5: guides D08 and E02, rewording the sentence on line 5 of release/G17-session-ccsession.md, and the guide location statements in docs/designs/sc-release-testing.md. The count of old-folder `reuse:` lines reaches 0 only after part 5, so the part 1 pull request says `Refs`, not `Fixes`.
- Keep every release record and delete none. Chosen by an automated decision run that the coordinator reported on 2026-12-27 as the owner's order for open questions; it is not the owner's own ruling on this question.
- Old records under docs/testing/v*/ and docs/testing/master-51f0c9a1/ are not edited by this plan. Do not delete or move any file.
- File no follow-up issues. What is left open is written as a known note.
- Change nothing under src/.

## Phase 1: Record rules

## Task 1: Track release audit logs

Covers: REQ-1790005

Before any edit, run `uv run pytest tests/skills tests/docs tests/skills/test_model_alias_policy.py -q -k 'release or post_release or testing or model_alias'` and keep its summary in `./artifacts/t1-baseline.md`. Then add `!docs/testing/**/audit.log` to `.gitignore` directly after the `!.dev/tasks/**/*.log` line (the blanket `*.log` rule is line 86), with a one-line comment saying the post-release record includes `audit.log`. The post-release skill keeps requiring the file. Add a test to `tests/skills/test_release_testing_step_files.py`.

Acceptance criteria:
- `./artifacts/t1-baseline.md` holds the test result from before any change.
- `git check-ignore docs/testing/v6.5.0/audit.log` (without `-v`, which also prints un-ignore rules) prints nothing and exits 1.
- A new test runs `git check-ignore -q --no-index` on a `docs/testing/v9.9.9/audit.log` path and expects exit 1, and on `docs/testing/v9.9.9/other.log` expects exit 0; it fails when the new `.gitignore` line is removed.

## Task 2: Write the retention rule and remove the contradiction

Create `docs/testing/README.md`: every release record folder stays in the tree and none is deleted; old records are history and are not edited to make them current; some edits exist already: a model name line that a test forces, a warning banner, and dated notes about later repairs; `release/` is the maintained release test. Say that the keep-everything rule was chosen on 2026-12-27 by an automated decision run under the owner's order for open questions. Then make the other statements agree. In `docs/testing/release/README.md`, section `## Reusing the 5.0.0 guides`, replace the sentence that says the old guides are never edited, add that maintained copies live in `release/guides/` and are used when one exists, and list `guides/` in the file table as copies exempt from this folder's writing rules; never put `reuse:` and `v5.0.0` on the same new line. Remove the words "never edited" from line 5 of `docs/testing/release/G15-freshness-hooks.md`, `G17-session-ccsession.md` and `G18-installer-doctor.md`, keeping each sentence otherwise as it is, and correct the same claim in decision D5.7 of `docs/designs/sc-release-testing.md` (line 235).

Acceptance criteria:
- `docs/testing/README.md` states the keep-every-record rule, that some edits to old records exist already, and who chose the rule.
- `grep -rn 'never edited' docs/testing/release docs/designs/sc-release-testing.md` shows no statement about the old guides.
- `grep -rn 'reuse:' docs/testing/release | grep -c 'v5.0.0'` still prints 41 after this task.

## Phase 2: First two maintained guides

## Task 3: Move the release test to copies of D07 and D12

Depends on: Task 2

Covers: REQ-1790002, REQ-1790003, REQ-1790004

Copy `docs/testing/v5.0.0/user/D07-pr-submit.md` and `D12-reflect.md` byte for byte to `docs/testing/release/guides/` under the same names, leaving the originals. Repoint the `reuse:` line at line 64 of `docs/testing/release/G06-pr-git-closeout.md` and the three at lines 19, 341 and 448 of `G03-review-reflect.md`, keeping the step numbers and the rest of each line. In `tests/skills/test_model_alias_policy.py`, make `test_d12_manual_test_does_not_pin_the_old_reflect_model` check the original and the copy. Add a test to `tests/skills/test_release_testing_step_files.py` for the reuse targets. Before editing, save the output of `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` for both names to `./artifacts/t3-references.md`.

Acceptance criteria:
- `cmp` reports no difference between each copy and its original, and (R1:R5) `cmp` must still report no difference after the change is committed.
- `grep -rn 'reuse:' docs/testing/release | grep -c 'v5.0.0'` prints 37.
- A new test asserts that every path on a `reuse:` line under `docs/testing/release/*.md` exists and that no such line names the `v5.0.0` file of a guide present in `release/guides/`; it fails when one of the four lines is reverted.
- The model alias test fails if the D12 copy names `claude-opus-4-8`.
- `tests/docs/test_post_release_docs.py` and `tests/skills/test_release_prep_runs_post_release.py`, which read the G06 file, pass.
- `./artifacts/t3-references.md` shows both reference searches; no file is removed, moved or merged.

## Phase 3: Outcomes

## Task 4: Record one outcome per audit finding

Depends on: Task 3

Covers: REQ-1790001, REQ-1790006, REQ-1790007

Write `./artifacts/t4-findings.md`, the text for the pull request description: one line per finding number, marked fixed (with the file and the word COMMIT, which the submit step replaces with the fixing commit), not a defect (with the line that shows it) or known note. Known note stands in for the source's "moved to a follow-up issue", because no follow-up issues are filed. Read each named file before stating its outcome. Expected outcomes, to be confirmed:
- fixed: C-0328, C-0329, C-0330, C-1510 (Task 1); C-1508 (Task 2; guide sets with no reader are kept); C-1511 (Task 2).
- not a defect, because records are kept as history: C-0137, C-0138, C-0139; and C-0133, C-0134, C-0135, C-0136, which only observe that a guide in a historical record tests removed commands.
- known note: C-1509 (part 1 of 5); C-1514 and C-1515 (the 6.4.1 and 6.5.0 audit logs are not in the repository and are not reconstructed); C-1501, C-1504, C-1505, C-1506 (they ask for a new banner or removal in an old record; the issue's non-goal limits edits there to the line a test forces); C-1502, C-1503, C-0131, C-0132 (files are not moved or deleted); C-1507 (the long log stays).

Acceptance criteria:
- The artifact holds exactly 25 finding lines, one per number above, each fixed line with a commit slot, and states the part 1 of 5 split, who chose the retention rule, and the size of the uncounted `.dev/tasks` records.
- It names issue 1790 on exactly one line, as `Refs IronbellyOrg/IronClaude#1790`, ready for the pull request opened through `/sc:pr-submit --monitor 3`.
- `uv run pytest tests/skills tests/docs -q -k 'release or post_release or testing'`, `uv run pytest tests/skills/test_model_alias_policy.py -q`, `make lint` and `make sync-dev && make verify-sync` pass, summarized in `./artifacts/t4-checks.md`.
- The staged files are only `.gitignore`, files under `docs/testing/`, `docs/designs/sc-release-testing.md`, the two test files named above, and `.dev/tasks/`.
