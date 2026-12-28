# Plan: the sweep reuses readings of unchanged logs and finished workers

## In plain words

Background: `superclaude sweep` reads everything again each run, no longer fits in its 90 s, and so the list of outstanding questions is stale.
What each answer does:
- Approve: I build this plan and open a pull request against integration.
- Change: I revise the plan and ask again.
Risks: saved question text stays on disk in an owner-only folder, before the report's redaction. One write-safety test must allow that folder, and the sweep's list of permitted Orca commands gains one read-only command (`terminal list`). A first run is still incomplete; it should take about 3 to 4 runs to catch up (estimate).

## Measured (2026-12-27, read-only, project scope of /home/coder/workspaces/IronClaude)

- Collection took 92.1 s: Orca reads 65.8 s (of which 702 `worker-show` calls 52.4 s), git worktree reads 23.3 s, session logs 0.3 s (none read).
- Reading every session log with no time limit: 87.9 s, 1112 logs.
- Latest published report: 422 unscanned sources, incomplete.
- Worker rows: about 690 finished, 11 not finished. Sampled finished records (3 per state) all carry an end time; sampled unfinished ones do not.
- Terminals: `orca terminal list` took under 1 s and returned 23 live terminals, not truncated. Of 704 worker rows, 60 name a live handle (48 of them finished) and 83 name no handle. All rows are on the local host.
- The non-`worker-show` Orca reads alone: 13.2 s.

## Design

New file `src/superclaude/cli/sweep/cache.py`. No new option, no changed time limit, no log moved or deleted.

**Place.** `$XDG_STATE_HOME` (else `~/.local/state`) `/superclaude/sweep-cache/<hash of main checkout>/<code version>/`, so all worktrees of one repository share readings. One small JSON file per session log and per worker, written as each is read (a killed run keeps its work). Folders 0700, files 0600, atomic replace. The folder is refused (no save, no reuse) if it lies inside the repository, is a link, is not owned by this user or has group or other access. An entry must pass the same owner and mode checks. A failed write is ignored. Entries whose log no longer exists are deleted.

**Code version.** A hash of every `.py` file in `cli/sweep/` and of `cli/engine/clock.py`, which parses the times.

**Session log.**
- Key: a signature of the main log (size, modification time, inode, change time) and of every `*.jsonl` in `subagents/` and `subagents/workflows/*/` (name, size, modification time). If the listing fails: neither save nor reuse.
- The signature is taken before the first read and again after the last helper read. Save only if both are equal.
- Saved: **every** field of the log result (built from the dataclass field list, so none can be left out), including the flags that mark the scan incomplete; whether the end of turn was checked against the whole log; and, by file name, the request run of each helper log that was actually read.
- Not saved: a read with any error, a read cut by the time budget, any failed or cut helper read, a failed end-of-turn check, a log outside the project that holds asks. `_turn_end_confirmed` will return "failed" as its own value, distinct from "still busy", and failure is never saved.
- On reuse: the age rule for an ended turn is applied only where it applies today (helper logs exist or the log was not read whole, probes.py:1726-1732). The helper logs in the window are selected again by today's rule; a selected log with no saved run is read, or counted as unread if the budget is spent, so the counts behind the "helper logs not read" row are the same. The same warning-row code runs for reused and fresh results. The inside-the-project-folder check still runs.
- A saved entry is used even when the time budget is spent (it costs only file checks).

**Worker record.**
- One new read-only call before the shows: `terminal list --json --limit 10000`, added to `ALLOWED_ORCA`. If it fails, is truncated or is malformed: no reuse and no save in that run.
- Reuse or save only when the row is on the local host, names a terminal handle, and that handle is not in the live list. A live handle or no handle means `worker-show` is called.
- Key: the exact worker-list row. Saved only when `worker-show` answered, its dispatch status is `completed` or `failed`, and it has an end time. Saved: only the fields `parse_worker_show` reads, never the raw reply. A reused record counts as read.
- Limit, not verified: the check trusts that a live terminal appears under the handle the row names.

**Completeness.** Unchanged: anything neither read nor reused is still an unscanned source and the scan says incomplete.

## Steps (each test is written first and seen to fail)

1. `tests/sweep/conftest.py`: every test gets its own state folder, so no test touches the real one. Same for any other test folder that runs collection.
2. `tests/sweep/test_scan_reuse.py`, logs:
   - a question in an old unchanged log is still reported on the second run, without reopening the log;
   - reused and fresh runs give equal log results and equal source rows, including scan-cap, unread-helper and listing-failed cases;
   - a change of size, of modification time, of a helper log at either depth, or of the code hash (including `clock.py`) causes a new read;
   - a helper log that changes during the read, a failed listing, a failed or cut helper read and a failed end-of-turn check save nothing;
   - a moved window selects other helper logs and reads the unsaved ones; the age rule is applied as today;
   - a damaged, group-readable or linked entry is ignored; a folder inside the repository or with loose permissions is refused; modes are 0700 and 0600; an entry for a removed log is deleted;
   - a cold run with a small budget is incomplete, keeps what it read, and repeated runs finish with the same result as one unlimited run.
3. `cache.py` and the log part of `probes._read_transcripts`.
4. Worker tests: an unchanged finished row with a dead handle makes no call and gives the same observation; a live handle (also one that is waiting on a person while the row is unchanged), no handle, a remote host, a failed or truncated terminal list, a changed row, an unfinished record, a failed call or a new code hash all call again.
5. Worker part of `probes._read_shows`; the `terminal list` template; `collect` opens the cache.
6. Update the allowlist tests for the one new command, and `test_readonly.py` to additionally allow files under `sweep-cache` only, checking their modes.
7. `uv run pytest tests/sweep` and the asks and engine tests, then real runs of the whole `superclaude sweep run` command until complete: record total seconds (against the 100 s and 110 s kill limits) and completeness.
8. `/sc:pr-submit --monitor 3` against integration on IronbellyOrg/IronClaude. Fix medium and high findings there; no issues filed.

## Expected time (estimate)

A caught-up run: at most 143 `worker-show` calls (about 11 s at today's rate) instead of 702, plus 13 s other Orca reads, 1 s terminal list, 23 s git, a few seconds of file checks: about 50 to 55 s, plus changed logs and report writing (not measured). The first run is incomplete.

## Acceptance

- The tests in steps 2, 4 and 6 pass; no other sweep, asks or engine test changes result except the allowlist and write-safety tests named in step 6.
- A real whole-command run after catch-up ends under 100 s with `ask_coverage.complete` true. If not, I report the numbers and do not raise limits.

## Not included

- Reuse of the 23 s git worktree reads and of the non-`worker-show` Orca reads. 
- Clean-up of folders of older code versions and of worker entries (small files; add if they grow).
- Side observation, not fixed: the concise worker rows use `state`, while `worker_running` reads `outcome`, so running workers may not be shown first. Code reading only, not tested.
