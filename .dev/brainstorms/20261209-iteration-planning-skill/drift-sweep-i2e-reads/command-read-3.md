sha256 of the file the reader was given: 2f64b9df3ce3a940b42203560010ee8dcae63fdd8af5f94765f8f34a570035cd
reader prompt: ./artifacts/reader-prompts/command-read-3.md

**Read of `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/commands/iteration-plan.md` against the code**

I found no sentence that is plainly wrong. I found two small disagreements: one omission and one wording point.

## Disagreements (A and O)

**O1. COMPLETE-CLAIMING.**
- Text: the `--amend-config` row says it "loads the edited team file recorded in the run (not another file) into the run".
- Code: `iterplan.py:567-575` takes the recorded `config.pointer` first, and the recorded path only if there is no pointer. `config.py:123-153` (`load`) then follows that pointer again and takes whatever file it names now.
- What is wrong: if the run was started through a pointer file and that pointer was edited to name a different team file, `--amend-config` loads that other file.
- What still protects: `intake.config_diff` (`intake.py:654-678`) refuses a change to `schema`, `organization`, `project_number`, `iteration_field`, `run_root` or to a repository other than its `watched` switch. Every other changed key is loaded.
- The text omits the pointer indirection.

**O2. COMPLETE-CLAIMING, low reach.**
- Text: the `--status` row says it reads GitHub "once `config.lock.json` and `facts.json` load and … exist". It reads as the whole rule for when a report is still written without the read.
- Code: `iterplan.py:2478-2484` (`_status_inputs`) falls back to "no config" only on `StateError`, `OSError`, `ValueError` or `KeyError`.
- What is wrong: `Ctx.config()` (`iterplan.py:190-204`) catches only `ValueError`. A `config.lock.json` that parses but fails `config.validate` raises `ConfigError`.
- Result: `ConfigError` is in `KNOWN_ERRORS`, so `status` ends with `E-ITER-CONFIG-INVALID` (exit 2) and writes no report. This is reachable only if `config.lock.json` was edited by hand.
- A file that is missing or is not valid JSON does take the "report without it" path.

## Notes (N)

**N1.**
- Text: the `--resume` row says "every built verb with a run prints the absolute run folder as `dir=`".
- Code: `status --run <existing run> --stop <code>` returns before it opens the run (`iterplan.py:2503-2512`) and prints no `dir=`. This happens for a wait code (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) and for a code that prints no block.
- Every other built verb with a run sets `dir=` (`iterplan.py:411-415`, and `kv["dir"]` at `iterplan.py:2540`).
- It is a wording point because the stop path prints no run folder in any case.

**N2.**
- Text: the `--take-over` row says it "removes its pointer file".
- Code: `workers._remove_pointer` (`workers.py:298-301`) removes the pointer and its `.binding` file.

**N3.**
- Text: the Outputs paragraph says "(the plan record, the approval brief, the result and the status report are built whole)".
- Code: the driver also builds `overview/<person>.md` (`iterplan.py:1612-1634`) and the apply files whole. The parenthetical is not marked as a full list, and those files are not "filled in place", so no condition changes.

## What held (compared and found equal)

**Scope and versions**
- Waves 8 and 12 are the unbuilt ones (`vocabulary.json` `unbuilt_waves`).
- The `--refresh` flag (`pull --refresh`) answers "not built" with exit 2 (`iterplan.py:673-676`).
- The review candidate is `PLAN.md` plus `apply-plan.tsv` (`qa.py:146-155`). `prepare qa --target plan` and `brief` require a live read and a current `plan-writes` (`qa.plan_stale`, `qa.py:62-81`; `iterplan.py:1905-1910`, `2134-2142`), so "the live check comes first" holds.

**`--config` and `--iteration`**
- The default team file is `~/.config/superclaude/iteration-plan.json` (`config.py:20`).
- The `--iteration` default is the earliest iteration whose start is strictly after today. Today is taken in the file's `time_zone` (`intake.py:469`, `204-224`).
- The title match is exact and case-sensitive. The list covers both `iterations` and `completedIterations` (`intake.py:168-185`).
- Both failure cases give `E-ITER-NO-ITERATION` with exit 2.

**Run folder, run id and `--resume`**
- The run folder is `<slug>-<yyyymmdd-hhmm>` in UTC, and an existing folder gives `E-ITER-RUN-LOCKED` with exit 4 (`state.py:119-132`).
- The default `run_root` is `~/.local/state/superclaude/iteration-plan/runs` (`config.py:21`).
- A relative `run_root` resolves against the current directory (`intake.py:633`, `state.py:123`).
- The run id is the folder name (`state.py:78-82`).
- An unknown run gives `E-ITER-RUN-NOT-FOUND` (`state.py:109-112`).
- Resume goes to the first stale or unfinished wave (`state.next_wave`, `state.py:596-604`).
- A run closed with `status --final` loses its lock (`closeout.close`; `release_lock`). After that `hold` and `take_over` both give `E-ITER-RUN-LOCKED`.
- A stopped run is refused by `refuse_if_stopped` on every lock-holding verb and on `worker --take-over` (`iterplan.py:394-396`).

**Installed-file stop**
- The hashes cover `scripts`, `data`, `templates`, the agent, the guard and the team file (`state.py:663-678`).
- They are checked at each wave's first start (`workers.py:253-263`) and at `end_check` (`workers.py:499-509`). That makes a change between two waves visible. `prepare qa` goes through the same `start_wave`.
- `reset_config_baseline` moves only the team-file hash, and only when a baseline exists (`state.py:708-713`). The baseline is first recorded at the first worker wave start (`workers.py:260-263`).

**`--amend-config`**
- The refused keys are `schema`, `organization`, `project_number`, `iteration_field`, `run_root`, and any repository change other than `watched` (`vocabulary.json` `config_amend_refused`; `intake.py:654-678`).
- A no-value-change edit returns early from `amend` and moves no baseline (`intake.py:688-689`).
- Without the flag, an edited team file gives `E-ITER-CONFIG-INVALID` (`iterplan.py:576-585`).

**`--take-over`**
- It moves the lock first (`state.take_over`, `state.py:195-201`).
- It then calls `abandon_started` (`workers.py:599-616`). `pointer_dir` reads `HOME` before the loop. With `HOME` unset it raises `E-ITER-WORKER-STALLED` with no stub restored and no row marked abandoned.
- Only rows in state `started` are abandoned. Stubs are restored only when the wave backup holds them.

**`--status`**
- It needs no lock (`needs_run=False`, `iterplan.py:2551`).
- It writes a new `status/<stamp>.md` per call (`closeout.py:450-459`) and tightens permissions through `open_run` (`state.py:113-115`).
- The live read happens only if `keys.tsv` exists and the four files in `live.PLAN_FILES` exist (`closeout.py:380`; `live.py:149-158`). That list matches the text exactly: `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv`, `plan/themes.tsv`.
- A `GhError`, `SnapshotError`, `TablesError`, `KeysError`, `OSError`, `KeyError` or `ValueError` becomes a line in the report (`closeout.py:392-401`).
- The read is read-only through the `Gh` wrapper.

**Sessions**
- The session id is `--session`, else `ITERPLAN_SESSION`, else `session` (`iterplan.py:240-242`).

**Result block and waits**
- No block is printed for `E-ITER-NOT-A-PERSON-SESSION`, `E-ITER-USAGE` or the exit-5 codes (`closeout.py:42`, `65-72`).
- A wait prints one `DECISION NEEDED:` line (`intake.wait_text`, `iterplan.py:2203`, `qa.check_cap`).

**`apply --approved`**
- Order of checks (`apply.py:60-95`): approval row (`E-ITER-NOT-APPROVED`), plan hash (`E-ITER-APPROVAL-STALE`), live and plan staleness, newest live read strictly later than the approval, unresolved review rows as an exit-5 wait, the configured writer (`E-ITER-WRITER`), and blocked-by kinds (`E-ITER-KIND-NOT-APPROVED`).
- The Project check comes next. `project_of` refuses a Project id other than the one intake recorded (`apply.py:948-959`).
- "Unresolved Missing, Safety, Data-loss or unreadable" matches `review.strictest`, `blocking_rows` and `refuse_while_blocking` (`review.py:19-30`, `259-264`, `390-411`).

**Approved write guard**
- The guard conditions match `gh.approved_refusals` (`gh.py:661-755`): account, writer role, approval row, the `approved` kind, other-rows rule (a), clock and label time with a whole second (b), not already approved or unreadable (c), approver rule `yes` and owner not the writer (d), kind on (e), blockers and hard prerequisites and blocker read (f), owner the only assignee (g).

**Will Not: overwrites**
- The overwrite exceptions are exact (`writeplan.py:7`, `247-272`, `277-304`, `399-410`, `483-522`).
- A `move` ruling writes over a set Iteration, and an `assignee-remove` ruling removes a login.
- `Backlog` is writable only for the Status piece, via `writable=("", "Backlog")`.

**`ready-check`**
- It judges only stories whose `approved` row the journal last holds as `verified`.
- An `already-correct` row goes to "Start left to a person" (`readycheck.py:344-357`), and a repeat run produces that state (`apply.py:477-481`).
- It does not read the watcher's own settings (`readycheck.py:8-10`).

**Rulings and cards**
- The approver's quoted words are required for the approver-only kinds and for the approver-or-cited kinds when recorded as the approver (`rulings.py:246-259`).
- Wave 2 writes one card per open issue of an in-scope repository (`iterplan.py:929-934`).
- The closeout not-done note feeds carry-over (`snapshot.py:493-567`).

## Not checkable (no driver code)
- The usage block, the refusal of `--config` with `--resume`, `--refresh` as a flag, and the "started as a worker" stop.
- Session conduct: Orca, git and pull request commands, "edit a stub, a script, a hook", "name a person, repository…", the Triggers sentence, and the Activation and Related Commands rows.
- How the session finds a run folder from a run id alone.

## Not verified or not read
- I read `iterplan.py` lines 1-1100 and 1430-2556, but skipped 1100-1430 and 1500-1700. Those hold `check cards`, `prepare merge`, `check buckets`, `pairs`, `check links`, `select`, `assign`, `build map` and `check map`; only a few lines of them were read.
- I read `state.py`, `workers.py`, `closeout.py`, `intake.py`, `config.py`, `apply.py`, `readycheck.py`, `rulings.py`, `live.py`, `review.py` (to line 411), `qa.py` (to line 330) and `data/error-codes.json` and `data/vocabulary.json`.
- I read only part of `gh.py` (the Approved guard at 560-775) and `writeplan.py` (read in full but not in the spec list).
- Searched, not read in full: `brief.py`, `snapshot.py`, `selection.py` and `workmap.py` (the last only for `MapError` and `load_inputs`).
- I did not open `render.py`, `tables.py`, `keys.py`, `ledger.py`, `SKILL.md` (matching lines only) or `release-pieces.json`.
- For "built whole" files (N3), I did not check the templates under `templates/build/`.
- I did not verify the Outputs claim that run files start as stubs with all their headers (only the stub first line, in `workers.py`).
