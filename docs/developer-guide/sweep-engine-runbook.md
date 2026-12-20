# Sweep Engine runbook (issue 1347)

This runbook holds the live steps of the Sweep Engine stage 2 work, each written as text for a person to run after the owner's go. No agent runs any entry in it on its own: every entry needs the owner's go, given in chat or relayed by the coordinator. The results table says what has been run. The code those entries start is described in [sweep-engine.md](sweep-engine.md).

## Contents

1. [Results table](#results-table)
2. [X-006 live send check](#x-006-live-send-check)
3. [Cron cutover (FU-4)](#cron-cutover-fu-4)
4. [Workspace cron line](#workspace-cron-line)
5. [Rollback](#rollback)
6. [Persistence of the cron line](#persistence-of-the-cron-line)
7. [Retire the in-chat prompt (LC8) and LC9](#retire-the-in-chat-prompt-lc8-and-lc9)
8. [State recovery](#state-recovery)

## Results table

The rows below are dated records of one host (2026-12-14 and 2026-12-15). They were not re-run or re-read for tag `v6.4.0`: UNVERIFIED as the present state of that host. The commands and the code behind them match tag `v6.4.0`: `superclaude engine` is registered in `main.py`, and its `tick` and `status` commands, the three modules and the `--from coord-watch` send template are in the tag.

One row per owner gate. After the owner's go and a real run, the agent that ran the entry writes the result into this table in its pull request. The owner never writes a file.

| Gate | Entry | Result |
|---|---|---|
| X-006 | [X-006 live send check](#x-006-live-send-check) | **Met on 2026-12-14 at 23:53Z, on the re-run with `--from coord-watch`.** Re-run (the coordinator relayed it after PR 1372 merged as `1945358bf`): the engine build was replaced first (see the cron install row), then a new scratch Run `run_843463202fc7` (objective "X006 scratch send check (rerun with --from coord-watch)") and one temporary cron line `53 23 14 12 *` that ran the wrapper once. The wrapper wrote exit code 0 and `ok` true with message `msg_582ddba5c72b`, `from_handle` `coord-watch`, body `[SWEEP-CHANGE] x006`, payload `{"source":"coord-watch","version":1}`; the cron process again had only HOME, LOGNAME, PATH, PWD, SHELL, SHLVL and `_`. `check --peek --json` showed that one message, with the first body line and payload `source` the pass rule asks for. The temporary line was removed by filtering that one line out of the live crontab, and `crontab.after` equals `crontab.before` (files in `/home/coder/.local/state/superclaude/engine/x006/rerun-20261214/`). Step 6 (wrong handle) was not repeated: the first run already showed it. **First run, earlier the same day: failed, with the template as it was then (no `--from`).** Owner's go relayed by the coordinator ("2. Turn them all on"). Scratch Run `run_349891d89b11`. The wrapper fired from cron at 20:28:01Z and wrote exit code 1 and `{"ok": false, "error": {"code": "no_active_sender_terminal", "message": "Could not determine the sender terminal for this orchestration command. Pass --from with your own terminal's handle ..."}}`; the cron process had only HOME, LOGNAME, PATH, PWD, SHELL, SHLVL and `_`. The temporary line was removed and `crontab.after` equals `crontab.before`; `check --peek` showed an empty inbox. **Wrong-handle send (step 6): accepted** (`ok` true, stored as `msg_ca7c7e9effe0` with `from_handle x006-no-such-handle`), so Orca accepts any `--from` name. Change made after it: the send template now carries the fixed `--from coord-watch` (PR 1372). |
| Cron install (FU-4) | Cron cutover | **Stage one installed on 2026-12-14 at 20:30Z, still running.** One line, nothing else changed (`cutover/crontab.after` differs from `crontab.before` by that line only): `* * * * * ORCA_CLI_COMMAND=/home/coder/.config/orca/linux-orca-cli-shim/orca /home/coder/.aidev/engine-venv/bin/superclaude engine tick --module sweep --root /home/coder/workspaces/IronClaude >> /home/coder/.aidev/logs/engine-tick.log 2>&1`. The engine was then a frozen, non-editable build of `integration` at `f35f298da` in `/home/coder/.aidev/engine-venv`; `/usr/local/bin/superclaude` was not touched. **Engine build replaced on 2026-12-14 at 23:50Z:** a new frozen build of `integration` at `1945358bf` (version 6.3.0) was installed into `engine-venv.new` and swapped in between two ticks (the old one is kept as `/home/coder/.aidev/engine-venv.f35f298da`); the cron line and the crontab were not changed. The swap needed one repair: the venv's scripts name their own folder, so the `engine-venv.new` path was rewritten to `engine-venv` in the 14 files of `bin/` and the stale compiled files were deleted, before the next tick. The first sweep run by the new build started at 23:54:02Z, took 80 s (`success`) and `engine status` showed `sweep` healthy (the sweep that ended at 23:50:28Z, the second the swap was made, ran under the old build). `superclaude sweep ledger` was run by hand first. One hand tick printed `status` `ran`. After two cron ticks (`success`, 82 s and 84 s) `engine status` showed `sweep` healthy and `coord_watch` unhealthy with no record, as expected. **Findings:** (1) the sweep takes 81 to 92 s of its 90 s budget on this host; three of nine ticks between 20:59 and 21:06 ended `degraded` with `coverage_incomplete` (91 to 92 s) and a retry then succeeded, so "healthy" comes and goes. (2) The stage one log `engine-tick.log` has no rotation (about 0.4 MB a day). (3) The sweep's normal history trim deleted 4 tracked old `.dev/sweeps` report files in the main checkout. (4) A hand tick run from a terminal that `run-create` bound to the scratch Run wrote a `latest.json` scoped to that Run until the next cron scan replaced it. |
| Wake enabled (G3) | Cron cutover, stage two | **Stage two installed on 2026-12-15 at 02:43:15Z; the watcher has not seeded, so no wake has been sent.** The blocker of 2026-12-14 (14 Runs in the scan) is gone: the watcher now finds the `COORD-IronClaude` Run itself (`run_194a4f5c4a71`, exactly one; the read-only check of the cutover section and the module's own lookup both found it, 0.18 s), and the Run ledger fallback leaves out Runs idle for more than 7 days (a sweep read 5 Runs and took 28 to 32 s, where it took 77 to 89 s before). The engine build is a frozen build of `integration` at `0d1727401` (version 6.3.0) in `/home/coder/.aidev/engine-venv` (the two older builds are kept as `engine-venv.1945358bf` and `engine-venv.f35f298da`). The owner's go: "2. Turn them all on" (relayed by the coordinator). The one crontab line changed, `--module sweep` removed (`stage2/crontab.before` and `crontab.after` differ by that line only). **Finding:** every coordinator tick since 02:44Z (five by 03:00Z) ended `coord_watch` `degraded` with `not_seeded`: the first scan is never complete, because 14 old finished workers (9 with "contract not readable", 5 with "exited; fenced evidence not readable") are rows the watcher counts as unread, and a complete scan needs none. Nothing is sent while the watcher is not seeded, so the wake is installed but silent. Whether the watcher may seed with known, stable unread rows is a design decision for the owner. |
| LC3 | six quiet ticks give six equal fingerprints | **Met on 2026-12-15** (after the order-free fingerprint of the 2026-12-15 fix; it was not met on 2026-12-14, when nine published scans had nine different fingerprints). The sweep published at 02:29:02Z, then ticks at 02:34, 02:39, 02:44, 02:49 and 02:54Z published nothing (quiet), and the next published pair, at 02:59:02Z (the 30-minute freshness cap), carries the same fingerprint `3da3d871...d356`: seven equal fingerprints in a row. |
| LC4 | a coordinator handles one `[SWEEP-CHANGE]` wake | **Not run.** No wake was sent: the watcher is `not_seeded` (see the "Wake enabled" row). |
| Run ledger line | the `aidev02-run-ledger` crontab line | **Changed on 2026-12-15 at 02:45:10Z, with the owner's go** ("yes, change appeoved", relayed by the coordinator): the line now runs `/home/coder/.aidev/engine-venv/bin/superclaude sweep ledger` (the `[ -x ... ]` guard names the same binary); its `ORCA_CLI_COMMAND`, `flock` and log are unchanged (`ledger-line/crontab.before` and `crontab.after` differ by that line only). The 03:00:01Z rebuild wrote `last_active_at` on all 16 entries (before: none, built by the installed 6.1.0). **This line is rewritten at every boot** (the crontab is managed) **until Coder#634**, so after a restart it runs `/usr/local/bin/superclaude` again and the ledger loses `last_active_at` (the stale-flag cut still applies); put the line back by hand until then. |
| LC8 | the coordinator's in-chat recurring prompt is retired | not run (not part of the go) |

## X-006 live send check

**What it answers.** Can a process that cron starts, outside any Orca session, send one `status` message to an Orca Run with `orca orchestration send`? The wake of the change watcher depends on the answer: without it the watcher module cannot send, and gate G3 (enable the wake) stays closed.

**Owner's go line.** The owner types `go X-006` in chat. Without that line nothing below is run. The go covers: creating one scratch Run, installing one temporary cron line and removing it after its first run, and sending two messages to the scratch Run.

**Scratch Run rule.** The check never sends to a coordinator's real Run. The owner approves one new scratch Run, created with `orca orchestration run-create --objective "X006 scratch send check" --json`. Its objective must not start with `COORD-`, so no coordinator ever binds it (the Run rule of the worker contract binds only Runs whose objective starts with `COORD-<RepoName>`). Note the Run id the command prints; it is `<scratch-run-id>` below.

**Steps.**

1. Copy the crontab before the change: `crontab -l > <absolute path of the engine state folder>/x006/crontab.before`.
2. Write the wrapper `<absolute path of the engine state folder>/x006/x006-send.sh`. It takes the scratch Run id as its one argument, runs the exact send argv below with the absolute path of the Orca command, and writes three things to `<absolute path of the engine state folder>/x006/result.txt`: the exit code, the stdout of the send, and the names (never the values) of the environment variables the process had. It writes nothing else and prints no secret.
3. Install one temporary cron line that runs the wrapper once, a few minutes ahead, for example `<minute> <hour> <day of month> <month> * <absolute path of x006-send.sh> <scratch-run-id>`. Cron has no `PATH`, so every path in the wrapper and in the line is absolute.
4. After the line has fired once, remove it: restore the crontab with `crontab <absolute path of the engine state folder>/x006/crontab.before`, then copy the crontab again to `crontab.after` and compare the two files.
5. Read the scratch Run's inbox without marking anything read: `orca orchestration check --run <scratch-run-id> --peek --json`.
6. Send once more with a handle that does not exist, to learn whether Orca accepts an unknown sender silently or refuses it (variant below). Run this send from a terminal, not from cron.

**Exact send argv.** This is the message the watcher will send, minus the real Run id and event text. It carries the fixed sender name `--from coord-watch`, which is no terminal's handle: the first live run (2026-12-14) showed that a send from cron without `--from` is refused with `no_active_sender_terminal`, and that Orca accepts any name there.

```x006-send
orca orchestration send --to run:<scratch-run-id> --type status --subject "X006 send check" --body "[SWEEP-CHANGE] x006" --payload '{"source":"coord-watch","version":1}' --from coord-watch --json
```

**Wrong-handle variant.** The same argv with a different `--from` value, used only in step 6.

```x006-wrong-from
orca orchestration send --to run:<scratch-run-id> --type status --subject "X006 send check" --body "[SWEEP-CHANGE] x006" --payload '{"source":"coord-watch","version":1}' --from x006-no-such-handle --json
```

**Pass rule.** All of these hold: the wrapper's exit code in `result.txt` is 0; the send printed JSON with `ok` true and a message id; and the `check --peek` of step 5 shows the message with the first body line `[SWEEP-CHANGE] x006` and a payload whose `source` is `coord-watch`. Record in the results table whether the wrong-handle send of step 6 was refused or accepted.

**Fail action.** If the exit code is not 0, the JSON has no `ok` true, or the message is missing from the inbox, X-006 is not met. Record the exit code and the stdout line in the results table. A failure of X-006 keeps gate G3 closed (the wake is not enabled) and stops the wake send of the change watcher (Task 9 of the plan) from being switched on; the owner decides the next step. The first run failed this way and the template then gained the fixed `--from coord-watch` in a reviewed change; a template change is never made in this file.

## Cron cutover (FU-4)

Stage one was installed on 2026-12-14 and stage two on 2026-12-15 (results table); the watcher has not seeded yet, so no wake has been sent. Stage one installs the engine's cron line so the tick runs the sweep module only (no model, no wake). Stage two removes the `--module sweep` limit so the change watcher runs too (gate G3). Each stage needs its own owner go in chat: `go cron` for stage one, `go wake` for stage two.

**Preconditions.**

- The installed `superclaude` answers `superclaude engine --help`. On 2026-12-14 the installed `superclaude` on the host had no `engine` command, so it must first be replaced by a build that has it (see [Persistence of the cron line](#persistence-of-the-cron-line)). Every build from tag `v6.4.0` on has it.
- `superclaude sweep ledger` has run, because a tick that has no Orca identity (cron has none) takes the Run ledger. Run it once by hand before the first tick. That fallback leaves out Runs idle for more than 7 days unless they hold a live worktree or were just added by the hook (`docs/user-guide/run-ledger.md`).
- Find each absolute path first: `command -v superclaude`, the Orca command (the Orca shim path the existing managed crontab lines use), the checkout root, and a log file path. Cron has no `PATH`, so every path in the line is absolute.

**Stage one line.** It is the line of [sweep-engine.md](sweep-engine.md) with `--module sweep` added:

```cron-stage-one
* * * * * ORCA_CLI_COMMAND=<absolute path of the Orca CLI> <absolute path of superclaude> engine tick --module sweep --root <absolute path of the checkout> >> <absolute path of a log file> 2>&1
```

**Steps for stage one.**

1. Copy the crontab: `crontab -l > <absolute path of the engine state folder>/cutover/crontab.before`.
2. Add the stage one line and nothing else.
3. Copy the crontab again to `crontab.after` and compare it with `crontab.before`: only the new line differs.
4. Verify after two minutes: `crontab -l` shows the line; one hand run of the same command prints one JSON object with a `status` of `ran`, `nothing_due` or `skipped_overlap`; after two ticks `superclaude engine status --root <absolute path of the checkout>` reports the `sweep` module healthy, which means its last complete scan is under 600 seconds old. The `coord_watch` row is expected to be unhealthy with no record while stage one runs.

**Stage two line.** The same line without `--module`:

```cron-stage-two
* * * * * ORCA_CLI_COMMAND=<absolute path of the Orca CLI> <absolute path of superclaude> engine tick --root <absolute path of the checkout> >> <absolute path of a log file> 2>&1
```

**Check before the owner's go for stage two: the watcher finds the coordinator Run.** It is read-only and starts no send. Two commands: `git -C <absolute path of the checkout> remote get-url origin` gives the repository name (the last part of the URL, without `.git`), and `orca orchestration run-list --json` must show exactly one Run whose objective starts with `COORD-<RepoName>`. The match is case-sensitive, and the name must end at the end of the objective or at a character that is not a letter, digit, dot, underscore or hyphen, so `COORD-IronClaude: relay` and `COORD-IronClaude` match `IronClaude` and `COORD-IronClaude-tools` does not. No Run is `missing`, two or more are `ambiguous`; either leaves the watcher ending every tick with `run_mismatch`, and nothing is sent. Run no `engine tick` for this check: a tick with the watcher on can send a real wake.

Stage two starts only when X-006 is met (results table), the check above shows exactly one coordinator Run, and `engine status` shows the `sweep` module healthy. Replace the stage one line with the stage two line, then record live checks LC3 (six quiet ticks give six equal fingerprints) and LC4 (a coordinator handles one `[SWEEP-CHANGE]` wake) in the results table. The first tick after the change may send one capped `bootstrap` wake that lists the outstanding decisions, because the first seed of the watcher sends those once.

## Workspace cron line

Issue 1561. The cron line above scans one folder, `--root`. The Coder template points it at `${HOME}/.aidev/engine-root`, an empty folder that is not a git checkout, so the sweep sees no project at all while it reports `success`. `engine tick --workspace <folder>` fixes that: one tick scans every ready checkout directly under the folder, one after the other, the least recently scanned first, each with its own state folder, tick lock and `.dev/sweeps` reports. A checkout is ready when its `.git` is a real folder and its `HEAD` resolves, so a clone that is still being written waits for the next tick. A folder that holds no ready checkout prints `no_project` and starts nothing; a folder that has never held one also leaves no file behind. A tick has 210 seconds to use (the 240-second tick minus 30 seconds of overhead). Each project gets at most the summed timeouts of the modules the tick may run (100 seconds with `--module sweep`, 145 with `--module asks`, which runs the sweep first, 205 without a module), and never more than what is left of the 210 seconds less 35 seconds for its own overhead and kill grace; a project that would get under 20 seconds of work time (fewer than 55 seconds left) is `deferred` to the next tick, together with every later one. When every project is deferred, nothing ran and the overall `status` is `deferred`, not `ran`. The tick also reads the repositories Orca lists (`orca repo list --json`) when Orca answers, and it works without Orca. That call is made as the worker's own children are: in the worker's folder with the worker's filtered environment, so an Orca executable that sits in the folder the tick was started from, or in the workspace, is never run. Every project's worker gets that same filtered environment: no `PATH`, `ORCA_CLI_COMMAND`, loader or `PYTHONPATH` entry under the workspace or under the repository the tick was started in (the topmost folder with a `.git` at or above the start folder; a start folder that is no checkout, such as a cron job's home folder, keeps its own installations), and no `ORCA_AGENT_SESSION_ID` or `ORCA_TERMINAL_HANDLE`, so the sweep of one project never binds to the Run of the terminal that started the tick.

**Workspace line.** It has the shape of the stage-one line, with `--workspace` in place of `--root`. `--module sweep` stays: lifting it is the owner's `go wake` for stage two, which this change does not give.

```cron-workspace
* * * * * ORCA_CLI_COMMAND=<absolute path of the Orca CLI> <absolute path of superclaude> engine tick --module sweep --workspace <absolute path of the workspace folder> >> <absolute path of a log file> 2>&1
```

**Exclude file.** The engine skips every folder named in `~/.aidev/engine-exclude`, one absolute path per line; a file that exists but cannot be read stops the tick with `exclude_unreadable` (exit 1), so nothing is scanned by mistake. The file belongs to the host, not to this repository, and this runbook neither creates nor edits it. The three folders under `/home/coder/workspaces` found today that are not projects, and so belong in that file, are `/home/coder/workspaces/orchestrator-sandbox`, `/home/coder/workspaces/rehearsal-release-testing-20261216` and `/home/coder/workspaces/run-evidence`.

**Coder handoff (a separate pull request in the Coder repository).** This repository makes no change there. The template change that carries the line is its own pull request, with this content:

- The template writes the `--module sweep --workspace ${HOME}/workspaces` line, guarded by `[ -d ${HOME}/workspaces ]`, only when `superclaude engine tick --help` lists `--workspace`. When the help does not list it, the template writes today's `--root ${HOME}/.aidev/engine-root` line unchanged and keeps the `mkdir -p` of the engine-root folder for that line. It drops that `mkdir -p` only when it writes the new line. Its own test uses a stub `superclaude` whose help lists `--workspace` and one whose help does not.
- Rollout order: this repository ships and is installed first, and the template follows. Rollback: revert the template change; the old `--root` line still works, and the old engine-root state and reports stay where they are.

**Open items for the owner.** Neither is built: a scan writes `.dev/sweeps/` into every checkout it scans, foreign repositories included, and projects are scanned one after the other, not in parallel. The scan time with 25 or more worktrees is not measured.

## Rollback

Remove the engine line (stage one or two) and restore the copy: `crontab <absolute path of the engine state folder>/cutover/crontab.before`. Delete nothing else: the engine state folder stays in place, because it holds the stamps that `engine status` reads and the watcher's `watch.json`. After a rollback the coordinator's own five-minute pass of the worker contract (WC-16) is the live rule again.

## Persistence of the cron line

The host crontab is marked "managed: rewritten on every boot", so a line added by hand is lost at the next boot. The owner chose route B at gate G2 on 2026-12-14: "1347 - b for now for testing, once validated then via coder template change, needs issue made on coder project". So, while testing, the cron line and a `superclaude` that has the `engine` command are put on the host by hand and put back after each boot. After the testing is validated, the Coder template change carries both, and it is tracked as IronbellyOrg/Coder#634. This plan installs nothing: it only writes this text.

## Retire the in-chat prompt (LC8) and LC9

LC8 is a coordinator step, done in the coordinator's own session after stage two, LC3 and LC4 are recorded: the coordinator stops its recurring in-chat prompt for the five-minute pass, confirms by a re-read of its own scheduled tasks that none is left, and notes the result in the results table. LC9 is checked at the next workspace restart: `crontab -l` shows whether the engine line is still there. Under route B it will not be, which is the reason the line is put back by hand until Coder#634 is done.

## State recovery

When `superclaude engine status` shows the `coord_watch` module `degraded` with the reason `state_invalid`, its `watch.json` is unreadable, not an object or of an unknown version, and the module keeps it unchanged and sends nothing. Recovery needs the owner's go (`go recover`) and is not run by the plan. It keeps a quarantine copy: rename `watch.json` to `watch.json.invalid-<UTC time>` in the same folder (the old bytes are kept). After the quarantine copy a new epoch follows and the next complete tick sends one capped full-state `bootstrap` event (at most 20 lines plus "and N more"), never a silent re-seed. When that event is accepted, the module renames the sibling to `watch.json.recovered-<UTC time>`.
