---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-part3Source-20261227-105018
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1790, part 3 of 5: maintained copies of the D03 and D16 guides

Source: ./source.md
Goal: The release test reads the D03 and D16 guides from maintained copies under docs/testing/release/guides/.

## Constraints

- No file or record is deleted or moved. Old records under docs/testing/v*/ and docs/testing/master-51f0c9a1/ are not edited.
- Change nothing under src/.
- File no follow-up issues. No local run of the full test suite.
- Stay under 1,500 changed lines of delivery files; the .dev/tasks records are not counted. Never stage .claude/ or .dev/issues/.

## Phase 1: Move the release test to the copies

## Task 1: Copy D03 and D16 and repoint every line that names them

First save the output of `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` for `D03-codegraph-graph-impact.md` and `D16-init-lite-recommend-ic.md` to `./artifacts/t1-references.md`. Copy both files from `docs/testing/v5.0.0/user/` to `docs/testing/release/guides/`, byte for byte, leaving the originals. Repoint the five `reuse:` lines of `docs/testing/release/G12-graph-context.md` (lines 47, 59, 94, 106, 134) and the one of `docs/testing/release/G01-routing-help.md` (line 115), keeping the step numbers and the rest of each line. Reword the two paths in the sentence on line 5 of G12 so that they name the copies as where the reused steps are.

Acceptance criteria:
- `cmp` reports no difference between each copy and its original.
- `grep -rn 'reuse:' docs/testing/release | grep -c 'v5.0.0'` prints 19 (25 before).
- `grep -rnE 'v5\.0\.0/user/(D03-codegraph|D16-init)' docs/testing/release --include='G*.md' --include=README.md` prints nothing.
- `uv run pytest tests/skills/test_release_testing_step_files.py tests/skills/test_release_testing_coverage.py tests/skills/test_release_testing_run_test.py tests/docs -q` passes, including `test_reuse_lines_name_existing_files_and_prefer_the_maintained_copy`.
- `./artifacts/t1-references.md` holds both searches; no file is deleted or moved.

## Phase 2: Describe and check

## Task 2: Write the pull request description and run the final checks

Depends on: Task 1

Write `./artifacts/t2-description.md`: this is part 3 of 5 of issue 1790; what it does; part 4 holds D05, D06 and E01, part 5 D08 and E02, line 5 of G17 and the guide location statements in `docs/designs/sc-release-testing.md`; the finding C-1509 (the release test depends on the oldest folder) is partly done, with 6 of the 11 borrowed guides maintained; the size of the change; that the coordinator, not the owner, accepted leaving the `.dev/tasks` records uncounted; and, if the sync check still reports the leftover ignored file, a note naming it.

Acceptance criteria:
- The description names the issue on exactly one line, as `Refs IronbellyOrg/IronClaude#1790`.
- `uv run pytest tests/skills tests/docs -q -k 'release or post_release or testing'` and `make lint` pass, summarized in `./artifacts/t2-checks.md`.
- `make sync-dev && make verify-sync` passes, in this worktree or, when the only difference here is the ignored leftover `.claude/skills/sc-coordinator-protocol/templates/entry.md`, on a fresh copy of `Makefile`, `src/` and `scripts/`; the result of each run is recorded and no file is deleted.
- The changed delivery files are only under `docs/testing/release/`.
