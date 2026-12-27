"Part 4 of issue 1782 only: Tasks 11 and 12 of the approved split (Phase 4, the git helpers) from .dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/TASK-WF-issueSummary-20261227-161836.md, with the constraints that apply; re-check line references against current code. Do not weaken any guard or check." --depth standard --handoff none

## Coordinator order for this part (2026-12-27)

Plan part 4, the remaining part. Work in this same worktree on a new branch from origin/integration, ironbelly/issue-1782-p4. Ask for approval with the exact plan hash; build only after the exact approval line. Do not weaken any guard or check. Open the pull request against integration with --repo IronbellyOrg/IronClaude. File no follow-up issues; fix medium and high review findings in the same pull request and leave the rest as known notes.

## Referenced text: Phase 4 of the approved split

### Keep the git helpers inside their documented exit codes

In `src/superclaude/skills/sc-git-protocol/scripts/`: `vcs.main` maps `ForbiddenArgv` and any other unexpected exception to exit 69 with the type named on standard error; `archive_workspace.py` of the implement skill reports a ledger or plan that is not UTF-8 as its own archive error (C-0853). In `vcs_plan.py` accept the `q0-head` text only when it is a 40-character commit id (C-0793). The `models.py` part of C-0853 was fixed by pull request 1928; `parse_session_log.py` is outside this issue's folders, so read it and record it as `not a defect` or a known note without changing it.

Acceptance: tests in `tests/vcs/test_contract.py` and `tests/vcs/test_resolution.py` fail on the old code for an unexpected exception and for a `q0-head` holding a branch name; a test for the non-UTF-8 ledger lives with the existing archive tests. `tests/vcs` passes. `./artifacts/outcomes-part4.md` has a line for C-0853 and C-0793.

### Fix the snapshot limit, the private index and the moved submodule

In `vcs_plan.py`: give the full snapshot, status and tree listing calls a 120 second limit while other calls keep 10, and say `timeout` in the lookup failure (C-0791); make `private_index` raise `LookupFailed` when the temporary folder is inside the work tree (C-0792). In `vcs_submodules.py` read the submodule field of a rename record (9 fields before the path) before skipping the original path, and correct the field-count comment (C-0794). For C-0855 keep the pattern parity test, state the difference in strictness of the three ledger readers once in `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` outside its grammar fence, and point to it from `vcs_plan.py`, `archive_workspace.py` and `unattended_report.py`.

Acceptance: tests in `tests/vcs/` fail on the old code for a temporary folder inside the work tree on the verify path, a moved submodule with changes inside, and the longer limit of the snapshot call. `uv run pytest tests/skills tests/release_prep tests/vcs tests/test_progress.py -q` passes. `./artifacts/outcomes-part4.md` has a line for C-0791, C-0792, C-0794 and C-0855.

## Constraints that apply

One line per statement in `./artifacts/outcomes-part4.md`: `fixed` (naming file and test), `not a defect` (naming the line) or `known note`. A security statement left open is marked `SECURITY OPEN`. No follow-up issues. Edit under `src/superclaude/` only, then `make sync-dev`; never stage under `.claude/`. Do not run `make test`; run the named test files, `make lint` and `make sync-dev && make verify-sync`. Each `fixed` line in the pull request body names its commit id.
