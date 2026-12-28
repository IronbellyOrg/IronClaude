# Issue 1790, part 5 of 5: maintained copies of the D08 and E02 guides

## Background

Issue 1790 asks that the release test read its borrowed guides from one maintained place and that no `reuse:` line point at `docs/testing/v5.0.0/`. Parts 1 to 4 (pull requests 1988, 2000, 2003 and 2013, merged) added nine copies under `docs/testing/release/guides/`.

## Scope of part 5

- Copy `docs/testing/v5.0.0/user/D08-ccsession.md` (597 lines) and `docs/testing/v5.0.0/sysop/E02-ccsession-model-data-publishing.md` (407 lines) byte for byte to `docs/testing/release/guides/`, leaving the originals.
- Repoint the five `reuse:` lines of `docs/testing/release/G17-session-ccsession.md` (lines 19, 137, 181, 203, 221).
- Reword line 5 of G17, which names the three old files (D08, E01, E02), so that it names the copies; write the old release as "5.0.0".
- In `docs/designs/sc-release-testing.md`, update the two statements of where the step text lives (D5.7, line 235, and the "Step files" table row, line 635) to say that borrowed guides are reused from their maintained copies in `docs/testing/release/guides/`.
- In `tests/skills/test_release_testing_step_files.py`, tighten `test_reuse_lines_name_existing_files_and_prefer_the_maintained_copy` so that no `reuse:` line may name a `docs/testing/v5.0.0/` file.

## Requirements

- `grep -rn 'reuse:' docs/testing/release | grep -c 'v5.0.0'` prints 0.
- The tightened test fails on the step files as they were before part 5 and passes after it.
- Before editing, the reference search `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` for both file names is saved.
- The release tests, `make lint` and the sync check pass. In this worktree the sync check also reports one ignored leftover local file (`sc-coordinator-protocol` `templates/entry.md`); a passing run on a fresh copy of the sources meets the requirement, the file is not deleted, and the pull request notes it.
- The pull request description says `Refs IronbellyOrg/IronClaude#1790` on one line, states that this is part 5 of 5, and gives one outcome line for each of the 25 audit findings (taken from part 1's description, with C-1509 now fixed).

## Constraints

- No file or record is deleted or moved. Old records under `docs/testing/v*/` and `docs/testing/master-51f0c9a1/` are not edited.
- Change nothing under `src/`.
- File no follow-up issues. No local run of the full test suite.
- Stay under 1,500 changed lines of delivery files; `.dev/tasks` records are not counted (accepted by the coordinator; not the owner's ruling). Never stage `.claude/` or `.dev/issues/`.

## Revision 1

- Replaces package: TASK-WF-part5Source-20261227-131107 (archived under .dev/tasks/archive/TASK-WF-part5Source-20261227-131107/)
- Review report: .dev/reflect/pre-part5-20261227/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
