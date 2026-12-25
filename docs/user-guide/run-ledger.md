# Run ledger

The Run ledger is a small JSON file that lists the Orca Runs worth sweeping. `/sc:sweep` reads its Run ids from it when you name no Run and none is bound to the terminal. Orca keeps every Run for ever and has no open or settled status, so without the ledger the sweep either needs `--run <id>` or has to read every Run (on one host, reading all 62 Runs took 48.6 s and printed a 3,666-line report).

A `superclaude engine tick` that has no Orca identity (cron gives it none) reads this ledger to find the Runs; in a terminal that Orca has bound to a Run it uses that Run. So keep the ledger job running (see [Sweep Engine](../developer-guide/sweep-engine.md#the-four-answers)).

Source issue: IronbellyOrg/IronClaude#895. The schedule and the hook registration below are adopted and registered by Coder issue 545, not by this work: nothing here installs, schedules or registers anything.

## What it is and where it lives

- Built by `superclaude sweep ledger`. It is deterministic: it makes five kinds of read-only Orca call (`run-list`, `worktree list`, `task-list`, `worker-list` and `worker-show`, see "Dating a Run" below) and runs no model. It reads every page of `run-list` (100 Runs a page, at most 20 pages), so it makes one `task-list` call for every Run on the host except the legacy one. It also reads the workers (`worker-list`) of every Run it keeps, to mark a running one. It finds the Orca CLI as `ORCA_CLI_COMMAND` when that is set (that one only), else `orca-ide`, else `orca` (`engine/orca.py`), unlike `sweep run`, which never uses bare `orca`.
- File: `${XDG_STATE_HOME:-~/.local/state}/superclaude/run-ledger.json`. Use `--ledger <path>` or the environment variable `SUPERCLAUDE_RUN_LEDGER` to point somewhere else. It is never written inside a repository, so there is nothing to stage or ignore.
- A Run is kept when any one of these holds (the legacy Run `run_legacy_local` is always left out):
  - a worker of the Run used a worktree that Orca still lists, the main checkout included;
  - the Run has a Task whose status is not `completed`, `failed` or `cancelled` (the file lists it, but the sweep still leaves it out when it has been idle for more than 7 days, see the cutoff below);
  - the Run was created since the previous build (24 hours back when there is no readable previous ledger).
- It is rebuilt from scratch every time, so a settled Run drops out on the next build. The file still lists every Run that meets a rule above, however old; the 7-day cutoff below is applied when the sweep reads it. `superclaude sweep ledger --dry-run` prints how many Runs are held in only by an old `ready` or `blocked` Task (the count `open_task_stale_7d_only`).
- **7-day cutoff.** Each Run the build lists carries `last_active_at`: the latest of the Run's `updated_at` and its Tasks' `created_at` and `completed_at` (the Run's `created_at` when it has no `updated_at`). When the sweep takes its Run ids from the ledger (no `--run`, no bound Run), it leaves out a Run whose `last_active_at` is more than 7 days old, unless the Run holds a live worktree, was just added by the hook (`hook_added`) or has an objective starting with `COORD-` (a coordinator Run). The sweep reads the coordinator Run of this project (`COORD-<main checkout folder name>`) first, then Runs with a running worker, then the rest by newest activity, and keeps the last 25 s of its time budget for the worktree and transcript reads (skipped Orca calls show as unscanned). So a Run created 30 days ago and last active 5 days ago is swept, and a Run created 15 days ago and last active 10 days ago is not. An entry written before this field existed has no `last_active_at`; it is left out only when it is held in by old `ready` or `blocked` Tasks alone, as before. The sweep header says how many Runs the cutoff left out ("N Runs idle over 7 days left out"). A Run idle for more than 7 days drops out of sweep reports even with unfinished Tasks. The live-worktree check runs only for Runs not already held in by an unfinished Task or by the 24-hour rule, so a Run held in by an unfinished Task alone is judged by its age. A worker that Orca reports as live and in progress counts as activity: the build dates such a Run now (see "Dating a Run"). A running worker that Orca cannot confirm as live does not do that. `--run <id>` is never cut: a Run you name is always read.
- **Dating a Run.** Current Orca sends no time on Run or Task rows, so for a kept Run with no usable time the build sets `last_active_at` itself. A worker Orca reports as live and in progress dates the Run now. Otherwise the build compares a fingerprint of the Run's Task statuses and worker results (`state`) with the previous build: unchanged keeps the date, changed dates it now. A Run that a previous ledger built this way (top-level `dating: 1`) does not list is dated now too. Any other Run with no earlier record to compare with takes the start or finish time of its newest Dispatch from one `worker-show` call; only those two times are used, and with no Dispatch or no readable reply it is dated now. A Run that has an Orca time has its workers read too: a running one is marked, and a live one dates the Run now. A Run left out by the cutoff drops its open `blocked` questions and frozen-plan marks from the report, and a session whose worktree still exists can return as a row built from its log. The entry records `live_workers: true` when a worker is in progress and not exited.
- Safe failure: on any Orca failure, or on a result that looks broken (no worktrees listed, no Runs listed while a ledger exists, or zero Runs kept while the old ledger had Runs and a Run is under 24 hours old), the old ledger is left untouched, one reason starting `orca-failure:` or `implausible:` goes to stderr, and the exit code is 1. Exit 2 is a usage error and exit 3 is a lock timeout. `--accept-empty` overrides only the zero-Runs check.
- `superclaude sweep ledger --add <run_id>` appends one Run to the existing ledger at once, with no Orca call. The hook below uses it.
- The ledger file also holds one more field, `last_scan_at`: the time of the last complete ask scan, written by `superclaude asks relay` (new since 6.1.0; see [Ask relay](orchestrator-mode.md#ask-relay)). `--check` writes it only when it finds nothing to relay, and `--send` writes it after a complete scan; a scan whose payload has no usable root counts as coverage unknown and writes nothing. It is absent until the first scan, a rebuild carries it over, and the relay never creates a ledger just to hold it (with no readable ledger the time is not recorded). The sweep report reads it to show whether the ask safety net has lapsed.

## Schedule for Coder#545 to register

Recommended: a system crontab entry, every 30 minutes at off-peak minutes, wrapped in `flock -n`, with an explicit `PATH` that holds the folder of the Orca CLI shim and of `superclaude`, appending output to a log under `${XDG_STATE_HOME:-~/.local/state}/superclaude/`:

```text
PATH=<folder of superclaude>:<folder of the Orca CLI shim>:/usr/local/bin:/usr/bin:/bin
17,47 * * * * flock -n "$HOME/.local/state/superclaude/run-ledger.cron.lock" superclaude sweep ledger >> "$HOME/.local/state/superclaude/run-ledger.cron.log" 2>&1
```

Why a system crontab:

- it survives Claude sessions and Orca restarts;
- it needs no model;
- a failed build exits non-zero and its reason lands in the log.

A cron that lives only inside a Claude session dies with the session, which is the problem being fixed. Whether an Orca automation can run a non-model command is UNVERIFIED, so it is not recommended.

Fallback if Orca needs a desktop session socket that a plain cron job lacks (UNVERIFIED): run the same command line from a session cron.

In Coder the crontab is rewritten on every boot, so a hand-edited crontab is lost; the entry has to be part of what Coder generates. That is the work of Coder#545.

When the schedule dies, `/sc:sweep` still runs from the old ledger, and its report header says `ledger is N min old` once the ledger is over 90 minutes old (three missed 30-minute builds).

## Hook registration for Coder#545 to register

The hook script is `run-ledger-record.sh`. The installer puts it in `~/.claude/hooks/`; it is deliberately not registered by the installer. After a Bash call that ran `orca orchestration run-create` or `orca orchestration worker-start`, it appends that Run to the ledger at once with `superclaude sweep ledger --add <id>`. It never blocks (it always exits 0, and prints nothing), and when it finds no Run id it appends one line to `${XDG_STATE_HOME:-~/.local/state}/superclaude/run-ledger-hook.log`; the next build then picks the Run up through its 24-hour "created since" rule.

Registration entry, under `hooks.PostToolUse` in Claude Code's `settings.json`:

```json
{"matcher":"Bash","hooks":[{"type":"command","command":"~/.claude/hooks/run-ledger-record.sh"}]}
```

Evidence for the design: one real `run-create` call printed the new Run's id in its result (`result.run.id`), so a hook can read it. The hook's input shape is taken from the Claude Code hooks reference; the `tool_response` of a live Bash call was not captured, so the script accepts it as a string or an object. A scratch Run (`run_e97be8837462`) was created for that test; Orca cannot delete it.

## Pre-install check

Before the cron line is registered, on the target host:

```text
command -v superclaude
env -i HOME=$HOME PATH=<the cron PATH> superclaude sweep ledger --dry-run
```

`command -v superclaude` must print a path, and the second command must exit 0. It proves the stripped cron environment finds `superclaude` and reaches Orca. If it fails, the message says `orca not found or Orca app not running` (exit 1, old ledger kept). Where `superclaude` lives on the target host (for example a pipx folder) is UNVERIFIED until this is run there.

## After an Orca database reset

An Orca reset removes every Run, so `run-list` returns none while an old ledger still exists. Every build then exits `implausible:` and keeps the old file. Remove the old ledger file by hand once; the next build starts from the 24-hour rule.
