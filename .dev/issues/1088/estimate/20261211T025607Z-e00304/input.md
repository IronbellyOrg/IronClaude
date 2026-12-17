# Closeout: settle the work report entry step when no report surface is planned

## Issue body

## What was tried
`/sc:closeout` settles three items after a pull request merges: the issue, the work report entry and the worker's Orca task (`src/superclaude/skills/sc-closeout-protocol/SKILL.md:3`, `:18-21`). Its entry step calls `superclaude orchestrator report-entry --key <key> --closed`. That command was to be built by #795 (Coordinator C14).

#795 was closed as not planned on 2026-12-02, for three reasons:
- The owner parked the report entry work on 2026-11-22 (comment on #716; #409 body line 115).
- #720, which would have restored the work report skill, was closed as not planned on 2026-12-02.
- Owner ruling R38 does not adopt the "living work report" (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64`).

So the command will not be built. But closeout still probes for it. On `integration` at `347d0049d`, `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1138-1140` runs `superclaude orchestrator report-entry --help`. When the command is missing, it prints `ENTRY escalated key=<key> why=surface_absent` and exits 1. Every closeout run therefore marks the entry item escalated and ends `partial`, even though no report surface is planned. The closeout design calls this "noisy by design" (`docs/designs/sc-closeout.md:656`).

**Owner decision (2026-12-02, in chat): drop the entry step.** Closeout settles two items, the issue and the Orca task. The other two options considered (report a non-escalating status, or keep escalating) are rejected.

The relevancy analysis behind this is in the Coordinator worktree (local, not pushed): `.dev/analysis/795-relevancy/REPORT.md`. See section 4.1 B2 and section 5 Q4.

## Relevant files and links
- #795 (closed, not planned): the command this step waited for.
- #720 (closed, not planned): restore the work report skill.
- #716 (parent of #795), #409, #674 (closeout review findings F56, F58, F64 on this step; they become moot), #771 (wires `/sc:closeout` into the coordinator's finish), #802 (edited on 2026-12-02 to drop its `report-entry` dependency).
- #1053 (open): edits sc-closeout.md section 5.3 and adds a missing entry test. That entry test is no longer needed once this step is dropped, so coordinate with it.
- PR #1046 (added the merge check in front of the entry step).
- Files on `integration`. Change both the `src/` and `plugins/superclaude/` copy of each; `tests/commands/test_closeout_command.py:135` checks that the two copies are byte-identical:
  - `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`: `cmd_entry` (lines 1097-1162), the `entry` subcommand, and `cmd_check` (it expects three lines, `ISSUE`, `ENTRY`, `TASK`)
  - `src/superclaude/skills/sc-closeout-protocol/SKILL.md`: description line 3, items list at lines 18-21, step (c) at line 66, wave 3 at line 68, the error table rows for the entry (line 93 and the `--issue-open` mentions)
  - `src/superclaude/skills/sc-closeout-protocol/refs/settle.md` (entry section and its `why` sentences) and `refs/result.md` (line 39, the three item lines)
  - `src/superclaude/skills/sc-closeout-protocol/templates/result.md` (the entry field)
  - `src/superclaude/commands/closeout.md`: the `--entry-key` option (lines 9, 28, 38, 42, 49)
  - `docs/designs/sc-closeout.md` (section 5.3; section 11, U1; every mention of three items)
  - `tests/skills/test_closeout_protocol.py` (the `report-entry` fake at lines 397-408 and the entry tests) and `tests/commands/test_closeout_command.py`

## Done when
- `settle.sh` has no `entry` subcommand and never calls `superclaude orchestrator`. `git grep -n 'report-entry\|orchestrator report' -- src/superclaude/skills/sc-closeout-protocol src/superclaude/commands/closeout.md plugins/superclaude` finds nothing.
- `settle.sh check` takes two item lines (`ISSUE`, `TASK`), and the result block has no entry field.
- `/sc:closeout` no longer accepts `--entry-key`; passing it prints the usage block (unknown flag).
- A closeout run on a merged pull request with a done issue and a found task ends `status: complete`, with no `ENTRY` line.
- The `src/` and `plugins/superclaude/` copies stay byte-identical, `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py` passes, and the skill text and `docs/designs/sc-closeout.md` say closeout settles two items.

## Pick-up note
- Do not build `superclaude orchestrator report-entry`; #795 is closed.
- The `--issue-open` flag exists only for the entry step; remove it together with the step.
- Coordinate with #1053, which edits the same section of `docs/designs/sc-closeout.md`; its line numbers will move, and its entry test should be dropped.
- Edit only `src/superclaude/` (and the `plugins/superclaude/` copies), then run `make sync-dev`. Never stage `.claude/` copies.

## Comments

(none)

## Merged pull requests

- #1136 | feat(closeout): refuse token-shaped strings in the closeout text gate (issue 802) | 2026-12-03T13:50:34Z | src/superclaude/skills/sc-closeout-protocol/{refs/done-check.md,refs/settle.md,scripts/settle.sh}, plugins/superclaude/skills/sc-closeout-protocol/, tests/skills/test_closeout_protocol.py
- #1127 | fix(closeout): fix the multi-commit retry in branch-landed.sh and the same-second reopen in settle.sh (issue 1120) | 2026-12-03T11:54:08Z | docs/designs/sc-closeout.md, sc-closeout-protocol/scripts/{branch-landed.sh,settle.sh}, tests/skills/test_closeout_protocol.py
- #1198 | docs(brainstorm): requirements for releasing or keeping worker terminals after closeout (issue 771) | 2026-12-04T07:15:48Z | none

## Commits

- 08044ed1b | tests/skills/test_closeout_protocol.py
- afe9ec3fb | sc-closeout-protocol/scripts/settle.sh, tests/skills/test_closeout_protocol.py
- 7dc20f2ba | sc-closeout-protocol/refs/{done-check.md,settle.md}, scripts/settle.sh, tests/skills/test_closeout_protocol.py
- ad8cd75b8 | docs/designs/sc-closeout.md
- 7b093654a | docs/designs/sc-closeout.md, sc-closeout-protocol/scripts/branch-landed.sh
- a7c9d209d | docs/designs/sc-closeout.md, sc-closeout-protocol/scripts/{branch-landed.sh,settle.sh}, tests/skills/test_closeout_protocol.py
- 429196cba | docs/designs/sc-closeout.md, sc-closeout-protocol/refs/done-check.md, scripts/settle.sh, templates/done-verdict.md, tests/skills/test_closeout_protocol.py
