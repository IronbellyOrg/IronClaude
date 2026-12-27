---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-part5Source-20261227-131259
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1790, part 5 of 5: maintained copies of the D08 and E02 guides

Source: ./source.md
Goal: No reuse line of the release test points at docs/testing/v5.0.0/.

## Constraints

- No file or record is deleted or moved. Old records under docs/testing/v*/ and docs/testing/master-51f0c9a1/ are not edited.
- Change nothing under src/.
- File no follow-up issues. No local run of the full test suite.
- Stay under 1,500 changed lines of delivery files; the .dev/tasks records are not counted. Never stage .claude/ or .dev/issues/.

## Phase 1: Finish the move to the copies

## Task 1: Tighten the test, copy D08 and E02 and repoint what names the old files

First save the output of `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` for `D08-ccsession.md` and `E02-ccsession-model-data-publishing.md` to `./artifacts/t1-references.md`. In `tests/skills/test_release_testing_step_files.py`, change the last assertion of `test_reuse_lines_name_existing_files_and_prefer_the_maintained_copy` to require that no reuse target contains `/v5.0.0/`, and record its failing run before any other edit. Copy D08 from `docs/testing/v5.0.0/user/` and E02 from `docs/testing/v5.0.0/sysop/` to `docs/testing/release/guides/`, byte for byte, leaving the originals. Repoint the five `reuse:` lines of `docs/testing/release/G17-session-ccsession.md` (lines 19, 137, 181, 203, 221), changing only the path. Reword line 5 of G17 so that it names the copies of D08, E01 and E02 and writes the old release as "5.0.0". In `docs/designs/sc-release-testing.md`, update D5.7 (line 235) and the "Step files" table row (line 635) to say borrowed guides are reused from their maintained copies in `docs/testing/release/guides/`; in D5.7 also point the example `reuse:` path at the copy.

Acceptance criteria:
- `cmp` reports no difference between each of the two copies and its original.
- `grep -rn 'reuse:' docs/testing/release | grep -c 'v5.0.0'` prints 0 (6 before).
- `./artifacts/t1-red.md` records the tightened test failing before the step files were changed, and it passes afterwards.
- The five repointed lines differ from the old ones only in the guide path.
- Line 5 of G17 names the three files under `docs/testing/release/guides/`.
- Lines 235 and 635 of the design name `docs/testing/release/guides/`.
- `uv run pytest tests/skills/test_release_testing_step_files.py tests/skills/test_release_testing_coverage.py tests/skills/test_release_testing_run_test.py tests/docs -q` passes.
- `./artifacts/t1-references.md` holds both searches; no file is deleted or moved.

## Phase 2: Describe and check

## Task 2: Write the pull request description and run the final checks

Depends on: Task 1

Write `./artifacts/t2-description.md`.

Acceptance criteria:
- It names the issue on exactly one line, as `Refs IronbellyOrg/IronClaude#1790`.
- It states part 5 of 5, that all 11 borrowed guides are now maintained copies, the number of changed delivery lines (under 1,500), and that the coordinator, not the owner, accepted leaving the `.dev/tasks` records uncounted. It notes the ignored leftover file `.claude/skills/sc-coordinator-protocol/templates/entry.md` that the sync check reports here (F1).
- It has one outcome line for each of the 25 C-numbers of part 1's description, with C-1509 fixed, and says that findings kept as known notes were not moved to follow-up issues because the owner ordered none.
- `uv run pytest tests/skills tests/docs -q -k 'release or post_release or testing'` and `make lint` pass, summarized in `./artifacts/t2-checks.md`.
- `make sync-dev && make verify-sync` passes, in this worktree or, when the only difference here is the ignored leftover `.claude/skills/sc-coordinator-protocol/templates/entry.md`, on a fresh copy of `Makefile`, `src/` and `scripts/`; the fresh copy's two targets are captured together and no file is deleted.
- The changed delivery files are only under `docs/testing/release/`, plus `docs/designs/sc-release-testing.md` and `tests/skills/test_release_testing_step_files.py`.
