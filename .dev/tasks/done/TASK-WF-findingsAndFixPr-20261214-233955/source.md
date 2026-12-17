# Sweep Engine stage 2, three live problems: measured findings and fix proposal

Written 2026-12-14 by the issue 1347 session, after the Coordinator's troubleshoot notes in
`/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-sweep-engine-stage-2-live-20261214214857/`
and the owner's decision "yes" to a 7-day inactivity cutoff for Runs.
Code read on this branch (integration `1f561e256` plus the uncommitted `--from` change, which touches none of the files
below). Nothing was changed, installed or restarted for this note, and the cron line was not touched.
The measuring scripts are next to this file: `time_collect.py`, `fp_variants.py`, `order_check.py`, `last_active.py`.

## Measured (all read-only, on the live host)

| Measurement | Result |
|---|---|
| One real scan as the cron tick runs it (16 ledger Runs, 90 s budget) | 89.3 s, 161 sources cut ("time budget reached") |
| Same, no time limit | 86.8 s, nothing cut: the scan needs 87 s of 90 s (margin 3 s) |
| Same, only the 5 Runs the 7-day rule keeps | 33.4 s, 138 sources |
| Same, only the coordinator Run | 37.0 s |
| One `worker-show` / `worker-list` / `task-list` call | about 0.23 to 0.27 s each |
| 532 `worker-show` calls (5 threads) | about 28 s of wall time |
| 36 `git status` reads, one after another | 20 to 27 s (constant in every variant) |
| Claude transcript reads | 26 s with 14 Runs, 6 to 9 s with 1 to 5 Runs |

## (1) coverage_incomplete

Verified: the scan needs about 87 s of a fixed 90 s budget (`src/superclaude/cli/sweep/probes.py:186`), so any jitter
cuts it. On the last hour's 19 reports, 8 were incomplete (42 to 730 sources cut).

The cost is the old Runs, not the untrusted-Run reads (those cost 0.4 s; `probes.py:1567-1570` throws them away early).
Five old Runs hold 16 to 195 workers each: 575 workers in the ledger Runs against 3 in the two Runs with a live worktree.
`ledger_entry_in_scope` (`scope.py:123-134`) keeps a Run with no live worktree id, and the tie rule (`probes.py:1561-1567`)
then trusts it because a worker row has a path inside the project (a removed worktree keeps its path). So every one of
those workers gets a `worker-show` (532 calls) and their folders get transcript reads. With the 5 Runs the 7-day rule
keeps, the scan takes 33 s. So (3) drives (1): about 54 of the 87 s.

(1) also feeds (2): on a cut tick, which `worker-show` calls get cut changes (5 threads), and the cut sources are in the
fingerprint (`contract.py:55-56`).

## (2) LC3 fingerprint

Verified on all 19 reports still on disk (the last hour):

| Fingerprint rule | Distinct among all 19 | Distinct among the 11 complete reports |
|---|---|---|
| As it is now (`contract.py:83-87`) | 19 | 11 |
| Sort `sources`, `rows`, notes | 18 | not computed |
| Sort, and drop only the note "timestamp in the future" | 10 | 2 (the one change is a real change: one row changed, one source swapped) |
| Sort, and drop all notes | 10 | 2 |

Two causes, both confirmed:

1. Order. The same 36 `git status` sources appear in all 19 reports in 14 different orders (`order_check.py`), and
   `field_values` hashes in document order (`contract.py:67-80`).
2. The note "timestamp in the future" (`classify.py:87`, set at `classify.py:513` when a row's last activity is later
   than the scan's start time). Live sessions write to their transcript during the 90 s scan, so which rows carry it
   changes every scan. The change detector never reads notes (`coord_watch/observation.py:52-59` lists its six fields)
   and the watcher reads a note only to mark a row unread (`UNREAD_NOTES`, `observation.py:37-48`), which does not hold
   this note. So dropping it from the quiet fingerprint hides nothing the watcher acts on. Dropping all notes would.

An incomplete scan will still differ from its neighbours (different sources cut). That is correct: it is not a quiet scan.
So LC3 needs (1) fixed as well.

Not verified: my nine ticks from 20:34 to 21:06Z (their reports were trimmed after one hour; my log kept only the hash).

## (3) run_mismatch

Verified: with no Orca identity, `_build_context` (`sweep/commands.py:563-586`) takes every ledger Run that
`ledger_entry_in_scope` keeps. The ledger has 16 Runs, 14 land in `scope.runs`, and the watcher needs exactly one
(`coord_watch/observation.py:241`). The ledger is fresh (rewritten 22:00Z by its own cron line).

## Proposed changes (not applied; one branch from `origin/integration` after the `--from` PR merges, three commits)

Order: P1, then P2, then P3. They are independent code changes.

### P1. A 7-day inactivity cutoff for Runs taken from the ledger (owner: yes). Fixes (1) and most of (3)

**What "last active" is.** The latest of: the Run's `updated_at` (`orchestration run-list`), and each of its Tasks'
`created_at` and `completed_at` (`task-list`). Worker times are left out (see "Checked" below).

**Where.**
- `sweep/ledger.py` `decide()` already holds the Run row and its Tasks, and the 7-day constant (`STALE_TASK_DAYS`, line 43)
  and time parser (`_as_dt`). It writes one new field per entry, `last_active_at` (ISO UTC). No new Orca call.
- `sweep/scope.py`: a sibling of `ledger_entry_in_scope`, `ledger_entry_recent(entry, now)`. `_build_context`
  (`commands.py:581-585`) keeps an entry only when both hold. An entry is dropped when `last_active_at` is more than 7
  days before the scan time. An entry that has a `live_worktree` reason is never dropped (its worktree is alive: the safe
  direction; no Run today is affected). An entry with no `last_active_at` (a ledger written before this change, or a
  Run added by hand with `--add`) falls back to the existing flag: dropped only when `stale_open_tasks_only` is true.
  Otherwise kept.
- The sweep header line says how many Runs were left out ("N Runs idle over 7 days left out"), so the cut is never silent
  (`ledger.source_line`, `ledger.py:637`).

**Why not the existing flag alone.** `stale_open_tasks_only` (`ledger.py:85-97`) is true for exactly the 11 Runs the
rule drops today, so on today's ledger it gives the same answer. But it only looks at unfinished Tasks' `created_at`: a Run
with one old `ready` Task and a Task completed yesterday would be called stale, though it is active. It stays as the
fallback for entries without `last_active_at`.

**Measured today** (`last_active.py`): 5 Runs stay, 11 drop, the same on all three rules.

| Run | Last active | Stays |
|---|---|---|
| run_194a4f5c4a71 COORD-IronClaude | Dec 14 | yes |
| run_0fa9528f505c (issue 1319) | Dec 13 | yes |
| run_611d3880a358 (issue 1209) | Dec 12 | yes |
| run_f26584d6197f, run_3f058860fb55 (issue 980 paid suite) | Dec 8 | yes |
| 11 others | Nov 4 to Dec 3 | no |

**Checked, as the coordinator asked.** `worker-list` rows carry no time field. `worker-show` does
(`worker.updatedAt`, `dispatch.completedAt`, `dispatch.dispatchedAt`, `worker.createdAt`), but it costs one call per worker
(595 calls for the 11 old Runs) and changes no verdict today. So workers are left out. A Run whose workers are active while
its own row and Tasks are idle for 7 days would drop, unless it holds a live worktree, which is the usual case; the
sessions still show in the report through their worktrees and transcripts.

**Consequence to record.** A Run idle for more than 7 days drops out of sweep reports even with unfinished Tasks. The rows
of the old Runs (237 "worktree removed: contract gone" rows today) leave the cron report.

**Tests** (the existing ledger tests, `tests/sweep/test_scope.py`, `tests/sweep/test_module_stages.py` next to the pin at
line 470):
- `decide` writes `last_active_at` as the latest of the Run's `updated_at` and the Tasks' two times; a Run created
  30 days ago and active 5 days ago stays, one created 15 days ago and last active 10 days ago drops (the owner's two
  examples, as test names);
- a Run with a live worktree and 30 idle days stays; an entry with no `last_active_at` follows `stale_open_tasks_only`;
- `_build_context` with no identity: the dropped Runs are not in `scope.runs`; the header line counts them;
- the existing pins (`test_scope.py:185`, `test_module_stages.py:470`) stay green: an entry with empty ids and no
  age data is still kept;
- a live-shaped fixture: a 16-Run ledger with 11 idle Runs gives 5 Runs;
- mutation check: remove the cutoff and the first test fails.

### P2. The watcher sends to the Run named `COORD-<RepoName>` (reusing `discover_project_run`). Fixes the rest of (3)

The 7-day rule leaves 5 Runs, so `scope.runs` is still not one Run. The watcher stops requiring that.

**What.** In `coord_watch`, a new step before `observe` finds the target Run: exactly one Run whose objective starts with
`COORD-<RepoName>` gives its id; none is `missing`, two or more `ambiguous`, a read failure `unreadable`; all three end the
tick with the existing token `run_mismatch` (no send, no state change, as today), and the cause goes in the payload.
`observe()` takes the id as an argument and no longer needs exactly one entry in `scope.runs` (it still checks that
`scope.runs` is a list of strings). The sweep and the watcher then agree with the ask relay (`asks/commands.py:51-68`).

**Reuse, and what it takes.** `relay.discover_project_run` (`asks/relay.py:236-301`) does the matching, but cannot be called
as it is from the engine worker:
1. It reads the repo name with `git remote get-url origin` in the current folder, and the worker runs in `/`
   (`sweep-engine.md:27`). It needs a `root` argument (`git -C <root> ...`). I would refactor it to take the name and the
   runner as arguments, so the relay and the watcher share one function and one matching rule (`_names_project`).
2. The watcher's allowlist is the one send argv (`policy.py`). The lookup needs two read-only argvs added to it:
   `orchestration run-list --json` and `git -C <root> remote get-url origin` (the engine `Allowlist` has a `git` field,
   `engine/contract.py:30`). The watcher stops being "the one argv"; the module docstring, `policy.py` and the allowlist
   table in `sweep-engine.md` change, and the call-site and zero-invocation pins are updated on purpose.
3. Cost: one extra Orca call (about 0.25 s) and one git call per tick, inside the watcher's 60 s.

**Why Orca's `run-list`, not the ledger.** `run-list` holds every Run (100 today), so the coordinator is found even when its
Run has been idle for more than 7 days and so dropped from `scope.runs`. A ledger lookup would then say `missing`.

**Tests** (`tests/coord_watch/test_module.py`, `test_observation.py`, `tests/asks/test_run_discovery.py`,
`tests/engine/test_allowlist_*`, `test_callsite_inventory.py`, `test_zero_invocation.py`):
- a scan with 5 Runs and one `COORD-<Repo>` Run in Orca: no `run_mismatch`, and the send goes to that Run (this replaces
  the tests that pin "zero or two Runs give `run_mismatch`", `test_observation.py:143` and `test_module.py:154`);
- zero, two, `COORD-IronClaude-tools`, another project's `COORD-` Run, unreadable `run-list`, unreadable origin: each gives
  `run_mismatch`, no send, no `watch.json` written;
- a COORD Run that is not in `scope.runs` is still found;
- the relay's own discovery tests stay green after the refactor;
- the allowlist and call-site pins accept exactly the two new read argvs and reject variants (an extra flag, a different
  subcommand, a write);
- mutation check: make the lookup return the first scope Run and the "two Runs" test fails.

### P3. The quiet fingerprint ignores order and the future note. Fixes (2)

**What.** In `contract.fingerprint`, normalize a copy of the payload before taking the paths: `rows` sorted by `row_id`,
each row's `notes` sorted and without `NOTE_FUTURE`, `sources` sorted by (name, unscanned). Whole rows are sorted, not each
path alone, so two rows swapping classes still changes the hash. `QUIET_FINGERPRINT_FIELDS` and `WATCH_CONSUMED_FIELDS`
stay as they are (the pin at `tests/sweep/test_watch_contract.py:155` stays green).

**Tests** (`tests/sweep/test_quiet_publication.py`, `test_watch_contract.py`):
- the same scan with `sources` and `rows` reordered and the future note on another row: equal fingerprints;
- two rows swap their classes: different fingerprints (pairing kept);
- a row gains `NOTE_CONTRACT_UNREADABLE`: different fingerprints;
- a pin that `NOTE_FUTURE` is not in the watcher's `UNREAD_NOTES`;
- six shuffled copies of one scan give six equal fingerprints (the LC3 shape);
- mutation check: remove the sort and the first test fails.

### (c) Documents to update in the same branch

- `docs/user-guide/run-ledger.md` line 15 ("No age cutoff exists ..."): replace with the 7-day rule, the `last_active_at`
  field, the live-worktree exception, the fallback for old entries, and the plain sentence that a Run idle for more than 7
  days drops out of sweep reports even with unfinished Tasks; also its list of kept Runs and the `--dry-run` sentence.
- `docs/developer-guide/sweep-engine.md`: where it says an identity-less tick takes the Run ledger (line 27 area and the
  stage-one text), the `run_mismatch` token (line 53: it is defined nowhere today), the watcher's allowlist (now one send
  plus two reads), and the open items that mention the Run choice.
- `docs/developer-guide/sweep-engine-runbook.md`: line 68 (the ledger prerequisite), the "Wake enabled" row (its second
  blocker is then gone), and one new check in the wake steps: "the watcher finds the coordinator Run".
- `docs/user-guide/orchestrator-mode.md`: only if it describes the ledger fallback (to check when the change is made).

### Not proposed

- A per-Run or per-call timing record in the report, and separating "never started" from "timed out" (`probes.py:458-475`):
  it would help the next diagnosis but changes the report format.
- Reading `git status` with 5 threads like the shows (20 to 27 s now): not needed once P1 is in; the scan then has 57 s
  of margin. The 90 s budget and its pins (`test_probes_allowlist.py:1136` and `:1496`, `test_registry_modules.py:62`)
  stay untouched.
- The coordinator's terminal handle on the cron line (changes on every restart, and it is a host edit).

## Not verified

- Whether the asks module, which reads the same cron scan, wants the rows of the old Runs. I found no reason it does (the
  ask relay already scans only the coordinator's Run).
- Timing was measured on a host that also ran its own cron ticks and other sessions, so figures have a spread of several
  seconds (git reads 20.3 to 27.5 s across runs).
- Whether Orca's `run-list` `updated_at` is reliable for Runs that stay open and do real work (here most Runs keep it equal
  to `created_at`, which is why Task times are in the rule).

## Revision 1

- Replaces package: TASK-WF-findingsAndFixPr-20261214-222106 (archived under .dev/tasks/archive/TASK-WF-findingsAndFixPr-20261214-222106/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1347/.dev/reflect/pre-findingsAndFixPr-20261214222708/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
