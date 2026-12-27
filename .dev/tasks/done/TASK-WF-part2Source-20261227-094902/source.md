# Issue 1790, part 2 of 5: maintained copies of the D09 and D14 guides

## Background

Issue 1790 asks that the release test read its borrowed guides from one maintained place. Part 1 (pull request 1988, merged as d4036b590) added `docs/testing/release/guides/` with copies of D07 and D12, a test that a `reuse:` line names an existing file and prefers the maintained copy (`tests/skills/test_release_testing_step_files.py`, `test_reuse_lines_name_existing_files_and_prefer_the_maintained_copy`), and `docs/testing/README.md`, which says every release record is kept.

## Scope of part 2

- Copy `docs/testing/v5.0.0/user/D09-hooks-freshness-pragmatic.md` (507 lines) and `docs/testing/v5.0.0/user/D14-swarm.md` (622 lines) byte for byte to `docs/testing/release/guides/`, leaving the originals.
- Repoint every `reuse:` line that names those two guides: four in `docs/testing/release/G15-freshness-hooks.md`, six in `docs/testing/release/G09-swarm.md`, and the example line in `docs/testing/release/README.md`.
- Reword the sentence on line 5 of G15 and of G09, which names the old file as where the reused steps are, so that it names the copy.

## Requirements

- The count printed by `grep -rn 'reuse:' docs/testing/release | grep -c 'v5.0.0'` goes from 37 to 25.
- Before editing, the reference search `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` for both file names is saved.
- The release tests, `make lint` and `make sync-dev && make verify-sync` pass.
- The pull request description says `Refs IronbellyOrg/IronClaude#1790` on one line, states that this is part 2 of 5, what parts 3 to 5 hold, and the size of the `.dev/tasks` records that are not counted in the 1,500-line limit (accepted by the coordinator for part 1; this is not the owner's ruling).

## Constraints

- No file or record is deleted or moved. Old records under `docs/testing/v*/` and `docs/testing/master-51f0c9a1/` are not edited.
- Change nothing under `src/`.
- File no follow-up issues.
- Stay under 1,500 changed lines of delivery files. Never stage `.claude/` or `.dev/issues/`.
