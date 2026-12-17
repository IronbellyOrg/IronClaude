sha256 of the file the reader was given: bf58aa627a744f35cb34ecabbf5ece074779df8e8c3669d1977567b02a392ae7
reader prompt: ./artifacts/reader-prompts/final-command-read-5.md

Now state.py read in full (952 lines), then live.PLAN_FILES.
**Disagreements (A and O): none found.** I found no place where `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/commands/iteration-plan.md` omits a condition the code enforces, states one it doesn't, or misstates a value, order, count, exit code, wave, error code or file.

**Notes (N)**

1. **`status --final` and `status --stop` read as command flags.** The text names `status --final` and `status --stop` (the Options table, the frontmatter, the Boundaries bullet on printing the result block, and the opening paragraph). The code has both as flags on the driver's `status` verb (`iterplan.py:2465-2475`). The command's usage line and STOP rules list neither, and the STOP rules send "any other flag" to the usage block. This is wording only. Whether the session's use of the driver verb counts as a command flag can't be checked against the code.
2. **"usage stop" and `E-ITER-RUN-NOT-FOUND`.** `data/error-codes.json` calls `E-ITER-RUN-NOT-FOUND` a "usage stop". `closeout.prints_block` (`closeout.py:70-72`) excludes only `E-ITER-USAGE`, `E-ITER-NOT-A-PERSON-SESSION` and exit-5 wait codes, so that code does print a result block. The command's "except a usage stop, a start as a worker and a wait" matches `closeout.py`. The wording only differs from the error-code file, not from the code.

**What held (compared and equal)**

- **Frontmatter and opening paragraph**
  - Waves 8 and 12 and the refresh are unbuilt, and `UNBUILT_WAVES` is `[8, 12]` (`vocabulary.json`, `state.py:30`).
  - ClickUp: `status --final` appends `ClickUp: not called (not built in this version)` once (`closeout.py:59`, `closeout.py:484-485`).
  - The live check comes before the plan review, because the plan-review candidate is `PLAN.md` plus `apply-plan.tsv` and `plan_stale` demands a current `plan-writes` receipt (`qa.py:62-81`, `qa.py:144-155`).
  - One judgment card per open in-scope issue (`iterplan.py:929-935`).
- **`--config` and `--iteration`**
  - The default team file is `~/.config/superclaude/iteration-plan.json` (`config.py:20`).
  - The default iteration is the earliest start after today in the team file's `time_zone` (`intake.py:469-470`, `intake.py:219-224`).
  - The `--iteration` title match is exact and case-sensitive over active and completed iterations (`intake.py:157-172`, `intake.py:213`).
  - Both failures raise `E-ITER-NO-ITERATION`, exit 2 (`intake.py:215-223`).
- **`--resume`**
  - It continues at the first stale or unfinished wave (`state.py:596-604`).
  - A run closed with `--final` has no lock, so `hold` and `take_over` refuse it with `E-ITER-RUN-LOCKED` (`state.py:179-191`, `state.py:195-198`, `closeout.py:478-490`).
  - A stopped run is refused by `refuse_if_stopped` (`state.py:716-723`), including for `worker --take-over` (`iterplan.py:394-396`).
  - The installed-file list is exactly `scripts`, `data`, `templates`, agent, guard and the team file (`state.py:663-678`).
  - The check happens at the first worker of each wave and at `end_check`, so a change between two waves is caught (`workers.py:254-259`, `workers.py:497-509`).
  - `--amend-config` moves the config baseline only if one was recorded (`state.py:708-713`).
  - A relative `run_root` resolves from the current folder, the default root is `~/.local/state/superclaude/iteration-plan/runs`, and the folder is `<run_root>/<slug>-<yyyymmdd-hhmm>` in UTC (`config.py:21`, `state.py:119-151`).
  - An unknown run id gives `E-ITER-RUN-NOT-FOUND` (`state.py:109-114`).
- **The `dir=` rule**
  - `dir=` is printed whenever `run` is set (`iterplan.py:411-415`).
  - `intake --run` leaves `run` as `None` until after `gather` (`iterplan.py:556-612`), so no `dir=` before the live reads end.
  - A refused `--final` or a wait or no-block `--stop` raises or returns before any `dir` key (`iterplan.py:2503-2523`).
  - A saved team file that no longer passes its rules raises `ConfigError`, which isn't a `ValueError` and is not caught in `_status_inputs`, so the call stops with `E-ITER-CONFIG-INVALID` (`iterplan.py:190-204`, `iterplan.py:2478-2484`, `config.py:90`).
- **`--take-over`**
  - Order: the lock moves, then `abandon_started` calls `pointer_dir`, which raises `E-ITER-WORKER-STALLED` when `HOME` is unset (`iterplan.py:839-841`, `workers.py:51-57`, `workers.py:599-616`).
  - The pointer and binding are removed, each started job is marked abandoned, and the stub is restored from the wave backup only when the backup holds it (`workers.py:599-616`).
- **`--amend-config`**
  - Refused keys are `schema`, `organization`, `project_number`, `iteration_field` and `run_root`, plus any `repositories` change other than `watched` (`vocabulary.json`, `intake.py:654-678`).
  - It uses the recorded pointer, otherwise the recorded path (`iterplan.py:567-575`).
  - `config_diff` runs before `gather`. The amend itself runs after `gather` and before the wait return (`iterplan.py:586-609`, `iterplan.py:631-639`), so a stop in `gather` ends the call first and a branch-role wait comes after the amend.
  - One `config-change` ruling per changed key (`intake.py:691-701`).
  - An edit with no value change returns `[]` and moves no baseline (`intake.py:688-689`).
  - Without a baseline nothing stops, and the first worker wave records the edited file's hash (`state.py:687-691`, `workers.py:256-263`).
  - Without the flag, an edited team file gives `E-ITER-CONFIG-INVALID` (`iterplan.py:576-585`).
  - Waves go stale through `config_first_wave` (`state.py:280-314`, `state.py:578-593`).
- **`--status`**
  - The five required files are exactly `keys.tsv`, `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` and `plan/themes.tsv` (`closeout.py:378-381`, `live.py:149-158`).
  - A failed read is written into the report (`closeout.py:392-401`).
  - It writes a new `status/<stamp>.md` per call (`closeout.py:450-459`).
  - `open_run` strips group and other bits from the whole folder (`state.py:91-116`).
  - It takes no lock, because `needs_run=False` (`iterplan.py:2551`).
  - It writes nothing to GitHub: `live.read` is documented and written as writing nothing (`live.py:236-239`).
- **Session id and run folder**
  - The session id order is `--session`, then `ITERPLAN_SESSION`, then `session` (`iterplan.py:240-242`).
  - A new run folder that already exists gives `E-ITER-RUN-LOCKED` (`state.py:128-132`).
- **Boundaries, the `apply --approved` bullet**
  - Refusals in order: no approval row gives `E-ITER-NOT-APPROVED`; a changed plan gives `E-ITER-APPROVAL-STALE`; a stale write plan or a live read not later than the approval gives `E-ITER-LIVE-STALE`; an unresolved Missing, Safety, Data-loss or unreadable review row gives `E-ITER-REVIEW-CAP` exit 5, a wait; a wrong account gives `E-ITER-WRITER`; a blocked-by kind gives `E-ITER-KIND-NOT-APPROVED` (`apply.py:45-95`, `review.py:390-411`, `intake.py:62-77`).
  - A Project other than the recorded one gives `E-ITER-REPO-REFUSED` (`apply.py:948-959`).
- **Boundaries, the guard**
  - The guard checks the account, then the writer's role, then the approval (`gh.py:667-682`).
  - The (a) to (g) conditions match the text clause for clause (`gh.py:683-753`).
  - The "not complete" extras are all in `apply.py`: a closed issue is `skipped-closed` (`apply.py:407-415`), a restricted row is `restricted` (`apply.py:502-508`), a required row that failed gives `blocked` (`apply.py:500-501`), and an earlier-approved story is read again (`apply.py:477-488`).
- **`ready-check` and journal states**
  - It judges only stories whose `approved` row is last `verified` (`readycheck.py:350`).
  - A repeat found-set row becomes `already-correct`, and a later repeat becomes `drift` (`apply.py:477-499`).
  - Both states are listed as "start left to a person" (`readycheck.py:350-357`).
  - It checks an open blocker or a blocker read that failed (`readycheck.py:192-193`).
  - The watcher's own settings on each owner's machine are not read (`readycheck.py:9-10`).
- **Will Not: writes**
  - Writes over a set value are limited to the Iteration a `move` ruling names and a login an `assignee-remove` ruling names (`writeplan.py:483-521`, `writeplan.py:277-300`).
  - A Status of `Backlog` counts as not set (`writeplan.py:399-410`).
  - Any `gh` argument holding "orca" is refused (`gh.py:122`, `gh.py:407`).
- **Will: result block and waits**
  - The result block prints on every stop except `E-ITER-USAGE`, `E-ITER-NOT-A-PERSON-SESSION` and exit-5 codes (`closeout.py:42`, `closeout.py:65-72`).
  - Each wait prints exactly one `DECISION NEEDED:` line. For intake, the per-role lines come from `splitlines()[0]`, which is not a `DECISION NEEDED:` line (`intake.py:586-592`, `branches.py:45-54`).
- **Will: rulings and status wording**
  - Rulings are appended rows, and approver-only kinds need the approver's quoted words (`rulings.py:250-259`).
  - "Backlog counts as not set" and the `move` and `assignee-remove` exceptions match `SKILL.md:181`.
- **Related commands:** `/sc:closeout`'s not-done note is read as carry-over (`snapshot.py:493-567`).

**Not checkable (no driver code)**
- Printing the usage block, `--config` refused with `--resume`, `--iteration` and `--refresh` being start or resume forms only.
- Finding a run folder from the run id alone.
- Triggers, a coordinator's authorization, "never a worker", and `/sc:coordinator` and `/sc:issue` behaviour.
- "Name no person, repository, organization or branch in any file of the skill" across all files.

**Not read**
- `cli/review/ledger.py`.
- `snapshot.py`, `selection.py`, `cards.py`, `links.py`, `themes.py`, `assignment.py`, `workmap.py`, `mapcheck.py`, `planrecord.py`, `brief.py` and `render.py`. Nothing in the text depends on them beyond what I verified through callers.
- `tables.py` and `keys.py` beyond the calls I followed.
- `gh.py` outside lines 560-775 and the "orca" matches.
- `live.py` lines 1-170.
- `qa.py` beyond lines 20-200.
- `journal.py` beyond `last_rows`, `last_states` and `open_intents`.
- `SKILL.md`: I grepped it for wave and ready-check statements, which agree with the command, but did not read it in full.
