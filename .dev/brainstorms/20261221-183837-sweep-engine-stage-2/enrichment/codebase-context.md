# Codebase context: sweep engine stage 2 (quality_tier: primary)

Sources: `mcp__litellm__augment_code-augment_code_search` (repo IronbellyOrg/IronClaude, branch integration; pushed code only), plus Grep of this worktree (branch ironbelly/issue-1347-2) to check the unpushed-vs-pushed view. Rows below are leads; each was read from tool output in this run.

## Watcher (src/superclaude/cli/coord_watch/)

- `module.py`: `CoordWatchModule` has gather / ingest / process stages. `gather` takes the sweep module's parsed JSON from `ctx.upstream["sweep"]` of the same tick; `ingest` calls `observe(raw, root, recorded_window)`; `process` finds the coordinator Run or ends the tick with `run_mismatch`.
- `changes.py`: `detect(obs, state, now)` is a pure function. `not state.seeded` goes to `_seed`, and `_seed` returns `seeded=False` unless `obs.complete`. The first complete observation seeds every row silently (decisions are muted since issue 989).
- `pending.py`: `tick()` returns `NOT_SEEDED` when the state file is missing and the observation was read but is not complete. So `not_seeded` on every tick means the scan the sweep module produced was never complete (an empty or unscoped root), not that the seed step is broken.
- `observation.py:338`: `complete = not unread and not gap`. Any unread row or gap keeps the scan incomplete.
- `state.py`: one JSON state file, atomic write under the tick lock; an unreadable file is kept and reported invalid.
- `policy.py:31-68`: one send template (`--from coord-watch`) and two read-only lookups.

## Engine and sweep

- `engine/cli.py:26`: `HEALTH_STALE_S = 600`; `:134-145` reads `last_complete_scan_at` per module. `engine/state.py:253-266`: a `success` outcome sets both stamps to now; `failed` and `degraded` keep them.
- `sweep/module.py:148-314`: quiet tick rule (`QUIET_MAX_AGE_S = 1800`); `quiet_step` rewrites `latest.json` in place and writes no new report pair. Only the default folder has a `latest.json`, so only there can a tick be quiet. Whether a quiet tick still ends as `success` (and so refreshes the stamp `engine status` reads) is implied by the outcome code but not proven by a test read in this pass.
- `engine/workspace.py` (PR 1563): `engine tick --workspace <folder>` scans every project under a folder; logs at most once per `LOG_EVERY_S = 3600`.

## Gaps confirmed by grep

- No pull-request, inbox or merged-PR source in `src/superclaude/cli/sweep` or `coord_watch`.
- No file in `src/superclaude/core` or `commands/sweep.md` carries a "print nothing on a no-change wake" sentence.

## Quality note

Augment returned the watcher's own design comments ("design-spec.md sections 7.1 to 7.3", Task numbers): the 757 design lives at `.dev/brainstorms/` and was not read in this run.
