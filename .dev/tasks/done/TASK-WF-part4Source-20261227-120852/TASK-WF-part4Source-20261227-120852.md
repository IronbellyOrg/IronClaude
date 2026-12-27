---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-part4Source-20261227-120852
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1790, part 4 of 5: maintained copies of the D05, D06 and E01 guides

Source: ./source.md
Goal: The release test reads the D05, D06 and E01 guides from maintained copies under docs/testing/release/guides/.

## Constraints

- No file or record is deleted or moved. Old records under docs/testing/v*/ and docs/testing/master-51f0c9a1/ are not edited.
- Line 5 of G17 is left for part 5. Change nothing under src/.
- File no follow-up issues. No local run of the full test suite.
- Stay under 1,500 changed lines of delivery files; the .dev/tasks records are not counted. Never stage .claude/ or .dev/issues/.

## Phase 1: Move the release test to the copies

## Task 1: Copy D05, D06 and E01 and repoint every reuse line that names them

First save the output of `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` for `D05-routing-core-files-issue-templates.md`, `D06-plan-implement-review-cap.md` and `E01-ccsession-tier-policy.md` to `./artifacts/t1-references.md`. Copy D05 and D06 from `docs/testing/v5.0.0/user/` and E01 from `docs/testing/v5.0.0/sysop/` to `docs/testing/release/guides/`, byte for byte, leaving the originals. Repoint the six D05 `reuse:` lines of `docs/testing/release/G01-routing-help.md`, the four D06 lines of `G02-plan-implement.md`, the two of `G04-troubleshoot-analyze.md` and the E01 line of `G17-session-ccsession.md`, changing only the path on each line.

Acceptance criteria:
- `cmp` reports no difference between each of the three copies and its original.
- `grep -rn 'reuse:' docs/testing/release | grep -c 'v5.0.0'` prints 6 (19 before).
- `git diff --numstat -- docs/testing/release` shows 6 changed lines in G01, 4 in G02, 2 in G04 and 1 in G17, and each changed line differs from the old one only in the guide path.
- `uv run pytest tests/skills/test_release_testing_step_files.py tests/skills/test_release_testing_coverage.py tests/skills/test_release_testing_run_test.py tests/docs -q` passes, including `test_reuse_lines_name_existing_files_and_prefer_the_maintained_copy`.
- `./artifacts/t1-references.md` holds the three searches; no file is deleted or moved.

## Phase 2: Describe and check

## Task 2: Write the pull request description and run the final checks

Depends on: Task 1

Write `./artifacts/t2-description.md`.

Acceptance criteria:
- It names the issue on exactly one line, as `Refs IronbellyOrg/IronClaude#1790`.
- It states: part 4 of 5; part 5 holds D08 and E02, line 5 of G17 and the guide location statements in `docs/designs/sc-release-testing.md`; C-1509 is partly done with 9 of the 11 borrowed guides maintained; the number of changed delivery lines, which is under 1,500; that the coordinator, not the owner, accepted leaving the `.dev/tasks` records uncounted; and, if the sync check still reports the leftover ignored file, a note naming it.
- `uv run pytest tests/skills tests/docs -q -k 'release or post_release or testing'` and `make lint` pass, summarized in `./artifacts/t2-checks.md`.
- `make sync-dev && make verify-sync` passes, in this worktree or, when the only difference here is the ignored leftover `.claude/skills/sc-coordinator-protocol/templates/entry.md`, on a fresh copy of `Makefile`, `src/` and `scripts/`; the fresh copy's two targets are captured together and no file is deleted.
- The changed delivery files are only under `docs/testing/release/`.
