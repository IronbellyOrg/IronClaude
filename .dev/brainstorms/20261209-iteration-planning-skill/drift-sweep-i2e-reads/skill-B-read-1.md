sha256 of the file the reader was given: 0d9064ce97763467c9f12f2664fa8ba5f7d302ec72dc444a7394473714f43e57 (SKILL.md); c323d7d7968c709c96b1fee84ae92bc4babfa69e9af3f3d9e69d0bb117a13e28 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-B-read-1.md

No Blocking disagreements found. I found two omissions (O) and a few wording notes (N). Neither omission changes a behavior a reader would act on in the normal case, so I graded both Medium.

## Disagreements

**O1. E-ITER-REVIEW-CAP, "the ledger holds 3 rounds or ended ESCALATE (`prepare qa`)"**
- Grade: Medium, consumer-unknown. It reads as the whole rule.
- The code does not compare against 3. `check_cap` takes `cap = ledger.get("cap_reviews", CAP)` and refuses when `len(rounds) >= cap` (`scripts/lib/qa.py:122-125`).
- The ledger's cap is whatever `superclaude review merge --cap` set when round 1 created it. That option defaults to 3 but is any integer of 1 or more (`cli/review/merge_cmd.py:64-70`, `cli/review/ledger.py:63-64`, `ledger.py:122`).
- Nothing in the skill passes `--cap`, so the text is true for ledgers made with the default.
- A ledger made with another cap would refuse at that count, not at 3.

**O2. E-ITER-LIVE-STALE, "`apply-plan.tsv` is missing, was edited by hand or no longer matches..."**
- Grade: Medium, consumer-unknown. The cell does not say which verb raises which condition.
- `apply --approved` with no `apply-plan.tsv` does not give this code. `_apply` returns a plain failed result, exit 1, with no error code, before `check_approved` runs (`iterplan.py:2372-2378`).
- The "missing / edited / no longer matches" conditions come from `qa.plan_stale` (`qa.py:62-81`). Only these verbs call it: `prepare qa --target plan` (`iterplan.py:1902-1910`), `brief` (`iterplan.py:2134`), `ruling approve` (`iterplan.py:2281-2286`) and `apply --approved` after its own file check (`apply.py:69`).
- `live --require-fresh` and `plan-writes` call only `live.stale_reason`, which tests for no live read or a changed map or rulings file (`iterplan.py:1721`, `iterplan.py:1796`; `live.py:416-428`).

## Notes (N)

- **N1.** E-ITER-LIVE-DRIFT says "unless a `move` ruling just added it". The code exempts every key that has an effective `move` ruling when it is absent from the earlier read, not only a newly added one (`iterplan.py:1763`, `live.py:126-138`).
- **N2.** E-ITER-WORKER-STALLED says "`check qa` finds two worker ids that ever held the round stub". It raises only when the report also has problems and the stub has had 2 or more worker ids (`iterplan.py:2054-2060`). The text puts it under "a replacement worker also failed", so the extra condition is implied.
- **N3.** E-ITER-LIVE-DRIFT writes `(E-ITER-WRITE-DRIFT)` without backticks. This is formatting only.

## What held (compared and equal)

**JSON against SKILL.md.** All 19 rows match their `error-codes.json` entries in every cell (code, wave, when, effect, exit). I checked this cell by cell.

**Row range.** WORKER-STALLED is row 20 and WATCH-NOT-READY is row 38.

**E-ITER-WORKER-STALLED**
- The code raises it with exit 4 (`workers.py:47-48`).
- The `replaced` row for a failed stub, a stub already replaced once, and "no start record" for any wave number in `end_check` all match (`workers.py:371-374`, `workers.py:480-481`, `workers.py:589-596`).
- The preflight refusal is raised by `prepare`, `prepare merge`, `pairs` and `prepare qa`, which are waves 2, 3, 4 and 9 (`iterplan.py:938-940`, `1126-1128`, `1275-1277`, `1912-1914`).
- A missing `HOME` stops started, end-checked, taken-over and `brief` calls (`workers.py:51-57`, `workers.py:144`, `workers.py:585`, `workers.py:604`, `brief.py:114`).
- `worker --end-check` does no wave-number check, so any wave with no start record gives this code.

**E-ITER-CYCLE and E-ITER-THEME-TOO-LARGE**
- The cycle check follows exactly hard, partial, completion and planned-order edges. Conditional and after-state edges are not followed (`themes.py:34-39`, `themes.py:174-201`, `themes.py:300-304`).
- The size check is per theme or part, and the limit is `link_slice_size` (`themes.py:26`, `themes.py:224-227`).
- Both give exit 1 and "not a stop" (`iterplan.py:1190-1199`).

**E-ITER-REVIEW-CAP**
- Apart from the cap in O1, the raise sites match the text, at `prepare qa` (`qa.py:132`) and in `brief`, `ruling approve` and `apply --approved` (`iterplan.py:2144`, `2294`; `apply.py:85`; `review.py:399-411`).
- The strict categories are safety, data-loss, missing-requirement and unreadable (`review.py:19-30`), counted when the row status is not `resolved`.
- Exit is 5 and the effect text matches the wait line.

**E-ITER-NO-OWNER**
- It fires in `assign` at wave 6, exit 1, when a selected story has no candidate (`iterplan.py:1549-1560`, `assignment.py:205-207`).

**E-ITER-ROUTE-MISSING, E-ITER-HAND-EDIT, E-ITER-HAND-EDIT-UNVERIFIED**
- No Python file under `src/superclaude` names any of them. "No code raises it in this version" is true.

**E-ITER-LIVE-DRIFT**
- The baseline is the previous projection, or the snapshot on the first read (`iterplan.py:1758-1764`).
- It reports a changed value, a planned key missing from the earlier read, and an in-scope issue opened since the snapshot (`live.py:125-145`, `live.py:255-263`).
- `live` exits 1 (`iterplan.py:1772-1779`).

**E-ITER-LIVE-STALE**
- The other conditions match: no live read, a changed map or rulings file, a newer live read not among the files `plan-writes` read, hand edits, and `brief` rows differing from the file (`live.py:416-428`, `qa.py:62-81`, `iterplan.py:2167-2175`).
- "A rebuild that leaves the same bytes is not stale" holds because staleness compares hashes. "No ok `plan-writes` receipt means stale" holds at `qa.py:65-70`.
- At wave 11 the newest live read must be later than the approval (`apply.py:73-84`).
- The exit is 4.

**E-ITER-REVIEW-STALE**
- The states none, revise, stale and escalate-with-no-open-Decision-row map to the text (`iterplan.py:2148-2164`, `review.py:294-320`).
- The `ruling approve` rule that every open Decision row must be named is at `iterplan.py:2300-2308`.

**E-ITER-NOT-APPROVER**
- Raised when `--by` is not the approver's id (`iterplan.py:2245-2248`).

**E-ITER-APPROVAL-REFUSED**
- Every listed case is raised, with exit 4:
  - a bad `without` list
  - a bad `accept-findings` list
  - extra words after the allowed parts
  - another run
  - a relay with no name
  - `--relayed-by` on the chat channel
  - an `--at` that is not ISO 8601
  - an `accept-findings` token that is not an open Decision row at its cap
- Sites: `brief.py:454-520`, `iterplan.py:2249-2273`, `iterplan.py:2287-2293`, `review.py:365-386`.

**E-ITER-APPROVAL-STALE**
- All three cases are raised (`apply.py:63-68`, `iterplan.py:2274-2280`, `iterplan.py:2309-2319`).

**E-ITER-NOT-APPROVED**
- It is raised for a missing approval id (`apply.py:45-57`).
- The guard has the same refusal for another plan hash (`gh.py:673-678`), but `check_approved` refuses with APPROVAL-STALE first (`apply.py:62-68`).
- The approval is never `None` in an `apply` row, so the guard cannot give this code there.

**E-ITER-KIND-NOT-APPROVED**
- `check_approved` tests for the two blocked-by kinds (`apply.py:35`, `apply.py:88-94`).
- The plan builder only builds the eight other kinds (`writeplan.py:28-36`, `release-pieces.json` `write_order_per_story`).
- The guard refuses when the approval drops `approved` (`gh.py:679-681`), but `filtered` removes dropped kinds before any row runs (`apply.py:103-114`, `apply.py:1065`).

**E-ITER-WRITE-FAILED**
- Every listed cause is journaled `failed` or `intent`, and `verdict` makes it win over drift (`apply.py:1037-1056`).
- The causes: a failed write, read-back or count rule; a read error inside a row (`apply.py:395-402`); a missing label, board item, target iteration or Project option (`apply.py:739-798`); a required row that failed, drifted or never ran (`apply.py:384-393`); an unsettled `intent`; and a guard refusal on `approved` (`apply.py:509-514`).

**E-ITER-WRITE-DRIFT**
- The drift sites all match:
  - a changed value
  - an already-approved or unreadable approval
  - a read-back that is neither the planned nor the old value
  - the repeat-run and watcher-piece drift cases
- A drifted `iteration` row fails the count rule (`apply.py:972-1034`), so the run ends as WRITE-FAILED unless the rule does not count that story.

**E-ITER-WATCH-NOT-READY**
- It is raised from `ready-check` at wave 11 with exit 1 (`iterplan.py:2431-2442`).
- The story must be one this run approved (final state `verified`). The skip words include `blocked` for an open blocker or an unreadable blocker list (`readycheck.py:192-193`, `readycheck.py:343-365`).

## Not verified

- I could not verify the waves and exit codes of ROUTE-MISSING, HAND-EDIT and HAND-EDIT-UNVERIFIED. They have no code to compare with.
- I did not trace "outcome partial" for every WRITE-FAILED case. Outcome comes from `closeout.outcome_of`. A failure caused only by the count rule, with no `failed`, `drift`, `restricted` or `closed` journal row, would leave no escalation item. I could not show that case is reachable.
- `brief` and `ruling approve` have a `blocked` ledger-state branch in their REVIEW-STALE logic that the text does not list (`iterplan.py:2157`). `refuse_while_blocking` runs first, so I believe it is unreachable, but I did not prove that across every ledger shape.
- The `refs/apply.md` pointer in WRITE-DRIFT: I only confirmed that the file has "repeat run" and drift lines. I did not read it against the code.
- For `cards`, `links`, `rulings`, `selection`, `workmap`, `mapcheck`, `writeplan` (beyond the kinds), `render`, `tables`, `keys`, `snapshot`, `journal`, `planrecord`, `branches`, `config` and `intake`, I grepped for raise sites of the 19 codes only. I did not read them in full. The only raise sites found are the ones listed above.
- For `state.py` and `cli/review/ledger.py`, I read only the error class and the lines named above, plus a grep for the codes.

Files, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/`:
- `skills/sc-iteration-plan-protocol/SKILL.md`
- `skills/sc-iteration-plan-protocol/data/error-codes.json`
- `skills/sc-iteration-plan-protocol/scripts/iterplan.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/` (`workers.py`, `review.py`, `brief.py`, `live.py`, `qa.py`, `apply.py`, `readycheck.py`, `closeout.py`, `themes.py`, `gh.py`, `assignment.py`)
- `cli/review/ledger.py`
- `cli/review/merge_cmd.py`
