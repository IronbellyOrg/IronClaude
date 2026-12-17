sha256 of the file the reader was given: 58dffe48145338afe03896014b30d22db47b188b946fb9eda1220a7eab044c80
reader prompt: ./artifacts/reader-prompts/final-command-read-4.md

READ OF /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/commands/iteration-plan.md (round 4). Result: no A (text states something the code contradicts). One O (omission, non-blocking). Four N (wording).

DISAGREEMENTS

O1. Line 66, "one a repeat `apply --approved` found already set holds `already-correct`, a later repeat journals it `drift`".
Code: apply.py:476-499 (`_approve`). The journal state of the `approved` row on a repeat depends on the state the earlier run left and on the value read now:
- earlier `verified` and the value is the option -> `already-correct` (apply.py:478-481).
- earlier `verified` and the value is NOT the option -> `drift` (apply.py:482-488).
- earlier anything else (including `already-correct`) and the value is non-empty -> `drift` (apply.py:489-499).
- earlier anything else and the value is EMPTY (approval removed since) -> no drift. The row falls through to `requires`, restricted and the guard (apply.py:500-513) and is written again when every guard condition holds (apply.py:514-558).
The text's "a later repeat journals it drift" is true only while the approval is still set. It reads as unconditional and gives only the already-set path. Nothing named rests on it. Not COMPLETE-CLAIMING (the clause hangs on "found already set"). I would grade it Medium or lower.

NOTES (N)

N1. Line 37 (`--take-over`), "removes its pointer file". Code: workers.py:298-301 and 610 remove the pointer AND its `.binding` file. The binding is the guard's working state; no reader action depends on it.

N2. Line 16, "Waves 8 and 12 and the refresh are not built". Two unbuilt verbs belong to no wave and are named nowhere in the text: `prepare place` and `prs` (iterplan.py:81,105,110-116; each exits 2 "not built"). The text never tells a reader to run them, so nothing is mis-stated. Unbuilt forms `pairs --new` (iterplan.py:1237) and `prepare qa/check qa --target handoffs|refresh` (iterplan.py:1876-1879, qa.py:55-59) fall under "the refresh" and wave 8, so they are covered.

N3. Line 40 (`--status`), "takes the group and other permission bits off the folder". Code: state.py:91-116 (`tighten`, called by `open_run`) strips the bits from the folder and every file and folder under it, and every verb does it, not only `status`. The text is true as far as it goes.

N4. Line 99 (Related Commands, `/sc:coordinator`), "this command plans an iteration and starts none of that". Not checkable against the coordinator. In code this command does start workers: `workers.register_worker` (workers.py:304-431) for the `iterplan-worker` agent, and the text itself says so at line 63. "None of that" can only mean project workers. Reader-confusion wording only.

Outside the text under review, one label to know about: error-codes.json:14 gives E-ITER-RUN-NOT-FOUND the effect "usage stop". The code prints the result block for it (closeout.py:42,70-72: only E-ITER-USAGE, E-ITER-NOT-A-PERSON-SESSION and the exit-5 codes print no block). Line 77 of the command ("except a usage stop") is true only if "usage stop" means E-ITER-USAGE. The command does not call RUN-NOT-FOUND a usage stop, so there is no disagreement in the text.

WHAT HELD (compared and equal)

Header and intro (lines 1-16):
- argument-hint matches Usage.
- Waves built vs unbuilt: unbuilt_waves [8,12] (vocabulary.json:299-302). Registered verbs match waves 0-7, 9, 10, 11, 13 (iterplan.py:527-2551).
- Live check before review: qa.plan_stale (qa.py:62-81) is called by `prepare qa --target plan` (iterplan.py:1902-1910) and demands a `plan-writes` receipt that read the newest live read.
- ClickUp line is exact: closeout.py:59, appended once in close() (closeout.py:484-485).
- Nothing is written to GitHub before the approver's line: Gh.write is reached only from apply.Applier/set_approved; the dry run reads only (apply.py:231-271).

Options table:
- `--config` default is `~/.config/superclaude/iteration-plan.json` (config.py:20,128).
- `--iteration` (intake.py:204-224, 469-470, 157-185):
  - exact, case-sensitive `==` title;
  - active AND completed iterations;
  - default is the earliest start strictly after today in `time_zone`;
  - both failure cases give E-ITER-NO-ITERATION, exit 2.
- `--resume`:
  - `--final` releases the lock (state.py:204-207, closeout.py:478-490), so later verbs get E-ITER-RUN-LOCKED and take-over gets "no lock to take over" (state.py:183-185,197-198).
  - A stopped run is refused by `hold` and by the take-over path (state.py:192,716-723; iterplan.py:394-396).
  - Install hash keys are exactly six: scripts, data, templates, agent, guard, config (state.py:663-678).
  - Checked at the first start of a wave, after reset_wave (rebuild or later qa round) and at end_check (workers.py:235-275, 465-509). Only check_install marks the run stopped (state.py:687-705).
  - `reset_config_baseline` moves only the config baseline and only when `install` exists (state.py:708-713).
  - Run folder name is `<slug>-<yyyymmdd-hhmm>` UTC (state.py:125); an existing folder gives E-ITER-RUN-LOCKED (state.py:128-132).
  - Run root is `cfg.run_root` or `~/.local/state/superclaude/iteration-plan/runs` (config.py:21,528; intake.py:633); a relative root is resolved from cwd (state.py:123-126).
  - Unknown id gives E-ITER-RUN-NOT-FOUND (state.py:109-112).
  - `dir=` is printed whenever the run was opened in `_main` (iterplan.py:411-415). The exceptions hold:
    - `intake --run` sets `res.run` only after `run = existing`, so a stop before the end of gather prints no dir (iterplan.py:593-613).
    - `status` is `needs_run=False`, so a refused `--final`, a ConfigError and the two early `--stop` returns print no dir (iterplan.py:2503-2523, 2551).
- `--take-over` (iterplan.py:837-847, state.py:195-201, workers.py:599-616):
  - the lock moves first;
  - then only `started` rows are abandoned, pointer removed, stub restored from the wave backup when it holds it;
  - no HOME makes `pointer_dir` raise E-ITER-WORKER-STALLED (workers.py:51-57) before any restore;
  - it starts nothing.
- `--amend-config` (iterplan.py:552-640, intake.py:654-705):
  - the path is the recorded pointer, else the recorded path;
  - refused keys are exactly schema, organization, project_number, iteration_field, run_root, plus any repositories difference beyond `watched`, all E-ITER-CONFIG-INVALID;
  - the refusal and all of gather run before `amend`; a branch-role wait is returned after `amend` and `write_facts`;
  - one `config-change` ruling per changed top-level key;
  - an edit with no value change returns [] before writing config.lock.json or moving the baseline;
  - the baseline then differs, so the next first start or the end_check gives E-ITER-OVERWRITE-REFUSED;
  - with no `install` record there is no baseline, and the first wave start records one (state.py:687-694, workers.py:256-263);
  - staleness comes from config_first_wave slices (state.py:280-314, vocabulary.json:418-438);
  - without `--amend`, a differing sha gives E-ITER-CONFIG-INVALID (iterplan.py:576-585).
- `--refresh`: `pull --refresh` is not built, exit 2 (iterplan.py:672-675).
- `--status`:
  - the five-file condition (keys.tsv plus live.PLAN_FILES, live.py:149-158) with cfg and facts both readable (iterplan.py:2478-2484, closeout.py:378-381);
  - read failures land in the report (closeout.py:392-401);
  - ConfigError is not a ValueError, so a readable but invalid config.lock.json stops with E-ITER-CONFIG-INVALID exit 2 (config.py:90-98; iterplan.py:190-204, 2483);
  - nothing is written to the report before that raise (iterplan.py:2488-2489);
  - writes `status/<stamp>.md` (closeout.py:450-459);
  - takes no lock (iterplan.py:2551).

Outputs and Boundaries:
- Stubs vs built whole: closeout.status_text, brief.build, render_block and planrecord are whole builds.
- `status --stop` wait codes and the no-block codes: closeout.py:42,65-72; iterplan.py:2503-2512.
- Waits: one DECISION NEEDED line each (intake.py:586-592 keeps only the first line of each role text; the brief wait at iterplan.py:2203).
- Rulings carry the approver's quoted words (rulings.py:246-259).
- `apply --approved` refusals, in order (apply.py:60-95):
  - no approval row -> E-ITER-NOT-APPROVED;
  - plan hash changed -> E-ITER-APPROVAL-STALE;
  - stale write plan or live read -> E-ITER-LIVE-STALE;
  - live read not later than the approval time;
  - blocking review rows -> exit 5 wait (review.py:390-411; unreadable counts as strict: review.py:23,28,267);
  - writer account -> E-ITER-WRITER;
  - blocked-by kinds -> E-ITER-KIND-NOT-APPROVED;
  - the Project is checked against the intake record (apply.py:948-959).
- The Approved guard (gh.py:661-755) matches the Will Not list item for item:
  - order is account, writer role, approval;
  - then (a) other rows verified, already-correct, or left-alone with blocks "no";
  - (b) label time and clock known and at least one whole second apart;
  - (c) approval empty and readable;
  - (d) approver rule `yes` and owner is not the writer;
  - (e) kind on;
  - (f) no open blocker, no open hard prerequisite, blocker read ok;
  - (g) assignees equal the owner alone.
- The "not complete" tail holds: closed issue (apply.py:407-415), restricted (apply.py:502-508), required row not good (apply.py:384-393, 500-501), earlier run already approved (apply.py:476-499).
- Never overwrites a set value: writeplan.py:200-217 (`writable` is empty only, and Backlog for Status at 409); the Iteration `move` rows (writeplan.py:483-522); `assignee-remove` rulings (writeplan.py:277-300).
- ready-check judges only rows journaled `verified`; any other state goes to "left to a person" (readycheck.py:350-357); the judge ends with the open-blocker or unreadable-blocker word (readycheck.py:192-193); the watcher-side settings are not read (readycheck.py:9-10).
- The gh wrapper refuses "orca" anywhere in a call (gh.py:122-127) and any write outside the closed set; no code runs git. The only subprocess calls are gh, `superclaude --version`/`review --help`, and realpath.
- Session id: `--session`, else ITERPLAN_SESSION, else "session" (iterplan.py:240-242).
- E-ITER-NOT-A-PERSON-SESSION has no raise site in code (grep over scripts/ found only closeout.py:4,42), which matches the command stopping the session itself.
- Related Commands: `/sc:closeout` not-done note is read as carry-over (snapshot.py:492-568, source "closeout-note").

NOT CHECKABLE (no driver code): the usage block, `--config` refused with `--resume`, `--refresh` handling, "start form only" cells, the Triggers section, the STOP-rule wording.

NOT VERIFIED or NOT READ:
- I did not open `.dev/`, `tests/`, the design docs, or `refs/` (SKILL.md and vocabulary.json were read).
- Of the named libs I read in full: state, closeout, workers, intake, config, gh, apply, readycheck, writeplan, review, live, branches, journal, rulings, and all of iterplan.py. I read only parts of qa.py (lines 20-110 and a grep) and snapshot.py (grep for the closeout note, plus the carryover part). I did not read assignment, cards, links, themes, selection, workmap, mapcheck, planrecord, brief, render, tables, keys, or cli/review/ledger.py. The command names none of their behaviours beyond what is above.
- The `unreadable` review-row grading in `strictest` depends on cli/review ledger shapes, which I did not read. I verified only the driver side (review.py).
- Not run: SKILL.md line 49 says an `--at` with no UTC offset passes `ruling approve` and then makes `apply --approved` fail with an uncaught error. The code read supports the setup (iterplan.py:2262 accepts naive, apply.py:74-79 compares aware with the approval time), but I did not run it. The command text makes no claim about it.
