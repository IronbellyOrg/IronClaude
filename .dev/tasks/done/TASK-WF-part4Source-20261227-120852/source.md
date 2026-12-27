# Issue 1790, part 4 of 5: maintained copies of the D05, D06 and E01 guides

## Background

Issue 1790 asks that the release test read its borrowed guides from one maintained place. Parts 1 to 3 (pull requests 1988, 2000 and 2003, merged) added six copies under `docs/testing/release/guides/`. `tests/skills/test_release_testing_step_files.py` (`test_reuse_lines_name_existing_files_and_prefer_the_maintained_copy`) requires a `reuse:` line to name the maintained copy when one exists.

## Scope of part 4

- Copy `docs/testing/v5.0.0/user/D05-routing-core-files-issue-templates.md` (334 lines), `docs/testing/v5.0.0/user/D06-plan-implement-review-cap.md` (313 lines) and `docs/testing/v5.0.0/sysop/E01-ccsession-tier-policy.md` (395 lines) byte for byte to `docs/testing/release/guides/`, leaving the originals.
- Repoint every `reuse:` line that names those three guides: six in `docs/testing/release/G01-routing-help.md` (D05), four in `G02-plan-implement.md` and two in `G04-troubleshoot-analyze.md` (D06), and one in `G17-session-ccsession.md` (E01, line 162).

## Requirements

- The count printed by `grep -rn 'reuse:' docs/testing/release | grep -c 'v5.0.0'` goes from 19 to 6.
- Before editing, the reference search `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` for the three file names is saved.
- The release tests, `make lint` and the sync check pass. In this worktree the sync check also reports one ignored leftover local file (`sc-coordinator-protocol` `templates/entry.md`); as for parts 2 and 3, a passing run on a fresh copy of the sources meets the requirement, the file is not deleted, and the pull request notes it.
- The pull request description says `Refs IronbellyOrg/IronClaude#1790` on one line, states that this is part 4 of 5, what part 5 holds (D08 and E02, line 5 of G17, and the guide location statements in `docs/designs/sc-release-testing.md`), how much of audit finding C-1509 is done, and that the `.dev/tasks` records are not counted in the 1,500-line limit (accepted by the coordinator; not the owner's ruling).

## Constraints

- No file or record is deleted or moved. Old records under `docs/testing/v*/` and `docs/testing/master-51f0c9a1/` are not edited.
- Line 5 of G17 is left for part 5. Change nothing under `src/`.
- File no follow-up issues. No local run of the full test suite.
- Stay under 1,500 changed lines of delivery files. Never stage `.claude/` or `.dev/issues/`.
