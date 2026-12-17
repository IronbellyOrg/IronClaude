sha256 of the file the reader was given: 7194206c36a11e2ce549396aaa845b5b72918f7904673379393a6cb14021f787
reader prompt: ./artifacts/reader-prompts/apply-read-4.md

Two real disagreements (one A, one O), a third A that is a low-confidence reading call, and several notes. Everything else I checked matches.

The text file has 35 lines, cited below by its own line numbers. Code citations are `apply.py`, `iterplan.py`, `qa.py`, `readycheck.py`, `gh.py` and `state.py`, all under `.../sc-iteration-plan-protocol/scripts/` (`lib/` for all but `iterplan.py`).

## Disagreements (A and O)

**1. A (low): the "no plan file" case gets the wrong exit code in Order step 1.**
- Text, line 16: "The same refusal is given when ... `apply-plan.tsv` is not what the last ok `plan-writes` wrote ... (there is no such run of `plan-writes` or no plan file, ...)". "The same refusal" is `E-ITER-LIVE-STALE`, exit 4.
- Code: for `apply`, a missing `apply-plan.tsv` never reaches that refusal. `_apply` returns exit 1, status `failed`, with no error code and the message "there is no apply-plan.tsv: run plan-writes first" (`iterplan.py:2372-2378`). That runs before `check_approved` (`iterplan.py:2390`).
- `qa.plan_stale` does return `PLAN_STALE` for a missing file (`qa.py:69-70`). That is only reachable for `apply` if the file disappears after the check.
- Step 2 (line 17) states the exit-1 behaviour correctly, so the text contradicts itself. Only step 1 is wrong for `apply`.

**2. A (low, scope reading): line 8 says `apply` refuses with `E-ITER-LIVE-STALE`, but only `apply --approved` does.**
- Text, line 8: "`apply` refuses with `E-ITER-LIVE-STALE` unless the newest live read is later than the approval and the write plan is current."
- Code: the staleness checks (`live.stale_reason`, `qa.plan_stale`, and the `read_at > approval time` comparison) sit only in `check_approved` (`apply.py:69-84`).
- The bare `apply` dry run (`iterplan.py:2381-2389` calling `apply.py:231`) makes none of them. It only needs `apply-plan.tsv` to exist.
- The bullet reads as covering `apply` in general. Step 2 does not say the dry run skips the check.

**3. O: Order step 4 treats a required row as "never ran" without saying that an earlier run's journaled state counts.**
- Text, line 19: a row whose required row "never ran (a kind dropped by `without`, for one) ... is journaled `failed`, so dropping a kind that other rows require fails those rows".
- Code: `Applier.states` starts as `journal.last_states(run)` (`apply.py:348`), and `requires()` reads it (`apply.py:384-393`). A required row that an earlier run journaled `verified`, `already-correct` or `left-alone` is good even if this run dropped its kind.
- Line 11 says this ("unless an earlier run journaled that row settled"), but only for the `approved` row. Step 4 reads as the whole rule.
- So on a repeat run with `without <kind>`, the dependent rows do not fail if the dropped kind's rows were settled earlier.

## Notes (N)

- **Line 18, where the account-read failure sits.** The `E-ITER-GH-READ` for a failed read of the account sits in the parenthetical about the Project check. The account read happens earlier, at the writer step (`intake.read_writer`, `apply.py:86`). The code, codes and exit numbers are all correct; only the position is blurred.
- **Line 19, "Two checks come before this one."** True for the `approved` row on a first run. On a repeat, the prior-`verified` read-again branch (`apply.py:477-488`) runs before the already-approved `drift` check (`apply.py:489-499`). The same `approved_here` bypass exists for watcher pieces (`apply.py:708-709`). Line 10 covers both cases.
- **Line 9, the Status parenthetical.** "(empty; for the Status, empty or `Backlog`; ...)" lists the plan-time values. At apply time `decide` compares against the exact planned value (`apply.py:208-216`). A Status planned as empty that now holds `Backlog` is `drift`, not written. The words "still holds the value seen when the plan was made" are correct; the parenthetical could be misread as accepting either value at write time.
- **Line 25, the last sentence on assignee set rules.** "(for `assignee-add` the login being among the assignees, and for `assignee-remove` the login being gone, count as the planned value whoever else is assigned)" is true only for the interrupted-run read (`resume`, `apply.py:660`, `_set_rule` at `apply.py:683-691`). It sits in the `intent` context, so it is not wrong. The post-write check for `assignee-remove` is stricter (`apply.py:839-843`, verified only when `now == was - {login}`).
- **Line 31, "`apply` writes it on every approved run."** `write_restricted` runs after `count_rule` (`apply.py:1092-1093`). If the board read inside `count_rule` raises, the file is not written. Edge case only.

## What held

- **Line 3 and line 7, write kinds.** The eight kinds equal `EXECUTED` (`apply.py:292-294`) and `write_order_per_story`. The blocked-by kinds are refused with `E-ITER-KIND-NOT-APPROVED` (`apply.py:88-94`).
- **Line 8, the rest.** `apply` does not run `live`. A row is read fresh before its write (`apply.py:405`). A repeat run changes none of the staleness inputs.
- **Line 10, repeat-run rules.**
  - Prior `verified`/`already-correct` becomes `already-correct` at the planned value, and `drift` otherwise. The detail wording for the plan-time value and the third-value case both match (`apply.py:434-467`).
  - The `approved` re-read matches (`apply.py:477-488`).
  - The watcher-piece rule via `approved_here` matches (`apply.py:693-700`).
  - The third-run `drift` sequence and its `E-ITER-WRITE-DRIFT` exit match `verdict` (`apply.py:1037-1056`), as does the point that the `approved` row with prior `already-correct` can be written again.
- **Line 11, the `approved` guard.** All of these match `approved_refusals` (`gh.py:661-755`) and `_approve`/`_clock_after`/`_context`:
  - Every guard condition.
  - Last-for-story ordering.
  - The `drift` before the guard.
  - The `failed` with the first refusal named.
  - The pre-guard states: `skipped-closed`, inherited `restricted`/`skipped-closed`, otherwise `failed`, and the plan-marked `restricted`.
  - The wait loop (`WAIT_TRIES=6`, 0.5 s).
- **Line 12, untrusted text.** Journal `detail` goes through `untrusted_title` (`journal.py:39`). The `note` log line, `restricted-writes.md`, `ready-check.md` and `apply-dry.md` all do the same. The machine columns fold whitespace via `snapshot.cell` (`snapshot.py:57-59`, used by `_v`).
- **Line 16, Order step 1.** The digest covers `plan/map.json` and the whole `rulings.tsv`, config-change rows included (`live.py:349-355`). The `plan_stale` cases match (`qa.py:62-81`). Exit 4 matches.
- **Line 17, Order step 2.** The dry run reads the issue of each kept row and the value for open issues. It writes `apply-dry.md` and nothing to GitHub or the journal.
- **Line 18, Order step 3.** The order matches `check_approved` plus `approved_run`/`project_of`. Exit codes match (4, 5, 4, 2, 3). A refusal logs and journals nothing, because `log` comes after `project_of`.
- **Line 19, the rest of step 4.** Dropped and off rows are listed in the log. The required-row evaluation (first bad row decides, inherit rules, `intent` included) matches.
- **Line 20, Order step 5.** `blocked` is the last check in `judge`. The `verified`-only rule matches. The "already-correct" reason, the "not run" / "left out approved" reasons and the "no approved row" fallback match (`readycheck.py:343-357`).
- **Line 21, Order step 6.** Matches `ends_11` (`state.py:858-913`). `status --final` has no wave requirement (`closeout.check_lock` and `close`).
- **Line 25, journal states.**
  - The seven states match.
  - The timeout regex, with exit codes 124 and 125, matches.
  - The four pre-call `failed` cases match `_build`.
  - The `E-ITER-REPO-REFUSED` path via `execute` matches.
  - The post-call failed/drift rules match `_landed`.
  - The `assignee-add` special cases match.
  - The `approved` read-back rules match.
  - The `resume` behaviour for interrupted writes, including `unknown` settling as `drift`, matches.
  - The journal has a single writer module.
- **Lines 29-31, counts and exit codes.**
  - The count rule's target selection matches `selection.iteration_moves` (`selection.py:80-89`), including the not-a-person rule.
  - The count-rule subtractions and log lines match.
  - Exit 0/1, `E-ITER-WRITE-FAILED` winning over `DRIFT`, the drift count in its message, and the `ready-check` exit-1 message form all match.
  - `error-codes.json` agrees on `E-ITER-LIVE-STALE`, `NOT-APPROVED`, `KIND-NOT-APPROVED`, `WRITE-FAILED`, `WRITE-DRIFT` and `WATCH-NOT-READY`.
- **Line 35, not built.** The unregistered verbs are `prepare place`, `prs`, `build handoffs`, `check handoffs` and `publish-prep`, with waves 8 and 12 (`vocabulary.json` `unbuilt_waves`). `pull --refresh` and `pairs --new` return exit 2. The `handoffs` and `refresh` targets of `prepare qa`/`check qa` are not built (`qa.py:55-59`). Exit 2 for `prepare place` and `prs`, with no wave, matches.

## Not verified or not read

- **Not verified.** "wave 12 (publication and messages)" is a wave label that no file I read contains. "An approval has no effect on any of them" is a negative claim I could not confirm from code. I did not trace every field of `state.next_wave` behind the `status --final` escalation claim (line 21). I read only the escalation and outcome code in `closeout.py`.
- **Edge case I could not confirm is reachable.** A timed-out `assignee-add` call that nonetheless returns a parseable assignee list not containing the login ends `failed`, not "read-back alone counts" (`apply.py:822-838`).
- **Not read or only grepped.** `tables.py`, `keys.py`, `rulings.py` and `planrecord.py` (named in the brief, not opened). `state.py`, `qa.py`, `intake.py`, `render.py`, `snapshot.py`, `review.py`, `selection.py`, `brief.py` and `closeout.py` I read or grepped only in the ranges above. I did not open `.dev/`, `tests/` or any design document.
