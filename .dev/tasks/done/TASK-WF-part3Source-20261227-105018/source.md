# Issue 1790, part 3 of 5: maintained copies of the D03 and D16 guides

## Background

Issue 1790 asks that the release test read its borrowed guides from one maintained place. Part 1 (pull request 1988) added `docs/testing/release/guides/` with D07 and D12; part 2 (pull request 2000, merged as 7f0a94f54) added D09 and D14. `tests/skills/test_release_testing_step_files.py` (`test_reuse_lines_name_existing_files_and_prefer_the_maintained_copy`) requires a `reuse:` line to name the maintained copy when one exists.

## Scope of part 3

- Copy `docs/testing/v5.0.0/user/D03-codegraph-graph-impact.md` (351 lines) and `docs/testing/v5.0.0/user/D16-init-lite-recommend-ic.md` (756 lines) byte for byte to `docs/testing/release/guides/`, leaving the originals.
- Repoint every `reuse:` line that names those two guides: five in `docs/testing/release/G12-graph-context.md` and one in `docs/testing/release/G01-routing-help.md`.
- Reword the sentence on line 5 of G12, which names the old files as where the reused steps are, so that it names the copies.

## Requirements

- The count printed by `grep -rn 'reuse:' docs/testing/release | grep -c 'v5.0.0'` goes from 25 to 19.
- Before editing, the reference search `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` for both file names is saved.
- The release tests, `make lint` and the sync check pass. In this worktree the sync check also reports one ignored leftover local file (`sc-coordinator-protocol` `templates/entry.md`); for part 2 the coordinator accepted a passing run on a fresh copy of the sources, and the same is used here, with the file not deleted and noted in the pull request.
- The pull request description says `Refs IronbellyOrg/IronClaude#1790` on one line, states that this is part 3 of 5, what parts 4 and 5 hold, and that the `.dev/tasks` records are not counted in the 1,500-line limit (accepted by the coordinator; not the owner's ruling).

## Constraints

- No file or record is deleted or moved. Old records under `docs/testing/v*/` and `docs/testing/master-51f0c9a1/` are not edited.
- Change nothing under `src/`.
- File no follow-up issues. No local run of the full test suite.
- Stay under 1,500 changed lines of delivery files. Never stage `.claude/` or `.dev/issues/`.
