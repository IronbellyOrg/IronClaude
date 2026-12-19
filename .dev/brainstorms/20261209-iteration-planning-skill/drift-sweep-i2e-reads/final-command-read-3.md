sha256 of the file the reader was given: 8b3f7cd4a3bcdeddadb7988181097889052a7e2b18689b59b73bda7048c7d4a8
reader prompt: ./artifacts/reader-prompts/final-command-read-3.md

Read of `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/commands/iteration-plan.md` against the code. I found one A (text states something wrong), two O (text omits a condition), and a few N. Everything else I checked held. Paths below are under `src/superclaude/skills/sc-iteration-plan-protocol/` unless absolute.

## Disagreements (A and O)

**A1. The `dir=` rule has exceptions the text does not list (COMPLETE-CLAIMING).**
- Text, `--resume` cell: "every built verb that has opened a run prints the absolute run folder as `dir=` (an `intake --run` call that stops before its live reads end prints none, and so does `status --stop` for a wait code or a code that prints no block)". The `--status` cell repeats "printed as `dir=`".
- Code: `status` is registered with `needs_run=False` (`scripts/iterplan.py:2551`). In `_main` (`iterplan.py:385-416`) `run` therefore stays `None`, and the driver adds `dir=` only `if run:` (line 411). `_status` opens the run itself (line 2525) and puts `dir` into its own success kv (line 2540).
- Any error raised inside `_status` after `open_run` goes through `_error_result` with no `dir=`.
- Two such errors are reachable:
  - `status --final` refused by `closeout.check_lock` with `E-ITER-RUN-LOCKED` (`iterplan.py:2527`, `lib/closeout.py:463-475`). The run was opened and no `dir=` is printed.
  - `--status` stopped by `E-ITER-CONFIG-INVALID` from `ConfigError` in `_write_status` / `_status_inputs` (`iterplan.py:2478-2490`; `ConfigError` is not in the caught tuple at line 2483). The `--status` cell names this stop itself, and it prints no `dir=`.
- So "every built verb that has opened a run" plus a closed list of two exceptions is wrong.

**O1. `--amend-config`: for a wait, the file is taken in anyway.**
- Text: "the wave 0 checks run again before the file is taken in, so a wave 0 stop or wait can end the call".
- Code: `gather` runs first (`iterplan.py:593`). A stop raises there, before `intake.amend`, so nothing is taken in. A wait is only returned in `waits` and does not stop the flow. `intake.amend` still runs at line 607 (`lib/intake.py:681-705`): it appends the `config-change` rulings, replaces `config.lock.json` and moves the baseline. The wait is returned afterwards (`iterplan.py:631-639`).
- So with a wait the call ends in the wait, but the edited file has already been loaded and the waves are stale. The text reads as if a wait also precedes the take-in.

**O2. Repeat `apply --approved`: `already-correct` holds only for the first repeat.**
- Text (Will, last long bullet): "(one a repeat `apply --approved` found already set holds `already-correct` and is left to a person)".
- Code: `_approve` returns `already-correct` only when the journal's last state of that `approved` row is `verified` (`lib/apply.py:477-481`, from `self.prior`, `apply.py:349-351`).
- After a first repeat, the last state is `already-correct`. On the next repeat `prior` is no longer `verified`, the issue's Approved value is not empty, and the row is journaled `drift` with "the issue is already approved; the skill never writes over a set value" (`apply.py:489-499`).
- `ready-check` then leaves that story to a person under "its approved row is drift" (`lib/readycheck.py:350-357`).
- The text gives one outcome for every repeat; for the second and later repeats it is `drift`.

## Notes (N)

- **Line 4, "writes the approved rows to the board":** the wave 11 rows also write to issues (assignee, trigger label, Approved field), not only the board (`lib/apply.py:283-295`). The Boundaries section is accurate.
- **`--status` cell, "takes the group and other permission bits off the folder":** `open_run` calls `tighten` on every folder and file under the run folder (`lib/state.py:91-116`), for every verb that opens a run, not only `status`.
- **Will Not, condition (b), "a whole second has passed between them":** the guard compares whole-second counters, `int(clock.timestamp()) - int(label_time.timestamp()) < 1` (`lib/gh.py:702`). That is a change of second value, not a full 1.0 s elapsed.
- **`--take-over` cell:** it also removes the worker's `.binding` file (`lib/workers.py:298-301`, `599-616`), not only the pointer.

## What held (compared, no disagreement)

- **Scope and waves**
  - Waves 0 to 7, 9, 10, 11 and 13 are built; waves 8 and 12 are not (`data/vocabulary.json` `unbuilt_waves` is `[8,12]`).
  - `pull --refresh` and `pairs --new` are not built (`iterplan.py:672-676`, `1237-1243`).
  - The live check comes before the plan review, because `qa.plan_stale` needs `apply-plan.tsv` from `plan-writes` (`iterplan.py:1902-1910`).
  - The `ClickUp:` line is exactly `ClickUp: not called (not built in this version)` and is written by `status --final` (`lib/closeout.py:59,484-485`).
- **Run folder and `--iteration`**
  - Default team file: `~/.config/superclaude/iteration-plan.json` (`lib/config.py:20`).
  - `--iteration` matches the exact, case-sensitive title among active and completed iterations. The default is the earliest start after today in the `time_zone`. Both failures give `E-ITER-NO-ITERATION` (`lib/intake.py:147-224`, `469`).
  - The run folder is `<slug(title)>-<UTC yyyymmdd-hhmm>`, and an existing folder gives `E-ITER-RUN-LOCKED`. The run root is the team file's `run_root` or `~/.local/state/superclaude/iteration-plan/runs`, and a relative `run_root` resolves from the current folder (`lib/state.py:119-139`, `lib/intake.py:633`).
  - An unknown run folder gives `E-ITER-RUN-NOT-FOUND` (`state.py:109-116`).
- **`--resume` stops**
  - Resume continues at the first stale or unfinished wave (`state.next_wave`).
  - A run closed by `--final` has no lock, so `hold` and `take_over` refuse it.
  - An installed-file stop is set only by `check_install`. It is checked at a worker wave's first start and at `end_check`, and the baseline is re-recorded at each wave start, so a change between waves is caught. The six hashes are agent, guard, `scripts/`, `data/`, `templates/` and the team file (`state.py:663-723`, `workers.py:235-275`, `465-509`).
  - The baseline moves only if one was recorded (`state.reset_config_baseline`).
- **`--take-over`**
  - Moves the lock first, then `abandon_started` marks `started` rows abandoned, removes pointers and restores stubs from the wave backup when present.
  - With no `HOME` it raises `E-ITER-WORKER-STALLED` before any restore.
  - It starts nothing, and a stopped run is refused by `refuse_if_stopped`.
- **`--amend-config`**
  - The recorded pointer is preferred over the recorded path.
  - The refused keys are exactly `schema`, `organization`, `project_number`, `iteration_field` and `run_root`, and for `repositories` only `watched` may differ.
  - One `config-change` ruling is written per changed top-level key.
  - A no-change edit loads nothing and moves no baseline.
  - Without a worker-wave baseline nothing stops; once one exists, the next worker wave start or an `end_check` gives `E-ITER-OVERWRITE-REFUSED`.
  - Without the flag, `intake --run` refuses an edited file with `E-ITER-CONFIG-INVALID` (`iterplan.py:576-585`).
  - Staleness comes from `config_first_wave` and `stale_waves`.
- **`--status`**
  - The GitHub read is conditioned on `config.lock.json` and `facts.json` being readable, plus `keys.tsv`, `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` and `plan/themes.tsv` (`closeout.live_text`, `live.PLAN_FILES`).
  - Read failures go into the report, and each call writes a new `status/<stamp>.md`.
  - A readable `config.lock.json` that fails validation raises `E-ITER-CONFIG-INVALID`, because `ConfigError` is not caught by `Ctx.config` or `_status_inputs`.
  - It takes no lock, and `status --final` is refused only when another session holds the lock and the run is not stopped.
- **`dir=` on `intake --run` and `status --stop`**
  - An `intake --run` call that stops before its live reads end prints none, because `res.run` is `None` (`iterplan.py:610-613`).
  - `status --stop` with a wait code or a no-block code prints no `dir=` (`iterplan.py:2504-2511`).
- **Result block and waits**
  - The block is suppressed only for `E-ITER-USAGE`, `E-ITER-NOT-A-PERSON-SESSION` and the exit-5 codes (`closeout.NO_BLOCK`, `WAIT_CODES`).
  - Each wait prints exactly one `DECISION NEEDED:` line; the intake wait text keeps only the first line of each unresolved role plus one final line (`intake.wait_text`, `branches.Unresolved`).
- **Session identity**
  - The session is `--session`, else `ITERPLAN_SESSION`, else `session` (`iterplan.py:240-242`).
  - Sessions with no id share one lock.
- **`apply --approved` refusals**
  - No approval row gives `E-ITER-NOT-APPROVED`.
  - A changed plan gives `E-ITER-APPROVAL-STALE`.
  - A stale write plan, or a live read not later than the approval, gives `E-ITER-LIVE-STALE`.
  - An unresolved safety, data-loss, missing-requirement or unreadable review row gives `E-ITER-REVIEW-CAP` as a wait.
  - A non-writer account gives `E-ITER-WRITER`.
  - A blocked-by kind gives `E-ITER-KIND-NOT-APPROVED`.
  - A Project other than the one intake recorded gives `E-ITER-REPO-REFUSED`.
- **The Approved guard**
  - Order is account, writer role, approval, then conditions (a) to (g), all as listed (`lib/gh.py:661-755`).
  - The "not complete" extras hold: closed issue, restricted row, required row not good, story already approved (`apply.py:395-500`).
- **`ready-check`**
  - Judges only stories whose `approved` row is last `verified`.
  - Checks the watcher's rules plus an open blocker or an unreadable blocker list.
  - Does not read the watcher's own settings (`readycheck.py:1-10`, `judge`, `check`).
- **Write plan**
  - Never overwrites a set value; the only exceptions are the Iteration of a `move` ruling and a login of an `assignee-remove` ruling.
  - Status `Backlog` counts as not set (`writeplan.py` `piece(...writable=("","Backlog"))`, `move_rows`, removals).
  - The driver runs no git, no Orca and no ClickUp; the only subprocesses are `gh`, `superclaude` and `realpath`/`jq` checks.
- **Rulings:** approver quotes are required for approver-only kinds (`lib/rulings.py:250-259`).
- **Stubs:** the plan record, approval brief, result and status report are written whole.
- **Closeout carry-over:** the not-done note is read as carry-over (`snapshot.py:493-567`, source `closeout-note`).

## Not checkable (command level, no driver code)

- Printing the usage block.
- `--config` refused with `--resume`.
- `--take-over` and `--amend-config` needing `--resume`.
- `--refresh` or `--status` without a run id.
- "start form only" for `--config` and `--iteration`.
- How a run id is mapped to a folder.
- The Triggers section, the worker and subagent behaviour in Boundaries, and "name no person, repository, organization or branch in any file".

## Not verified or not read

- **`--status` "a failed read ... does not fail the call":** `closeout.live_text` catches only `GhError`, `SnapshotError`, `TablesError`, `KeysError`, `OSError`, `KeyError` and `ValueError` (`closeout.py:392-400`). I did not read `workmap.load_inputs` (reached through `live.read` and `hard_edges`), so I could not verify whether it can raise a different error type that would stop `--status`.
- **Library files I did not open:** `lib/assignment.py`, `cards.py`, `links.py`, `selection.py`, `themes.py`, `workmap.py`, `mapcheck.py`, `brief.py`, `render.py`, `tables.py`, `keys.py`, `planrecord.py`, `journal.py` and `src/superclaude/cli/review/ledger.py`.
- **Partly read:** `lib/snapshot.py` (only the closeout-note section), `lib/qa.py` (only the constants and ledger paths), `lib/live.py` (only `PLAN_FILES`, `stale_reason` and a raise/write grep) and `lib/gh.py` (only the Approved guard).
- **Error-code raise sites:** I did not grep each of the error code names for its raise sites. The command names only a handful of codes, and I traced those by reading the paths they come from.
