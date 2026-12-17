Title: Closeout: make the not_merged docs and fixed sentences match the code, and add the missing entry test
Repo: IronbellyOrg/IronClaude (never the upstream). Template: ISSUE-BACKLOG (parked work). No Orca link flags.

## What was tried

Pull request 1046 (https://github.com/IronbellyOrg/IronClaude/pull/1046, issue 1030) made every `settle.sh` step (issue, audit, evidence, entry, task) refuse a pull request whose `mergedAt` is empty. Two review runs on that work (a plan review before the work and a post-implementation reflect run, both degraded: no blind scoring, no adversarial merge, no evidence-validator agent) found no blocking issue. They did record four medium findings that the pull request left alone on purpose.

## Relevant files and links

- Pull request 1046, branch `ironbelly/issue-1030`, commit `d72636c98`.
- Post-implementation report: `.dev/reflect/post-closeoutNotMerged-20261201232705/REPORT.md` (medium findings M1 to M4; untracked in the worktree of issue 1030).
- `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` (header comment; `cmd_evidence`, `cmd_task`, `cmd_entry`).
- `src/superclaude/skills/sc-closeout-protocol/refs/settle.md` (the `--match differs` paragraph and the `entry_command_failed` and `task_lookup_failed` sentence rows).
- `src/superclaude/skills/sc-closeout-protocol/SKILL.md` (Wave 2 paragraph).
- `docs/designs/sc-closeout.md` (the `--match` paragraph, section 5.3 entry table, section 5.4 task preflight).
- `tests/skills/test_closeout_protocol.py` (the `not_merged` matrix at the end of the file).
- The plugin copy under `plugins/superclaude/skills/sc-closeout-protocol/` must be re-synced from `src` after any change.

## Done when

1. The docs say what the code does: each step refuses an unmerged pull request after the `--match differs` check, but `evidence` first makes its temporary folder and reads the issue, and `task` without `--dispatch` or `--issue-done` stops with `not_reached` before it reads the pull request. The sentence "before any other read or write of the step" is removed or narrowed in `refs/settle.md`, `SKILL.md`, the `settle.sh` header and `docs/designs/sc-closeout.md`.
2. A test runs `entry --key k --pr 34 --match differs` on an open pull request and asserts `merge_differs` with zero `gh` calls.
3. The design document section 5.3 entry table has rows for the new pull request read (`not_merged`, and `entry_command_failed` when the read fails), and section 5.4 lists the pull request read that now comes before the Orca checks.
4. The fixed sentences for `entry_command_failed` and `task_lookup_failed` no longer read as advice to close the entry or set the task by hand when the merge state is unknown (for example, tell the person to check that the pull request merged first). `settle.sh check` and the closed-token tests still pass.
5. The plugin copy equals `src` and `make lint`, `make verify-sync` and `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py` pass.

## Pick-up note

Documentation, one test and two fixed sentences only: no change to what any step prints or exits with. Changing a fixed sentence changes text that `settle.sh check` reads from `refs/settle.md`, so keep the table row format exact. Two small gaps can ride along: `refs/settle.md` section 2 does not list `not_merged` among the cases where the AUDIT line has no `n=` or `links=`, and the draft-pull-request test is the same as the OPEN case because the fake `gh` has no draft flag. One check was never made against real `gh`: a closed-without-merge pull request returning an empty `mergedAt` (an open one was confirmed to return null).
