# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 5949 files, 0 added, 0 modified, 0 removed since the last index; latest file indexed 2026-12-17T05:56:04Z)
- checked_at: 2026-12-17T06:04:00Z (readiness check of the troubleshoot step of this session; the worktree is unchanged apart from untracked `.dev/` files)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-release-1431-1433
- projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-release-1431-1433
- access: MCP tools
- graph tokens: graph:unindexed-language for `release.sh` and `SKILL.md` (shell and Markdown are not in the index languages: python, yaml, javascript, typescript, xml, liquid); the Python test file is indexed.

## Resolved symbols

Resolved with Grep and Read (the floor), because the changed files are shell and Markdown:

- `cmd_open`, `worktree_remove`, `real_path`, `emit`, `pass`, `fail` in `src/superclaude/skills/sc-release-protocol/scripts/release.sh` (lines 74-100, 601-715)
- the dispatch of `cmd_open` at `release.sh:980`
- test helpers in `tests/skills/test_release_protocol.py`: `folder_of` (1945), `run_open` (1949), `tagged_state` (2023), `assert_open_only_wrote_its_own_checkout` (2032), `worktree_heads` (2048), `OPEN_WRITES` (1933), `test_open_branch_checked_out_elsewhere` (2376)

## Dependents

- `cmd_open` has one caller, the subcommand dispatch at `release.sh:980`; its documented callers are SKILL.md wave 2 (line 29) and wave 5 (line 38).
- The stop line `branch_checked_out_elsewhere` is parsed by no code; it is pinned by `tests/skills/test_release_protocol.py:2376-2383` and listed in SKILL.md:154.
- The DONE row text is pinned by `tests/skills/test_release_protocol.py:4026-4029` and `:4216-4217`; the substring "not on `TAGGED`" by `:4274`; the wave 6 order by `:4330-4340`.

## Pre-check

Checked with Grep and Read (2026-12-17, Wave 4): all five files the tasks name exist; `cmd_open` (release.sh:624), `worktree_remove` (613), `real_path` (602), the `merge_back_done` skip (669), `local_branch_ahead` (706) and `inside_checkout` (615) resolve; every test helper and test the tasks name exists at the line the plan gives (`test_open_branch_checked_out_elsewhere` 2376, `folder_of` 1945, `run_open` 1949, `tagged_state` 2023, `assert_open_only_wrote_its_own_checkout` 2032, `wave_text` 4220, `skill_section` 4113, `skill_text` 3924). The `checks` call that the Constraints cite is at release.sh:920 (the tag) and :876 (the merge). Unnamed dependents: none found; the one documented mention of `open`'s temporary worktree, docs/developer-guide/release-pipeline.md:119, cites old line numbers of tag v6.4.0 and is not a dependent of the changed lines. 6 tasks, 0 missing files, 0 unresolved symbols.
