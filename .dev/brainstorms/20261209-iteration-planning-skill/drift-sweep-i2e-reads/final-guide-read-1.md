sha256 of the file the reader was given: e8a5d9cf6bb822b847a2e1c1af7dfefd26a9b3094dc46ef9f6d43a1db4374e56
reader prompt: ./artifacts/reader-prompts/final-guide-read-1.md

**Reader report: `/sc:iteration-plan` section of `docs/user-guide/commands.md` (lines 463-509), read against the code**

I found no A (text states something wrong) and no blocking disagreement. I found one O (omission) and two N (wording). Paths below are relative to `src/superclaude/skills/sc-iteration-plan-protocol/` (called "skill" here) unless they start with `src/`.

## Disagreements (A and O)

**O-1.** The text says: "the host task the plan proposes for the same person, the one of that person with the most stories". It reads as the whole rule. The code also breaks ties.
- `scripts/lib/workmap.py:331` sorts by `(-count, feature order)`. On equal story counts, the host is the task whose feature comes first in the team file's `features` list, with the fixed Other feature last (`workmap.py:278-279`).
- The rest of the sentence holds. Only tasks with `count(t) < minimum` and `id != host` get a proposal (`workmap.py:326-336`). A `task-merge` ruling counts only if its value equals the proposed host (`workmap.py:340-345`; `scripts/lib/rulings.py:153-156`).
- COMPLEXITY: low. The brief and the plan name the proposed host anyway. A reader who predicted the host from story counts alone would be wrong on a tie.

## Notes (N)

**N-1.** The `--status` row says it "takes the group and other permission bits off the folder". That is true but narrower than the code.
- `skill/scripts/lib/state.py:91-107` (`tighten`) walks every folder and file under the run folder. `open_run` (`state.py:109-116`) calls it.
- Every verb that opens a run does this, not only `status`.

**N-2.** The text says the `iterplan-worker` agent "can only read and fill one stub file". The guard and driver allow more.
- The guard allows Read, Grep and Glob on the pointer's prompt, input and stub files, and on everything under the skill's `templates/` and `data/` (`src/superclaude/hooks/scripts/iterplan-worker-guard.sh:276-288, 353-362`).
- Edit is allowed on any stub the pointer lists (`guard.sh:333-349`).
- `worker` accepts several `--stub` flags (`scripts/iterplan.py:801-806`).
- Every built wave registers exactly one stub per worker (`iterplan.py:1031-1040`, `1167-1176`, `1354-1364`, `1966-1975`).

## What held (compared and found equal)

**Team file and start**
- Default team file path `~/.config/superclaude/iteration-plan.json` (`scripts/lib/config.py:20`).
- `templates/team.example.json` exists and holds `<...>` placeholders. `config.py:47-49,228-229` refuses placeholders, so it is "refused as it stands".
- Default run root `~/.local/state/superclaude/iteration-plan/runs` (`config.py:21`).
- A relative `run_root` is taken from the current directory (`state.py:119-125`).
- Run folder name is the title slug plus `%Y%m%d-%H%M` in UTC. An existing folder gives `E-ITER-RUN-LOCKED` (`state.py:125-132`).

**`--iteration`**
- The default is the earliest start strictly after today in the team file's `time_zone` (`scripts/lib/intake.py:219-224, 469`).
- A named title is matched exactly and case-sensitively over active and completed iterations (`intake.py:168-175, 212-218`).
- No match, or no later iteration, gives `E-ITER-NO-ITERATION`.

**`--resume`**
- It continues at the first stale or unfinished wave (`state.py:596-604`).
- A run closed with `status --final` has no lock (`state.py:204-207`), so `hold` and `take_over` refuse it.
- A stopped run is refused by `hold` and, for `worker --take-over`, by `refuse_if_stopped` (`state.py:716-723`; `iterplan.py:394-396`).
- The hashed install set is scripts, data, templates, agent, guard and team file (`state.py:663-678`).
- It is checked when a wave records its start and at `worker --end-check` (`scripts/lib/workers.py:254-262, 499-509`).
- `--amend-config` moves only the team-file baseline, and only if one is recorded (`state.py:708-713`).
- An unknown run id gives `E-ITER-RUN-NOT-FOUND` (`state.py:109-112`).
- `dir=` is printed for every verb that has a run (`iterplan.py:411-415`, and explicitly in `_status`).

**`--take-over`**
- The lock moves first, then `abandon_started` runs (`iterplan.py:839-848`).
- `abandon_started` calls `pointer_dir()`, which raises `E-ITER-WORKER-STALLED` when `HOME` is unset, before the loop restores any stub (`workers.py:599-616, 51-57`).
- It marks started jobs `abandoned`, removes the pointer, and restores the stub from the wave backup when the backup holds it.
- The session id is `--session`, else `ITERPLAN_SESSION`, else `session` (`iterplan.py:240-242`).

**`--amend-config`**
- It loads `config.pointer or config.path` from the recorded facts, so a pointer file resolves to its current target (`iterplan.py:564-575`; `config.py:123-153`).
- The refused keys are `schema`, `organization`, `project_number`, `iteration_field` and `run_root`, plus repository changes other than `watched` (`intake.py:654-678`; `data/vocabulary.json` `config_amend_refused`).
- An edit with no value change returns `[]` and writes nothing (`intake.py:687-689`).
- The baseline hash is of the team file's bytes, so a no-op edit still triggers `E-ITER-OVERWRITE-REFUSED` at the next wave start or end check.
- With no baseline recorded, the first `start_wave` records one (`workers.py:260-263`).
- Without the flag, an edited team file gives `E-ITER-CONFIG-INVALID` (`iterplan.py:576-585`).

**`--status`**
- `status` is registered with `needs_run=False`, so it takes no lock (`iterplan.py:2551`).
- It writes one new `status/<stamp>.md` per call (`scripts/lib/closeout.py:450-459`).
- It reads GitHub only when config and facts load, `keys.tsv` exists, and `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` and `plan/themes.tsv` exist (`closeout.py:380`; `scripts/lib/live.py:149-158`).
- A failed read goes into the report (`closeout.py:392-401`).
- `Ctx.config` catches only `ValueError`. A `ConfigError` from a `config.lock.json` that no longer validates propagates and ends in `E-ITER-CONFIG-INVALID`, before any report file is made (`iterplan.py:190-205, 2478-2490`).
- `live.read` makes no writes.

**Review and approval**
- The links and plan reviews are capped at 3 rounds (`scripts/lib/qa.py:27, 120-140`; `src/superclaude/cli/review/merge_cmd.py:65-68`).
- A run with no pairs records `no-pairs`, starts no link workers and has no link review (`iterplan.py:1265-1274`; `state.py:810-815`; `qa.py:164-169`).
- The approval line grammar is `approved ap-<run>-plan-<12 hex>`, then optionally `without <kinds>`, `no-publish`, and `accept-findings (links|plan):L<n>[,...]`, in that order, and anything else is refused (`scripts/lib/brief.py:448-520`).
- `accept-findings` names only an open (open or regressed), non-strict (Decision) row of a loop in `escalate` state (`scripts/lib/review.py:365-386`).
- At the cap, the line must name every open plan Decision row. With none open, `brief` and `ruling approve` give `E-ITER-REVIEW-STALE` (`iterplan.py:2147-2164, 2294-2308`).
- A blocking row (Missing, Safety, Data-loss or unreadable) waits first, with exit 5. In `brief` that is before the REVIEW-STALE check (`iterplan.py:2144`), and in `ruling approve` before it (`iterplan.py:2294`; `review.py:399-411`).
- A relay needs `--relayed-by`, and chat refuses it (`iterplan.py:2249-2260`).

**`apply --approved`**
- It refuses, in order:
  - an id missing from `approvals.tsv` (`E-ITER-NOT-APPROVED`);
  - a changed plan (`E-ITER-APPROVAL-STALE`);
  - a stale live read or write plan;
  - a live read not later than the approval;
  - a blocking review row, as a wait;
  - an account that is not the writer (`E-ITER-WRITER`);
  - a blocked-by kind (`E-ITER-KIND-NOT-APPROVED`) (`scripts/lib/apply.py:60-95`).
- A Project other than the one intake recorded is refused in `project_of` (`apply.py:948-959`).
- Kinds dropped by `without` or switched off in `writes` are taken out and not run (`apply.py:103-114`).
- Rows can also end as `skipped-closed`, `drift`, `left-alone`, `already-correct`, `restricted`, or failed because a row they require failed (`apply.py:384-467`).

**`ready-check`**
- It judges only stories whose `approved` action is `verified` (`scripts/lib/readycheck.py:350`).
- An `already-correct` approved row goes to "start left to a person" (`readycheck.py:350-357`).
- It checks open blockers and unreadable blocker lists (`readycheck.py:192-193`).
- The watcher's own settings are not read (`readycheck.py:8-10`).

**Work map and waves**
- One task per (person, feature) that holds a story (`workmap.py:293-324`).
- Cards are one per open in-scope issue (`iterplan.py:930-934`).
- Waves 8 and 12 are the unbuilt ones (`data/vocabulary.json` `unbuilt_waves`). `ensure_unbuilt_lines` records `wave <n> not built in this version` (`intake.py:643-646`). Unbuilt lines make the status outcome `partial` (`closeout.py:250-257, 260-261`).

**Result block**
- It has nine keys (`closeout.py:30-40`). It is suppressed for `E-ITER-USAGE`, `E-ITER-NOT-A-PERSON-SESSION` and every exit-5 code (`closeout.py:42, 65-72`).
- A wait ends with one `DECISION NEEDED:` line (`iterplan.py:221-227`; `branches.py:52-54`).
- The `/sc:closeout` not-done note is read as carry-over, with source `closeout-note` (`scripts/lib/snapshot.py:42-45, 492-502, 567`).

## Not verified, not checkable, or not read

**Command-level sentences with no driver code (not checkable, not disagreements)**
- The "Status" paragraph, including the `v6.1.0` tag and "second increment" claims.
- `--unattended` and worker-start refusal.
- The usage block and every flag-combination refusal: `--config` with `--resume`, `--take-over` or `--amend-config` without `--resume`, `--refresh` or `--status` without an id, and "any other flag".
- "Start form only" for `--config` and `--iteration`.
- The sentence that no rule is stated for finding a run from its id alone.

**Not verified**
- The rule of what "every counting and checking step" covers.
- Whether `iterplan-worker.md` itself says "one stub file". I read the guard, not the agent file.

**Not read in full**
- I read only by `grep` or targeted lines: `gh.py`, `snapshot.py`, `rulings.py`, `journal.py`, `cli/review/ledger.py`, and `mapcheck.py`.
- I did not open `cards.py`, `themes.py`, `links.py`, `selection.py`, `assignment.py`, `planrecord.py`, `render.py`, `tables.py`, `keys.py` or `writeplan.py`.
- No text sentence cites behaviour inside them beyond what I confirmed from their callers.

I did not open `.dev/`, `tests/` or any design document. I read `SKILL.md` only for the wave names (8 handoffs, 12 publish), which match the text.
