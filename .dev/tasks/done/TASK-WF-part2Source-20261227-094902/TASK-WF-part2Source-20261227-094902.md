---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-part2Source-20261227-094902
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1790, part 2 of 5: maintained copies of the D09 and D14 guides

Source: ./source.md
Goal: The release test reads the D09 and D14 guides from maintained copies under docs/testing/release/guides/.

## Constraints

- No file or record is deleted or moved. Old records under docs/testing/v*/ and docs/testing/master-51f0c9a1/ are not edited.
- Change nothing under src/.
- File no follow-up issues.
- Stay under 1,500 changed lines of delivery files; the .dev/tasks records are not counted. Never stage .claude/ or .dev/issues/.

## Phase 1: Move the release test to the copies

## Task 1: Copy D09 and D14 and repoint every line that names them

First save the output of `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` for `D09-hooks-freshness-pragmatic.md` and `D14-swarm.md` to `./artifacts/t1-references.md`. Copy both files from `docs/testing/v5.0.0/user/` to `docs/testing/release/guides/`, byte for byte, leaving the originals. Repoint the four `reuse:` lines of `docs/testing/release/G15-freshness-hooks.md`, the six of `G09-swarm.md` and the example line in `docs/testing/release/README.md`, keeping the step numbers and the rest of each line. Reword the sentence on line 5 of G15 and of G09 so that it names the copy as where the reused steps are; write the old guide's version as "5.0.0", without a leading v, on the G15 line, which holds `reuse:`.

Acceptance criteria:
- `cmp` reports no difference between each copy and its original.
- `grep -rn 'reuse:' docs/testing/release | grep -c 'v5.0.0'` prints 25 (37 before).
- `grep -rnE 'v5\.0\.0/user/(D09-hooks|D14-swarm)' docs/testing/release --include='G*.md' --include=README.md` prints nothing.
- `uv run pytest tests/skills/test_release_testing_step_files.py tests/skills/test_release_testing_coverage.py tests/skills/test_release_testing_run_test.py tests/docs -q` passes, including `test_reuse_lines_name_existing_files_and_prefer_the_maintained_copy`.
- `./artifacts/t1-references.md` holds both searches; no file is deleted or moved.

## Phase 2: Describe and check

## Task 2: Write the pull request description and run the final checks

Depends on: Task 1

Write `./artifacts/t2-description.md`: this is part 2 of 5 of issue 1790; what it does; part 3 holds D03 and D16 and line 5 of G12, part 4 D05, D06 and E01, part 5 D08 and E02, line 5 of G17 and the guide location statements in `docs/designs/sc-release-testing.md`; the finding C-1509 (the release test depends on the oldest folder) is partly done; the size of the uncounted `.dev/tasks` records, and that the coordinator, not the owner, accepted leaving them out.

Acceptance criteria:
- The description names the issue on exactly one line, as `Refs IronbellyOrg/IronClaude#1790`.
- `uv run pytest tests/skills tests/docs -q -k 'release or post_release or testing'`, `make lint` and `make sync-dev && make verify-sync` pass, summarized in `./artifacts/t2-checks.md`.
- The changed delivery files are only under `docs/testing/release/`.
