# Issue 1347: record the cron cutover as live, and correct the text it leaves stale

## What to change, and why

Pull request 1596 (merged 2026-12-22 as `3fd543b`) already landed the WC-16 wording, the Liveness supervision wording and the X-006 correction in `docs/developer-guide/sweep-engine.md`. Do not rewrite them. What is left is text that the live host has since made stale or that is wrong:

- The runbook does not record the cron cutover as live, and several rows still read as "not run", "not seeded" or "default of the plan".
- One contract sentence became inaccurate when the `pr_gone` wake was dropped.

Branch read: `ironbelly/issue-1347-2`, fast-forwarded to `origin/integration` at `28d5ec0c9`.

## Live evidence: the four facts, with their source lines

Paths below: `notes` = `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/handoffs/run-notes-20261220.md` (the coordinator's run notes; its times run ahead of this host's clock in places, so cite lines).

| Fact | Source line | Kind |
|---|---|---|
| The engine cron line runs since 2026-12-21 | `notes:65` ("cron 7fb6a11c deleted (watcher cron line live, hand tick delivered msg_a18fd77f4b1d)") | Reported by the coordinator |
| The in-chat recurring prompt (session cron `7fb6a11c`) was deleted on 2026-12-21 | `notes:65`; runbook LC8 row, `docs/developer-guide/sweep-engine-runbook.md:31` | Reported by the coordinator |
| The wake-send X-006 check was met on 2026-12-14 at 23:53Z | runbook `:25`; engine guide `:170` | Already recorded; a dated host record |
| The coordinator has handled real `[SWEEP-CHANGE]` wakes since | `notes:261`, `notes:265`, `notes:273`, `notes:275` (first four; 27 lines of the notes name `SWEEP-CHANGE`) | Reported by the coordinator |

Limits of those facts, to be written as they are:

- The first wake of 2026-12-21 (`msg_a18fd77f4b1d`) was delivered by a hand tick (`notes:65`), not by the cron line.
- The wakes handled before the change at `notes:467` came from the installed release `/usr/local/bin/superclaude` 6.5.0, which does not contain pull request 1596's code (no `WAKE_NOW_CLASSES` in `/opt/uv/tools/superclaude/lib/python3.13/site-packages/superclaude/cli/coord_watch/changes.py`).

## Readings made while writing this (2026-12-23, read-only, this agent)

- `crontab -l` line 16: `* * * * * ORCA_CLI_COMMAND=/home/coder/.config/orca/linux-orca-cli-shim/orca /home/coder/workspaces/worktrees/IronClaude/Coordinator/.venv/bin/superclaude engine tick --root /home/coder/workspaces/IronClaude >> /home/coder/.aidev/logs/engine-tick-ironclaude.log 2>&1`. No `--module` flag, so `sweep`, `asks` and `coord_watch` all run.
- The line before the change, `Coordinator/.dev/handoffs/crontab-before-decide-20261223.txt:16`: the same line with `/usr/local/bin/superclaude`. The change is recorded at `notes:467`.
- `superclaude engine status --root /home/coder/workspaces/IronClaude` (run with the Coordinator checkout's `.venv`): `sweep`, `asks` and `coord_watch` all `healthy status=success`, last attempt 2026-12-23T03:40:47Z to 03:40:48Z.
- `watch.json` of the watcher: `seeded: true`, run `run_194a4f5c4a71`, `sources` holds `workers` (`before-source-markers`) and `pr` (first complete read 2026-12-23T03:40:03Z). No `inbox` marker. No `events/` folder yet, so no wake has been sent by the merged code so far.
- Newest scan (`observed_at` 2026-12-23T03:40:03Z): `gh pr list` coverage `read`, 3 `pr:` rows. `orca inbox` coverage `unscanned`: `orca exited 1: error: no_active_sender_terminal: Could not determine the calling terminal for this orchestration command. Pass --terminal ...`.

## Required edits

- `docs/developer-guide/sweep-engine-runbook.md`, results table and its intro (`:19`): record the live engine line (what was read, when, and by whom), record the in-chat prompt's cron id and deletion date in the LC8 row, record that the watcher is seeded and runs, record the real wakes handled with their source lines and the two limits above, replace "not a reading of the host line" in the "Stage-two line form" row with the reading, and record that the inbox source reads `unscanned` on this host with the error text. Keep older dated rows as records of their date; never write a fact nobody read or reported.
- `docs/developer-guide/sweep-engine.md`: where it says the watcher "had not seeded" (lines 7, 9, 156, 164, 170), keep the dated record and add that it has since seeded and runs, with the date and a pointer to the runbook row.
- `src/superclaude/core/WORKER-CONTRACT.md:175` (Liveness supervision, change watcher): "when a row changed, appeared or is gone from the sweep" is wrong for pull request and inbox rows. A `pr:` or `inbox:` row that leaves is not announced (`src/superclaude/cli/coord_watch/changes.py`, the add-only branch of `detect`; the owner's ruling of 2026-12-22 moved the merged pull request check to issue 1593).
- Tests: extend `tests/engine/test_runbook.py` for the new rows, and pin the corrected contract sentence in `tests/skills/test_worker_contract.py`.

## Out of scope (listed for the coordinator, not to be planned here)

- Making the inbox source work from cron (it needs a different read than `orchestration check --peek`).
- The 2026-12-03 additions still unbuilt, the LC9 restart check, Coder issue 725, and any host step. No task installs or edits a cron line, sends a message or writes to GitHub.

## Acceptance

- `uv run pytest tests/engine/test_runbook.py tests/skills/test_worker_contract.py -q` passes, with new assertions that fail before the edit.
- `make verify-sync` and `make lint` pass.

## Revision 1

- Replaces package: TASK-WF-cutoverEvidence-20261223-034345 (archived under .dev/tasks/archive/TASK-WF-cutoverEvidence-20261223-034345/)
- Review report: .dev/reflect/pre-cutoverEvidence-20261223034839/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
