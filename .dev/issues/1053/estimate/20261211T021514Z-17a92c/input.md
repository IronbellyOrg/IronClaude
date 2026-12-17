# Closeout: make the not_merged docs and fixed sentences match the code

## Issue body

## What was tried

Pull request 1046 (https://github.com/IronbellyOrg/IronClaude/pull/1046, issue 1030) made every `settle.sh` step (issue, audit, evidence, entry, task) refuse a pull request whose `mergedAt` is empty. Two review runs on that work (a plan review before the work and a post-implementation reflect run, both degraded: no blind scoring, no adversarial merge, no evidence-validator agent) found no blocking issue. They did record four medium findings that the pull request left alone on purpose.

**Edited 2026-12-02:** the owner decided to drop closeout's work report entry step (#1088, after #795 was closed as not planned). Every part of this issue that concerned the entry step is removed: the entry test (old Done-when item 2), the section 5.3 entry table rows, and the `entry_command_failed` sentence. #1088 removes the step, its tests and its documentation. If this issue is built before #1088, do not add or change anything for the entry step.

## Relevant files and links

- Pull request 1046, branch `ironbelly/issue-1030`, commit `d72636c98`.
- Post-implementation report: `.dev/reflect/post-closeoutNotMerged-20261201232705/REPORT.md` (medium findings M1 to M4; untracked in the worktree of issue 1030).
- `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` (header comment; `cmd_evidence`, `cmd_task`).
- `src/superclaude/skills/sc-closeout-protocol/refs/settle.md` (the `--match differs` paragraph and the `task_lookup_failed` sentence row).
- `src/superclaude/skills/sc-closeout-protocol/SKILL.md` (Wave 2 paragraph).
- `docs/designs/sc-closeout.md` (the `--match` paragraph, section 5.4 task preflight).
- #1088: drops the entry step; coordinate edits to the same files.
- `tests/skills/test_closeout_protocol.py` (the `not_merged` matrix at the end of the file).
- The plugin copy under `plugins/superclaude/skills/sc-closeout-protocol/` must be re-synced from `src` after any change.

## Done when

1. The docs say what the code does: each step refuses an unmerged pull request after the `--match differs` check, but `evidence` first makes its temporary folder and reads the issue, and `task` without `--dispatch` or `--issue-done` stops with `not_reached` before it reads the pull request. The sentence "before any other read or write of the step" is removed or narrowed in `refs/settle.md`, `SKILL.md`, the `settle.sh` header and `docs/designs/sc-closeout.md`.
2. The design document section 5.4 lists the pull request read that now comes before the Orca checks.
3. The fixed sentence for `task_lookup_failed` no longer reads as advice to set the task by hand when the merge state is unknown (for example, tell the person to check that the pull request merged first). `settle.sh check` and the closed-token tests still pass.
4. The plugin copy equals `src` and `make lint`, `make verify-sync` and `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py` pass.

## Pick-up note

Documentation and one fixed sentence only: no change to what any step prints or exits with. Changing a fixed sentence changes text that `settle.sh check` reads from `refs/settle.md`, so keep the table row format exact. Two small gaps can ride along: `refs/settle.md` section 2 does not list `not_merged` among the cases where the AUDIT line has no `n=` or `links=`, and the draft-pull-request test is the same as the OPEN case because the fake `gh` has no draft flag. One check was never made against real `gh`: a closed-without-merge pull request returning an empty `mergedAt` (an open one was confirmed to return null).

## Comments

(none)

## Merged pull requests

- #1136 | Refuse token-shaped strings in the closeout text gate | 2026-12-03T13:50:34Z | src/superclaude/skills/sc-closeout-protocol/refs/done-check.md, refs/settle.md, scripts/settle.sh, tests/skills/test_closeout_protocol.py
- #1127 | Fix multi-commit retry and same-second reopen | 2026-12-03T11:54:08Z | docs/designs/sc-closeout.md, scripts/branch-landed.sh, scripts/settle.sh, tests/skills/test_closeout_protocol.py

## Commits

- 08044ed1b | tests/skills/test_closeout_protocol.py
- afe9ec3fb | sc-closeout-protocol/scripts/settle.sh, tests/skills/test_closeout_protocol.py
- 7dc20f2ba | sc-closeout-protocol/refs/done-check.md, refs/settle.md, scripts/settle.sh, tests/skills/test_closeout_protocol.py
- ad8cd75b8 | docs/designs/sc-closeout.md
- 7b093654a | docs/designs/sc-closeout.md, sc-closeout-protocol/scripts/branch-landed.sh
- a7c9d209d | docs/designs/sc-closeout.md, sc-closeout-protocol/scripts/branch-landed.sh, scripts/settle.sh, tests/skills/test_closeout_protocol.py
- 429196cba | docs/designs/sc-closeout.md, tests/skills/test_closeout_protocol.py
