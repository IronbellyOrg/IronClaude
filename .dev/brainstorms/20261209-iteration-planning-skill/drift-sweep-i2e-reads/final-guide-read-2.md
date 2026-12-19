sha256 of the file the reader was given: 28528c3ea8da97019c99d1ab01cce8dd9b4377c1eadaeed2da7b8edd179362f7
reader prompt: ./artifacts/reader-prompts/final-guide-read-2.md

**Read of `docs/user-guide/commands.md` lines 463-509 against the code: no A-class disagreements, two omissions (O), three wording notes (N).**

## Disagreements (A and O)

**O1. ClickUp is another unbuilt piece, and the text's list reads as complete (COMPLETE-CLAIMING).**
- Text: "Waves 8 (handoff files) and 12 (publication) and the refresh are not built yet".
- Code: `closeout.py:59` defines `CLICKUP_LINE = "ClickUp: not called (not built in this version)"`. `closeout.py:484-485` appends it to the run record on `status --final`.
- `vocabulary.json` `config_first_wave` lists `clickup_skill: 13`, and `SKILL.md:181` forbids any ClickUp write.
- What is wrong: the text lists three unbuilt things and omits the wave 13 ClickUp call.
- Impact: low. Nothing is written or called, and only a record line appears.

**O2. The review cap of three rounds has an exception the text omits (COMPLETE-CLAIMING).**
- Text: "(up to three rounds; ..." for the links review, and "(up to three rounds)" for the plan review.
- Code: `qa.py:27` sets `CAP = 3`. `qa.py:123` reads `cap = (ledger or {}).get("cap_reviews", CAP)`, so a ledger made with another cap overrides it.
- `merge_cmd.py:65` has a `--cap` option, so another cap can be set on a ledger. `error-codes.json` for E-ITER-REVIEW-CAP says "3 unless the ledger was made with another cap".
- What is wrong: the text states the cap without the exception.

## Notes (N)

**N1. The refresh has no "wave <n>" record line.**
- Text: the final sentence says the run records "wave <n> not built in this version" for "Waves 8 ... and 12 ... and the refresh".
- Code: `state.UNBUILT_WAVES = [8, 12]` (`vocabulary.json`), and only those two get the record line (`intake.py:643-646`).
- The refresh is only a message with exit 2: `iterplan.py:675` for `pull --refresh`, and `iterplan.py:1237-1244` for `pairs --new`, which belongs to wave R.
- `qa.py:55-59` gives "wave 8" or "wave R" text for `handoffs` and `refresh`, but `iterplan.py:1876-1879` only returns it as a message.
- The `partial` ending comes from the 8 and 12 lines.

**N2. `--status` takes the group and other permission bits off more than "the folder".**
- Text: "takes the group and other permission bits off the folder".
- Code: `state.tighten` (`state.py:91-106`) walks the whole run folder, every sub-folder and file. `open_run` (`state.py:113`) calls it for every verb that opens a run, not only `status`.

**N3. "one stub file" is a simplification.**
- Text: the worker "can only read and fill one stub file".
- Code: the driver accepts several `--stub` values for one worker (`iterplan.py:801-806`, `workers.py:323`). Every worker the driver prepares gets exactly one stub.
- The agent description says "one stub file".

## What held (compared, no disagreement)

- **Run folder:** the name is `slug(title)-yyyymmdd-hhmm` in UTC (`state.py:125`). An existing folder gives E-ITER-RUN-LOCKED (`state.py:129-132`). `run_root` defaults to `~/.local/state/superclaude/iteration-plan/runs`, and a relative `run_root` resolves against the working directory (`intake.py:633`, `config.py:21,528`).
- **`dir=` printing:**
  - `_main` prints it for any opened run (`iterplan.py:411-415`).
  - An `intake --run` stop before the live reads leaves `res.run` empty (`iterplan.py:560-613`).
  - `status --stop` with a wait code or a no-block code returns before any run is opened (`iterplan.py:2503-2512`).
  - A new `intake` and a branch-role wait both return `run=run` and print it.
- **`--iteration`:**
  - The default is the earliest start after today, with today taken in the team file's `time_zone` (`intake.py:469,219-224`).
  - A given title is matched exactly and case-sensitively, among the active and completed iterations (`intake.py:157-185,213`).
  - No match, or no later iteration, gives E-ITER-NO-ITERATION with exit 2.
- **Wave 2 cards:** one card per open issue of an in-scope repository (`iterplan.py:929-935`).
- **Link review:**
  - With no pairs, `pairs` appends the `no-pairs` record line and starts no workers (`iterplan.py:1265-1274`).
  - `check links` and `apply links` return ok with no pairs (`iterplan.py:1378-1382,1387,1443`).
  - Wave 4 ends on `no-pairs` (`state.py:813-816`), and `candidate_parts` refuses a links review with no reports (`qa.py:164-169`).
  - The links reviewer's live reads are in `qa.py:539-549`.
- **Work map and task merges:**
  - One task is made per (person, feature) that holds a story (`workmap.py:302-324`).
  - Proposals use `tasks.min_stories` (`workmap.py:326`) and are made only when `min_stories` > 0.
  - A task with fewer stories than `min_stories` is proposed for the host with the most stories, with ties going to the feature first in the `features` list and `other` last (`workmap.py:331,335`; `feature_order` at `workmap.py:278-279`).
  - Only a `task-merge` ruling whose value equals the proposed host folds a task (`workmap.py:338-345`).
- **Order of the plan steps:** `live` (`iterplan.py:1717`), `plan-writes` (`iterplan.py:1786`), the plan review on `PLAN.md` plus `apply-plan.tsv` (`qa.py:146-155`), then `brief` (`iterplan.py:2123`).
- **Approval line:**
  - The regex is `approved ap-<run>-plan-<12 hex>` (`brief.py:448-450`).
  - The optional parts are `without` (kinds from `config.WRITE_KINDS`), `no-publish` and `accept-findings`, in that order (`brief.py:482-513`).
  - The accept token regex is `(links|plan):L<n>` (`brief.py:451`), and anything else gives APPROVAL-REFUSED (`brief.py:514-519`).
  - A relay needs `--relayed-by`, and chat refuses it (`iterplan.py:2249-2260`).
- **Accept-findings and review stop codes:**
  - A token must be an open or regressed, blocking, `other` row of a loop in state `escalate`, which means a failed verdict at the cap (`review.py:365-386`; `ledger.py:122`).
  - `ruling approve` requires every open plan Decision row to be named (`iterplan.py:2297-2303`).
  - Links tokens are checked only for the rows the line names.
  - With none open, both `brief` (`iterplan.py:2148-2164`) and `ruling approve` (`iterplan.py:2300-2308`) give E-ITER-REVIEW-STALE.
  - `refuse_while_blocking` runs first in both (`iterplan.py:2144,2294`). It waits with exit 5 for any safety, data-loss, missing-requirement or unreadable row that is not resolved (`review.py:399-411`).
- **`apply --approved` refusals:**
  - A missing approval row gives E-ITER-NOT-APPROVED (`apply.py:53-57`).
  - A changed plan gives APPROVAL-STALE (`apply.py:63-68`).
  - A missing, stale or earlier-than-approval live read gives LIVE-STALE (`apply.py:69-84`).
  - A blocking review row waits (`apply.py:85`).
  - A wrong writer gives E-ITER-WRITER (`apply.py:86`).
  - A blocked-by kind gives KIND-NOT-APPROVED (`apply.py:87-94`).
  - A Project other than the one intake recorded gives E-ITER-REPO-REFUSED (`apply.py:948-958`).
  - `without` and config-off kinds are taken out and are not run (`apply.py:103-114`).
  - The other row endings are real states: skipped-closed, drift, left-alone, already-correct, restricted, and failed from a required row that did not end well (`apply.py:384-393,404-467`).
- **`ready-check`:**
  - It judges only stories whose `approved` journal state is `verified`. Others, `already-correct` included, go to "left to a person" (`readycheck.py:344-357`).
  - It checks the watcher's rules and the open or unreadable blocker word (`readycheck.py:146-194`).
  - The module docstring says the watcher's own settings on each owner's machine are not read (`readycheck.py:9-10`).
- **Unbuilt waves:** 8 and 12 are in `vocabulary.json`. The record lines are written at intake (`intake.py:604-606,643-646`), and `closeout.escalations` turns them into `partial` (`closeout.py:250-256,260-261`).
- **`--resume` stops:**
  - `check_install` hashes the agent, guard, `scripts/`, `data/`, `templates/` and the team file (`state.py:663-678,687-705`).
  - It runs at the first start of a wave and at the end check (`workers.py:254-262,500-509`), and marks the run stopped.
  - A stopped run is refused by `hold` and `refuse_if_stopped`, so it is not continued or taken over (`state.py:179-192,716-723`).
  - After `status --final` the lock is gone, so the next verb gives E-ITER-RUN-LOCKED (`state.py:181-185,197-198`).
  - An unknown run id gives E-ITER-RUN-NOT-FOUND (`state.py:109-112`).
- **`--take-over`:**
  - The lock moves first, then `abandon_started` calls `pointer_dir` (`workers.py:604`), and a missing `HOME` raises WORKER-STALLED before any stub is restored.
  - Only `started` rows are abandoned, and their pointer and binding files are removed (`workers.py:598-616`).
  - The stub is restored from the wave backup only when the backup holds it (`workers.py:611-613`).
  - It starts nothing.
  - Sessions are told apart by `--session`, then `ITERPLAN_SESSION`, then the word `session` (`iterplan.py:240-242`).
- **`--amend-config`:**
  - Refused keys are `schema`, `organization`, `project_number`, `iteration_field` and `run_root` (`vocabulary.json`), and for `repositories` only `watched` may change (`intake.py:654-678`).
  - A no-value edit returns early, with no lock rewrite and no baseline move (`intake.py:687-689`).
  - The baseline moves only when a worker wave has recorded one (`state.py:708-713`), and there is no baseline before the first worker wave (`state.py:689-690`).
  - A later start or end check then mismatches and stops the run with OVERWRITE-REFUSED.
  - Without the flag, `intake --run` refuses an edited file with CONFIG-INVALID (`iterplan.py:576-585`).
  - A pointer run uses the pointer's current target (`iterplan.py:567-575`, `config.py:123-153`).
- **`--status`:**
  - It needs no lock (`needs_run=False`, no `hold`).
  - It writes `status/<stamp>.md` and writes nothing to GitHub (`closeout.py:450-459`).
  - It reads GitHub only when the config, facts, `keys.tsv` and the four plan files all exist (`closeout.py:380`; `live.py:149-158`).
  - A failed read is caught into the report (`closeout.py:392-401`).
  - A readable `config.lock.json` that fails validation raises `ConfigError`. That class does not inherit from `ValueError` (`config.py:90`), so it passes `_status_inputs` and becomes E-ITER-CONFIG-INVALID (`iterplan.py:2483`, `KNOWN_ERRORS`).
- **Result block:** it has nine keys (`closeout.py:30-40`). It is not printed for E-ITER-USAGE, E-ITER-NOT-A-PERSON-SESSION or the two wait codes (`closeout.py:42,65-72`). A wait ends with one `DECISION NEEDED:` line (`iterplan.py:221-227`, `intake.py:586-592`).
- **Example team file:** `templates/team.example.json` holds `<...>` placeholders, which `config.RE_PLACEHOLDER` refuses (`config.py:47-49,227-229`). The default team file path is `~/.config/superclaude/iteration-plan.json` (`config.py:20`).

## Not checkable (no driver code)

- Usage block and refusal of flag combinations: `--config` with `--resume`, `--status` or `--refresh` without a run id, `--take-over` or `--amend-config` without `--resume`.
- "Start form only".
- Mapping of the command's `--resume`, `--take-over` and `--amend-config` to driver verbs.
- The "`master` after `v6.1.0`" status.
- "never a worker, no `--unattended` mode". E-ITER-NOT-A-PERSON-SESSION is raised by no driver code, as `error-codes.json` says.
- "no rule is stated for finding a run from the run id alone".

## Not verified or not read

- **Guard script and agent file:**
  - `~/.claude/hooks/iterplan-worker-guard.sh` was not read, so the "can only read and fill" confinement is checked only against the agent's front matter and `workers.declares_guard`.
  - `iterplan-worker.md` was checked only for its tools line and front matter.
- **Lib modules not read:** `snapshot.py`, `cards.py`, `links.py`, `themes.py`, `selection.py`, `assignment.py`, `mapcheck.py`, `planrecord.py`, `render.py`, `writeplan.py`, `tables.py` and `keys.py`. Nothing in the text depended on them beyond what the driver shows.
- **`gh.py`:** read through line 260 only.
- **`ledger.py`:** only the cap and ESCALATE lines were read.
- **`.dev/`, `tests/` and the design docs:** not opened, as instructed.

Not checked: the command's `--status`, `--resume` and `--refresh` flag handling, which has no driver code.

**Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/`:**
- `docs/user-guide/commands.md`
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py`
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/{state,intake,config,workers,brief,review,qa,apply,readycheck,journal,live,closeout,branches,rulings,workmap}.py`
- `src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json`
- `src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json`
- `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md`
- `src/superclaude/cli/review/ledger.py` (partial)

I did not send this to the team lead with SendMessage, so they will not see it unless you pass it on.

| Status | Result |
|---|---|
| DONE | Read lines 463-509 against the code. Found 2 omissions, 3 wording notes, and a long list of rows that match. |
| NEXT | None. |
