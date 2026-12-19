sha256 of the file the reader was given: f3346c4225c631d35a2f1baf5d38743bac0f304490fe87e367b2be195b0dad7f
reader prompt: ./artifacts/reader-prompts/final-command-read-2.md

I'll start by reading the command text, the error codes, the vocabulary and the driver.
Now the driver. I'll check file sizes before reading.
**Result: no A (text states something wrong) disagreement and no COMPLETE-CLAIMING omission. I found one low-severity O and three N wording notes.** The paths below are under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/`, and the text read is `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/commands/iteration-plan.md`.

## Disagreements (A and O)

**O (low, not complete-claiming).** The `--amend-config` row says what is refused (the five keys and non-`watched` repository changes) and what happens to the baseline. It does not say that an amend first runs all of wave 0 again.
- `iterplan.py:575-595` runs `config.load` (full team-file validation) and then `intake.gather` (auth, writer, repositories, Project, iteration, review engine, branch roles) before `intake.config_diff` and `intake.amend` run.
- So an amend can also stop on any wave 0 code (for example `E-ITER-CONFIG-INVALID` from validation of the new file, `E-ITER-REPO-RENAMED`, `E-ITER-GH-AUTH`) or end in a branch-role wait (exit 5).
- It also does not say that an accepted amend writes one `config-change` ruling per changed key and marks the later waves that read those keys stale (`intake.py:681-705`, `state.py:280-314`).
- The row does not present its refusal list as the whole rule, so nothing in it is false.

## Notes (N)

1. The frontmatter `description` says "writes the approved rows to the board" and the intro says "the board write". The code also writes issue assignees, the trigger label and the Approved issue field, none of which is a Project field (`apply.py:285`, `apply.py:292-294`). "Will Not" correctly says "Write to GitHub outside wave 11", so the intended scope is clear.
2. The `--status` row says it "takes the group and other permission bits off the folder". `state.open_run` does this for every verb that opens a run, not only `status` (`state.py:109-116`, `state.py:91-106`). The statement is true as written.
3. The `--take-over` row says it "removes its pointer file". The code also removes the `.binding` file beside it (`workers.py:298-301`, `workers.py:610`).

## What held

**Options table**
- `--config` default: `config.py:20` (`~/.config/superclaude/iteration-plan.json`) and `config.py:123-153`. `_intake` takes no path, then uses the recorded pointer or path, then the default (`iterplan.py:567-575`).
- `--iteration`:
  - The default is the earliest start strictly after today, with today taken in the team file's `time_zone` (`intake.py:469`, `intake.py:219-224`).
  - A title match is exact and case-sensitive over active plus completed iterations (`intake.py:168-185`, `intake.py:212-218`).
  - No later iteration, or no matching title, gives `E-ITER-NO-ITERATION` (`intake.py:215-223`).
- `--resume`:
  - Resume goes to the first stale or unfinished wave (`state.py:578-604`).
  - A run closed by `status --final` has no lock, so `hold` and `take_over` refuse it (`state.py:179-192`, `state.py:195-201`, `closeout.py:490`, `state.py:204-207`).
  - An installed-file stop marks the run stopped and every later verb, including `--take-over`, refuses it (`state.py:687-723`, `iterplan.py:394-396`).
  - The six hashes are exactly the worker agent, its guard, `scripts/`, `data/`, `templates/` and the team file (`state.py:663-678`).
  - The check runs at a wave's first start and at `worker --end-check` (`workers.py:254-263`, `workers.py:500-509`), and the baseline is re-recorded at each wave start. That matches "so also a change made between two waves".
  - `--amend-config` moves the team-file baseline only when `state["install"]` already exists (`state.py:708-713`, `intake.py:704`).
  - The run folder name is `slug(title)-yyyymmdd-hhmm` in UTC (`state.py:125`). A folder that already exists gives `E-ITER-RUN-LOCKED` (`state.py:128-132`).
  - The default run root is `~/.local/state/superclaude/iteration-plan/runs` (`config.py:21`), and a relative `run_root` is resolved against the working directory (`intake.py:633`, `state.py:123-124`).
  - An unknown run id gives `E-ITER-RUN-NOT-FOUND` (`state.py:109-112`).
  - `dir=` is printed for any verb that has a run (`iterplan.py:411-415`):
    - `intake --run` leaves `run` empty on every stop before its write phase, so it prints none (`iterplan.py:556-613`).
    - `status --stop` with a wait code or a no-block code returns before opening a run (`iterplan.py:2503-2512`).
- `--take-over`:
  - The lock moves first, then `abandon_started` runs (`iterplan.py:839-848`).
  - `abandon_started` resolves `pointer_dir`, which raises `E-ITER-WORKER-STALLED` with no `HOME`, before any stub is restored (`workers.py:599-616`, `workers.py:51-57`).
  - Only `started` rows are abandoned, and stubs are restored from the wave backup when it holds them.
  - It starts nothing.
- `--amend-config`:
  - The five refused keys and the "repositories except `watched`" rule match `intake.py:654-678` and `vocabulary.json` (`config_amend_refused`, `config_amend_repository_keys_allowed`).
  - The pointer file is re-read at the recorded pointer path (`iterplan.py:567-575`).
  - An edit that changes no value returns `[]` from `amend` before anything is written (`intake.py:688-689`). The recorded baseline then no longer matches the file, so the next wave start or `end_check` stops with `E-ITER-OVERWRITE-REFUSED`.
  - With no baseline, `check_install` returns early and `record_install` sets it at the first wave start (`state.py:687-691`, `workers.py:256-263`).
  - Without `--amend`, an edited team file gives `E-ITER-CONFIG-INVALID` (`iterplan.py:576-585`).
- `--refresh` is not built (`iterplan.py:672-676`).
- `--status`:
  - It needs no lock because `status` has `needs_run=False` (`iterplan.py:2551`).
  - The file list matches `live.PLAN_FILES` (manifest, selection, assignment, themes) plus `keys.tsv` (`live.py:149-158`, `closeout.py:380`).
  - A failed read is caught and written into the report (`closeout.py:392-401`).
  - `ConfigError` is not caught by `_status_inputs` and so ends as `E-ITER-CONFIG-INVALID` (`iterplan.py:2483`, `config.py:90`).
  - It writes `status/<stamp>.md` (`closeout.py:450-459`) and makes no GitHub write (`live.py:236-346`).

**Outputs, Boundaries and STOP rules**
- Outputs and the result block: waits are the exit-5 codes, and no block is printed for a wait, `E-ITER-USAGE` or `E-ITER-NOT-A-PERSON-SESSION` (`closeout.py:42`, `closeout.py:65-72`).
- The "built whole" files (plan record, approval brief, result, status) are written from templates with no fill markers (`closeout.py:314-331`, `iterplan.py:2192`).
- Will, `apply --approved` refusals, each matched in `apply.py:60-95` and the other files named:
  - Unknown approval id (`apply.py:45-57`).
  - Plan changed since the approval, giving `E-ITER-APPROVAL-STALE` (`apply.py:63-68`).
  - A `live` read strictly later than the approval, and a current write plan (`apply.py:69-84`).
  - Blocking review rows as an exit-5 wait, including unreadable (`review.py:399-411`, `review.py:23-28`, `review.py:305-309`).
  - An account that is not the configured writer (`apply.py:86`).
  - A blocked-by write kind (`apply.py:88-94`).
  - A Project other than the one intake recorded (`apply.py:948-959`, `apply.py:1066`).
- `ready-check` judges only stories whose `approved` row is last `verified`. Every other story is "left to a person", and the watcher's own settings are not read (`readycheck.py:343-357`, `readycheck.py:5-10`, `readycheck.py:192-193`).
- Will Not, the Approved guard order and conditions:
  - Account, then writer role, then approval (`gh.py:667-682`).
  - Conditions (a) to (g) are all present and correctly worded (`gh.py:683-754`):
    - (a) story rows `verified`, `already-correct`, or `left-alone` with `blocks approved` "no".
    - (b) label-event time and GitHub clock known, with a whole second between them.
    - (c) not already approved and the value readable.
    - (d) approver rule `yes` and owner is not the writer.
    - (e) the `approved` kind is on.
    - (f) no open blocker, no open hard prerequisite, blocker read worked.
    - (g) owner is the only assignee.
  - The stated "not complete" extras are all real: a closed issue is skipped first (`apply.py:407-415`), a restricted row (`apply.py:502-508`), a failed required row (`apply.py:384-393`, `apply.py:500-501`), and a story an earlier run approved (`apply.py:477-488`).
- Will Not, writes over set values: only the Status piece treats `Backlog` as not set (`writeplan.py:409`). Pipeline and Iteration are left alone when set, except through a `move` ruling row (`writeplan.py:483-520`) and a ruled `assignee-remove` (`writeplan.py:277-298`).
- Rulings are append-only, and an approver-only kind needs the quoted words (`rulings.py:224-287`).
- The session id comes from `--session`, then `ITERPLAN_SESSION`, then the word `session` (`iterplan.py:240-242`).
- The waves 8 and 12 plus the refresh are the unbuilt ones (`vocabulary.json` `unbuilt_waves`, `iterplan.py:110-116`).
- Every error code the text names exists in `error-codes.json`.

## Not verified or not checkable

- Command-level behaviour with no driver code: the usage block, `--config` refused with `--resume`, `--refresh` without a run id, `--take-over` or `--amend-config` without `--resume`, the "Triggers" section, and the run-id-to-folder lookup. `E-ITER-NOT-A-PERSON-SESSION` is raised by no driver code.
- "Name a person, repository, organization or branch in any file of the skill": I did not scan the skill files for this.
- "Run ... a git write or a pull request command": the gh wrapper allows only the `gh pr list|view` reads (`gh.py:137-144`). The driver itself only makes REST reads of pulls (`qa.py:516`, `snapshot.py:80`). I found no git call or pull-request write in the driver.
- Whether the Approved guard's role check (`writer_role == "approver"`) matches what `config.validate` allows for `people[].role` values. I did not read `config.validate`.
- I did not open `SKILL.md` in full, only grepped it. The lines I saw (the resume and take-over table, wave 10 before wave 9, the stub rule) agree with the command text.

Files read in full: `iterplan.py` (lines 1-1350 and 2123-2555), `state.py`, `workers.py`, `intake.py`, `closeout.py`, `apply.py`, `readycheck.py`, `rulings.py`, and `error-codes.json` and `vocabulary.json`. Partially: `config.py` (loading, `run_root`, `ConfigError`), `gh.py` (lines 100-220 and 600-775), `live.py` (lines 149-430), `writeplan.py` (lines 130-520), `review.py` (lines 290-411), `qa.py` (greps). Not read: `iterplan.py` lines 1350-2122 (`select`, `assign`, `build map`, `check map`, `live`, `plan-writes`, `prepare qa`, `check qa`), `cards.py`, `links.py`, `selection.py`, `workmap.py`, `mapcheck.py`, `brief.py`, `planrecord.py`, `snapshot.py`, `themes.py`, `assignment.py`, `branches.py`, `journal.py`, `keys.py`, `tables.py`, `render.py`, and `cli/review/ledger.py`. No sentence in the command text depends on those, apart from the verb-level claims above.
