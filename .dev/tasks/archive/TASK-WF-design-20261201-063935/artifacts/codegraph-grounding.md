# Codegraph grounding for TASK-WF-design-20261201-063935

## Run state

- index_state: fresh
- access: mcp
- checked_at: 2026-12-01T06:40:50Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-790
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-790
- status answer: 4478 files indexed, "Changes since index: 0 added, 0 modified, 0 removed"; no init or index running (`pgrep` printed nothing)
- degraded tokens: none

## Resolved symbols

| Symbol | Location | How resolved |
|---|---|---|
| `render_prompt` | `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:853` (arguments `template, level, submit, number, repo, stage=None`) | codegraph_search, then Read of lines 836-914 |
| `cmd_prompt` | same file `:892` | codegraph_callers, Read |
| `build_parser` | same file `:1993`; the `prompt` subparser is at `:2007-2016`, `set_defaults(func=cmd_prompt)` at `:2016` | Read |
| `issue_number` | same file `:1973` (argparse type; refuses zero, negative, non-digit and empty text) | Read |
| `BLOCK_MARKER`, `LEVEL_BLOCKS` | same file `:841`, `:846` | Read |
| `LAUNCH_BLOCKS` (13 names), `_launch_blocks` | `tests/skills/test_issue_protocol.py:295`, `:283` | codegraph_search, Read |
| `_orca_module` | `tests/skills/test_issue_protocol.py:317` | Read |
| `brief.build` | `src/superclaude/cli/issue_pipeline/brief.py:52` | Read in an earlier stage of this session |
| `WRITE_VERB_CLASSIFICATION` keys for `launch-prompt.md` | `tests/skills/test_worker_contract.py:3465-3496` | Read |
| kept-prompt scene | `tests/skills/test_issue_orca_worktree.py:2487-2503` (`run_prompt`, `test_pr425_round2_prompt_of_a_live_launch_is_kept`) | Read |

## Dependents

| Changed symbol or file | Dependents | Resolution |
|---|---|---|
| `render_prompt` | `cmd_prompt` (call site `orca_worktree.py:908`) and, through `build_parser` (`:2016`), the `prompt` subcommand; impact depth 2 = 3 symbols | call-site-verified (Read of `:906-910`) |
| `render_prompt` (tests) | `tests/skills/test_issue_protocol.py` helper `_render` (`:331-334`) and `test_r23_the_prompt_command_takes_a_stage_and_refuses_an_unknown_one` (`:391-396`) call it directly with six positional arguments | call-site-verified (Read) |
| `launch-prompt.md` | `tests/skills/test_issue_protocol.py` (4 mentions), `tests/skills/test_issue_orca_worktree.py` (17), `tests/skills/test_worker_contract.py` (5), `tests/commands/test_issue_command.py` (1, a table row text), `tests/hooks/test_launch_level_observations.py` (1, the launch text "Read .dev/issues/827/launch-prompt.md and follow it."), `src/superclaude/skills/sc-issue-protocol/refs/claim.md` (2), `src/superclaude/commands/issue.md` (2), docs under `docs/designs/` and `docs/architecture/` | grep count; the last four groups only mention the file name |
| `LAUNCH_BLOCKS` / `_launch_blocks` | three tests: `test_st8_common_block_carries_the_required_statements` (`:419`), `test_st8_pr_tokens_live_only_in_the_submit_block_and_the_worktree_prohibition` (`:399`), `test_st8_launch_prompt_has_exactly_the_ten_blocks` (`:312`) | def-line only (codegraph rows; call sites not confirmed) |
| `WORKER-CONTRACT.md` section 5 template block | `tests/issue_pipeline/test_brief.py:252-276`, `tests/skills/test_worker_contract.py:484-490` and `:870-914` | call-site-verified (Read) |

## Pre-check

Run after the Wave 3 gate passed (checked 2026-12-01, floor tools: Glob-style `test -f`, Grep, Read; no new readiness check).

- Files named by the 11 tasks: 11 of 11 exist; the one new file, `tests/skills/test_launch_prompt_handoff.py`, is absent as planned.
- Symbols named by the tasks resolve: `render_prompt` (`orca_worktree.py:853`), `cmd_prompt` (`:892`), `issue_number` (`:1973`), `build_parser` (`:1993`), `LAUNCH_BLOCKS` (`test_issue_protocol.py:295`), `_orca_module` (`:317`), `run_prompt` (`test_issue_orca_worktree.py:2487`), `test_pr425_round2_prompt_of_a_live_launch_is_kept` (`:2494`). Spec sections 5.1, 5.2, 5.2a, 5.3 and 6 exist in `merged-requirements.md`.
- Resolves an open point of the source: the old test name `test_st8_launch_prompt_has_exactly_the_ten_blocks` is cited only by its own definition (`test_issue_protocol.py:312`), so the optional rename in Task 7 is safe.
- Dependents that no task edits and that stay green if the template keeps its block markers: `tests/commands/test_issue_command.py` (a table row naming `launch-prompt.md`), `tests/hooks/test_launch_level_observations.py` (the launch text, not the template), `refs/claim.md` and `commands/issue.md` (file name only). None is named by a task; none needs an edit.
- Not named by any task and worth watching: `test_every_worktree_warning_code_is_listed_with_a_remedy_line` and other tests that read `SKILL.md` or `orca_worktree.py` text (Task 5 and Task 8 edit those files); each is covered by the "whole file passes" criteria of those tasks.
- Result: 0 missing files, 0 unresolved symbols, 4 unnamed dependents (all expected to stay green).
