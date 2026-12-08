# V-8 runtime check: live observer dispatch ids against live sweep keys

Date: 2026-12-08, about 16:23 UTC. Branch `ironbelly/issue-706-join` at 199aa3860. Read only: no Orca write, no approve, dispatch, retry, merge or message.

## Result

MATCH. All 36 dispatch ids that both sides listed for three live Runs are the same text. No mismatch, so `JOIN_ENABLED` stays True (`src/superclaude/cli/observe/view.py:147`).

| Measure | Value |
|---|---|
| Observer rows in the three Runs | 36 |
| Sweep rows `orca:<dispatch>` in the same Runs | 36 |
| Same text on both sides | 36 |
| Only on the observer side | 0 |
| Only on the sweep side | 0 |
| Ids not matching `^ctx_[0-9a-f]{12}$` | 0 on either side |
| Observer's own reader (`parse_sweep`) joined to the live observer rows | 36 of 36, state OK, 0 bad rows |

Example ids (the form on both sides): `ctx_00afd0834d1b` and the other 35 of the same form.

## Commands (Runs `run_c974cafd0eb6`, `run_194a4f5c4a71`, `run_63000fdb07c5`; chosen as small Runs from the observer snapshot)

1. `superclaude observe --once --width 160 --snapshot /tmp/v8-observe-snap.json` (500 of 771 rows read, 5 pages; the three Runs are in it).
2. `superclaude sweep run --run run_c974cafd0eb6 --run run_194a4f5c4a71 --run run_63000fdb07c5 --root <this worktree> --output <this worktree>/.dev/sweeps/v8tmp-706` (30 seconds, exit 0). The output folder is a temp folder, so the real `latest.json` of the sweep folder was not touched. The folder was removed afterwards (`.dev/sweeps/` is gitignored).
3. `jq` compared `.rows[].row_id` (the part after `orca:`) with the snapshot's `dispatchId` for those Runs.
4. `/tmp/v8_join_check.py` ran `superclaude.cli.observe.sweepfile.parse_sweep` on the sweep JSON and joined its keys to the snapshot ids.

## What this does not show

- Only plain ids of the form `ctx_` plus 12 hex digits were live. The ids with Markdown characters (pipe, backslash, angle brackets, brackets) stay as recorded in `.dev/tasks/done/TASK-WF-designSpec-20261203-154733/artifacts/v8-code-check.md`: they do not join and read "unknown (no sweep row)". No live Orca id has such a character.
- The sweep summary said `bound_reached` (the observer shows it as "sweep cut"): the sweep's per-Run limit on `worker-show` detail calls was hit, so some rows have less detail. All 36 worker rows still had a key and matched; the check says nothing about the detail of the cut rows.
- The sweep fallback to `worker-show` `dispatch.id` (probes.py near line 569) was not exercised: every list row had its own `dispatchId`.
- One snapshot and one sweep, taken about a minute apart. Not a long-run check.
