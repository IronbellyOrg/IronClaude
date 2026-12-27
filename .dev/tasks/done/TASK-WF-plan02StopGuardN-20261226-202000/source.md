# Sub-issue 02 of issue 1775: The stop guard finds Orca under either name

## In plain words

Background: The worker stop guard (a hook that checks for an open task when a worker tries to stop) starts the program `orca` by that name only. Where the program is called `orca-ide`, the guard finds nothing. This sub-issue makes it try both names.

What each answer does: No answer needed.

Risks: If the first program uses up the four-second time budget, the second try may not finish. The sub-issue must show by test that this is no worse than today, or stop and ask.

## Issue text

Parent: issue 1775 (the audit follow-up on the hook scripts). Deliverable D2 of `.dev/issues/1775/design-spec.md`. Hook paths are under `src/superclaude/hooks/scripts/` unless a full path is shown.

- **Delivers:** the worker stop guard (a hook that runs when a worker tries to stop and checks for an open task) finds Orca under either name. It refuses a stop only in enforce mode; its default mode only logs.
- **Findings:** C-0867 (FR-3).
- **Files:** `worker-stop-guard.sh` (lines 10, 177, 203 and 303-304), `tests/hooks/test_worker_stop_guard.py` (line 104), `tests/hooks/test_worker_stop_guard_identity.py`.
- **Extra files:** none.
- **What changes:**
  - Try `orca-ide` first, then `orca` whenever the first did not show an open task for this terminal, inside the existing four-second time budget.
  - All three places use that choice: the program-present check (line 203), the call (line 177) and the logged "on path" field (lines 303-304).
  - The log row keeps the first program's reason and exit code unless the second finds an open task.
  - The line `worker-stop-guard-version` (line 10, now 3) is raised, together with the test that pins it (`tests/hooks/test_worker_stop_guard.py:104`).
- **Failing-first tests:** fake programs (small stand-ins) sit on a closed path (a program search path that holds only links and fakes), and the guard runs in enforce mode.
  - With only `orca-ide` present, the guard resolves the worker and blocks. This fails today.
  - With both present, `orca` shows an open task while `orca-ide` in turn exits non-zero, prints bad JSON, has no row, has a closed row, or answers slowly over several pages without using up the budget. Each case must still block. These cases pin the second try.
- **Tests that must pass before and after:** with only `orca` present, the guard makes the same calls and writes the same rows as today.
- **Acceptance checks:** both test files pass, and no existing expected verdict changes. The deliverable checks again that this script has no plugin copy.
- **Written limits:** when `orca-ide` uses up the shared budget, the second try can end as unknown. This is the one case where a stop refused today (enforce mode only) could pass, and the deliverable must show by test that this case is no worse than today, or stop and ask. A bare `orca` on Linux can be the screen reader (a program that reads the screen aloud). The script already calls bare `orca` today, so this is not new.
- **Needs first:** nothing. **Parallel with:** D1, D5, D7, D8; it also shares no file with D3, D4, D6, D9, D10 or D11. **Estimate:** 2.5 hours.
- **Stop and ask:** if a test cannot show that the used-up-budget case is no worse than today.

## Rules that apply to this sub-issue

- No change may make a guard refuse less. If one seems needed, stop and ask.
- Each test of new behaviour is run and seen to fail before the fix.
- Tests start hook scripts only with a temporary home folder and made-up input.
- No test is deleted, loosened or skipped to let a change through.
- Only the files named above change. A further file needs a new line under "Extra files" first.
- No installed hook and no real settings file is touched, and nothing under `.claude/` is staged.
- `make sync-dev`, `make verify-sync`, `make lint` and the named tests must pass before the commit.
- The pull request lists one outcome per finding number, the tests run with before and after results, and every verdict that changed. Its body names this sub-issue on one line with "Refs".

## Notes added before planning (worker, 2026-12-26)

- **Order of the two names (replaces "Try `orca-ide` first" above).** The stop-and-ask condition of this text is met: by the time limits of `worker-stop-guard.sh` (lines 165 to 198: deadline 4000 ms, each call the smaller of 2500 ms and the remaining time minus 500 ms, no call under 1000 ms), an `orca-ide` that hangs leaves `orca` about 900 ms, so an `orca` that needs between about 1 and 2.5 seconds would end as unknown and a stop refused today would be allowed. No test can show that case is no worse than today. The question went to the coordinator (message msg_4e745d9cef8f, file `.dev/issues/1775/worker-spec/handoff/29-ask-part02-order.md`); the automatic reply was "Decide it yourself", which is not an approval, so the plan takes the option that makes no guard refuse less: **`orca` is tried first, exactly as today, and `orca-ide` second, only when `orca` did not show an open task for this terminal.** The plan approval ask names this choice, and a later coordinator answer replaces it.
- With that order the roles in the bullets above swap: the log row keeps the reason and exit code of `orca` (the first program) unless `orca-ide` (the second) finds an open task; the failing-first cases are "only `orca-ide` present" and "both present, `orca-ide` shows an open task while `orca` exits non-zero, prints bad JSON, has no row, has a closed row, or answers slowly over several pages without using up the budget"; and "with only `orca` present, the same calls and rows as today" stays as written.
- Written limit with that order: when `orca` uses up the shared budget (for example another program of that name that hangs), the `orca-ide` try can end as unknown. Such a machine has no working stop guard today, so no stop refused today becomes allowed. A test pins that every case blocked today with `orca` alone is still blocked when `orca-ide` is also present, whatever `orca-ide` does.
- The script has no plugin copy (no file matching `plugins/superclaude/hooks/scripts/*stop-guard*` at commit a419ac2aaa); the deliverable checks that again.
- The version line is pinned only by `tests/hooks/test_worker_stop_guard.py:104` (search of `src`, `plugins`, `tests`, `scripts` and the live documents under `docs` for `worker-stop-guard-version`).
- Three more test files start the script with a fake `orca` and must keep passing unchanged: `tests/hooks/test_worker_stop_guard_block.py`, `tests/hooks/test_worker_stop_guard_cap.py` and `tests/hooks/test_worker_stop_guard.py` (its `orca_on_path` test at line 342).

## Revision 1

- Replaces package: TASK-WF-plan02StopGuardN-20261226-192729 (archived under .dev/tasks/archive/TASK-WF-plan02StopGuardN-20261226-192729/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/reflect/pre-plan02StopGuardN-20261226193146/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan02StopGuardN-20261226-201309 (archived under .dev/tasks/archive/TASK-WF-plan02StopGuardN-20261226-201309/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/reflect/rereview-plan02StopGuardN-20261226-2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
