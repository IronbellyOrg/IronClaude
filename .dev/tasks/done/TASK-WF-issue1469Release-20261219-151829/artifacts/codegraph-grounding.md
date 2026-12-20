# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status 2026-12-19: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-19T15:18Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1469
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1469
- access: mcp
- tokens: graph:empty (the index holds Python, YAML and a few JS/TS files; every file this plan changes is bash, Markdown or one Python test file, so symbol lookups of `release.sh` functions return nothing and Grep, Glob and Read did the work)

## Resolved symbols

All read directly from the files (Read), repo-relative:

- `src/superclaude/skills/sc-release-protocol/scripts/release.sh`: `usage`, `code_of`, `record`, `shape`, `cmd_state`, `find_untagged`, `find_merged_pr`, `record_gate`, `prep_check`, `ancestor_gate`, `cmd_before`, `cmd_open`, `poll_script`, `checks`, `do_merge`, `cmd_merge`, `do_tag`, `tag_message_parent`, `tagged_resume`, `cmd_tag`, `parse_args`, `main`.
- `src/superclaude/skills/sc-release-protocol/SKILL.md` (waves 0 to 6, "The go", "REVIEW hand-off", "Declined or unanswered go", stop table, Return contract, Result keys, Failed reads).
- `src/superclaude/skills/sc-release-protocol/templates/result.md`, `src/superclaude/commands/release.md`.
- `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` (one read per call; MERGED 0, OPEN 1, UNKNOWN 2, NONE 3, CLOSED 4).
- `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh` (`--pr <n> --repo <R>`, one JSON line).
- `tests/skills/test_release_protocol.py` (4233 lines; the `Scratch` fixture, fake `gh`, stub `record.sh`, stub `poll-ci-checks.sh`).

## Dependents

- `tests/commands/test_release_command.py` pins the go and hand-off wording of `release.md` and the skill (lines 108-189, 211-239).
- `tests/docs/test_release_procedure.py` pins `go merge-back X.Y.Z at <sha8>` (line 250), the declined-tag sentence of Step 5 (line 258) and "`/sc:release X.Y.Z` again" in Steps 4 and 5 (line 261-265).
- `src/superclaude/core/HOW-WE-WORK.md` rows at lines 237 and 310, copied byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (the project rule in CLAUDE.md).
- `docs/developer-guide/release-pipeline.md` line 128 (usage line with `--go`) and 137 (the go sentence); `docs/user-guide/commands.md` lines 113 and 504-530 (the go, the hand merge and `go merge-back`).
- `docs/developer-guide/release-procedure.md` lines 131, 158, 212-213, 223 and 245 (the go and the "run again" hand-offs).
- `tests/release_prep/test_parity.py` and `scripts/release_prep.py` are untouched: `prep_check` keeps calling `release_prep.py check`.

## Pre-check

Read-only check, 2026-12-19 (Grep and Read; codegraph returns nothing for bash and Markdown, token graph:empty): all 9 tasks name files that exist (`release.sh`, `SKILL.md`, `templates/result.md`, `release.md`, the three test files, `HOW-WE-WORK.md` and its plugin copy, the three docs pages, `CHANGELOG.md`); every named `release.sh` function and every named test exists (47 test names checked, none missing); the doc lines named in Task 8 (release-procedure 131, 158, 212, 213, 223, 245; release-pipeline 128, 137) hold the go text. Dependents no task names: none found beyond `tests/skills/test_release_protocol.py` helper `tag_ready` and the `Scratch` notes fixture (Task 1 names the fixture) and `docs/user-guide/commands.md` line 113 (Task 8 names it). 0 unnamed dependents.
