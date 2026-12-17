sha256 of the file the reader was given: ba1ad90368124d45a33c23be5f2df0ea48a4a823ea0e5fb72910cc131f727ea9
reader prompt: ./artifacts/reader-prompts/apply-read-14.md

I found one disagreement between the text and the code, one omission, and one wording note. Everything else I compared matched.

## Disagreements (A and O)

**1. A, COMPLETE-CLAIMING. Line 10: "it is written only when all of these hold: ... the plan does not mark it as blocking `approved` (such a row is `left-alone` again)".**
- Code: `apply.py:210` (`decide`) tests `if row["blocks approved"]:`, so any non-empty mark makes the row `left-alone`. That includes the mark `no`.
- Where `no` comes from: `writeplan.py:214` (`piece`) sets `blocks = "" if observed == desired or observed in writable else blocks_if_other`. `writeplan.py:263` passes `blocks_if_other="no"` for the `iteration` row. `writeplan.py:195` (`classify`) uses the same truthiness test.
- What is wrong: a row marked `no` is set to another value but blocks nothing. By the text's own condition it passes "does not mark it as blocking `approved`". If its value is still the plan-time one, the text says it is written. The code never writes it and journals `left-alone`.
- The wording at line 11 ("a left-alone row that blocks nothing"), line 25 ("the plan marked the piece as set to another value") and line 29 ("a `restricted` or `left-alone` iteration row") is correct. Only this one condition in line 10 is too narrow, and it sits in a list that reads as the whole rule.

**2. O, borderline COMPLETE-CLAIMING. Line 17: "Before the dry run and before any check of `apply --approved`, `apply` stops with exit 1 ... when `apply-plan.tsv` does not exist". The same line later lists the `config.lock.json` refusals as coming "After the flags, `apply` opens the run like every verb and refuses".**
- Code: `iterplan.py:2370` runs `cfg = ctx.config()` before `iterplan.py:2372` tests `apply-plan.tsv`.
- What is wrong: a missing or non-JSON `config.lock.json` gives `E-ITER-RUN-NOT-FOUND` (exit 2), and an invalid one gives `E-ITER-CONFIG-INVALID` (exit 2). Both come before the missing-`apply-plan.tsv` stop (exit 1, no code).
- When both files are missing, the code answers with the config error. The text never says where the config refusals sit relative to the `apply-plan.tsv` stop, and its "before any check" wording reads as if the `apply-plan.tsv` stop comes first.
- The `config.lock.json` read is not part of "opens the run like every verb". That part (`iterplan.py:393-402`) only covers the run folder, the lock, a stopped run and the overwrite check. The config read is `Ctx.config()` (`iterplan.py:190-204`).

## Notes (N)

**N1. Line 12: "keep their text with each run of whitespace folded to one space".** `snapshot.cell` (`snapshot.py:57-59`) also strips leading and trailing whitespace. This changes nothing a reader would act on.

## What held

I compared these sentences and found no disagreement.

**Line 7**
- The eight kinds equal `EXECUTED` (`apply.py:292-294`).
- Only `apply.py` calls `build_write`, `g.write` and `set_approved`. The only other call is the one inside `set_approved` itself (`gh.py:771-774`).
- A blocked-by kind gives `E-ITER-KIND-NOT-APPROVED` (`apply.py:88-94`).

**Line 8**
- `E-ITER-LIVE-STALE` (exit 4) from `live.stale_reason` and `qa.plan_stale`, plus a strict `read_at > approval time` test (`apply.py:69-84`).
- The dry run makes no such check (`apply.py:231`).
- The issue is re-read fresh before each row (`apply.py:405`).
- I found no input to a repeat run's staleness tests that a run of `apply` changes.

**Line 9**
- `Backlog` is writable only for Status (`writeplan.py:409`).
- `assignee-remove` observes the login (`apply.py:188-189`).
- A third value is `drift` (`apply.py:208-216`).
- The two rulings that write over a set value are the `move` ruling's `iteration` row (`writeplan.py:483-522`) and the `assignee-remove` ruling (`writeplan.py:277-300`).

**Line 10, apart from the omission in finding 1**
- The order of the checks matches the code: closed, then approved-since-planning, then required rows, then value, then the restricted mark.
- A prior `verified` or `already-correct` row gives `already-correct` at the planned value and `drift` otherwise. The "an earlier run settled this row..." detail is used only for the plan-time value (`apply.py:434-448`).
- The `approved` row read-again branch matches (`apply.py:477-488`).
- The watcher-piece exception requires the `approved` row to be among `keep` (`apply.py:356-358`, `693-700`). It applies on the first repeat because the `approved` row runs last in plan order (`writeplan.py:559-565`).
- On a third run the `approved` row is `already-correct`, not `verified`, so the pieces and the `approved` row become `drift` (`apply.py:702-719`, `489-499`). The verdict is `E-ITER-WRITE-DRIFT` with exit 1, and `ends_11` fails (`state.py:901`).
- The last sentence holds. Only a prior `already-correct` `approved` row can reach the guard and the write again (`apply.py:473-518`).

**Line 11**
- Guard conditions (a) to (g) (`gh.py:661-755`), including the whole-second test (`gh.py:702`).
- Both times must be known (`gh.py:695`).
- The wait is 6 tries of 0.5 s (`apply.py:312-315`, `569-581`).
- The refusal is journaled `failed` with the first refusal named (`apply.py:510-513`).
- The pre-guard order (`apply.py:473-513`): drift for an already-approved or unreadable value, then the required-row state, then the restricted mark.
- A required row that ended in any state other than `restricted` or `skipped-closed` gives `failed` (`apply.py:384-393`).

**Line 12**
- `journal.append` passes `detail` through `untrusted_title` with a 300-character limit (`journal.py:39`).
- The dry run, the log, `restricted-writes.md` and `ready-check.md` all use `untrusted_title` (`apply.py:258-260`, `377-381`, `943`; `readycheck.py:383`).
- The machine columns are folded by `_v` (`apply.py:318-320`).

**Step 1 (line 16)**
- The digest covers `map.json` and the whole of `rulings.tsv` (`live.py:349-355`, `416-428`).
- `plan_stale` conditions (`qa.py:62-81`).

**Step 2 (line 17)**
- The dry run reads rows of kinds the config has not switched off, and the value only when the issue is open. It writes `apply-dry.md` and nothing else (`apply.py:231-271`).
- The `apply-plan.tsv` stop gives exit 1, status `failed` and no code (`iterplan.py:2372-2378`).
- Usage errors come first (`iterplan.py:388-392`).
- `E-ITER-RUN-NOT-FOUND` from `open_run` (`state.py:109-112`).
- `E-ITER-RUN-LOCKED` and the stopped-run code, both exit 4 (`state.py:179-192`, `716-723`).
- `E-ITER-OVERWRITE-REFUSED` over the four registered files (`iterplan.py:2450-2461`, `state.py:650-659`).
- A missing or non-JSON `config.lock.json` gives `E-ITER-RUN-NOT-FOUND`, and an invalid one gives `E-ITER-CONFIG-INVALID`. `ConfigError` is not a `ValueError` (`iterplan.py:199-204`, `config.py:90-102`).
- A missing `facts.json` is evaluated as an argument after `check_approved` and before `project_of` (`iterplan.py:2390-2391`, `647-653`).

**Step 3 (line 18)**
- The order of checks (`apply.py:60-95`).
- The review rule: `TARGETS = ("links", "plan")`, a non-`resolved` row (deferred included) that counts strict at its strictest member, and the `other` category never refusing (`review.py:34`, `259-269`, `305-309`, `390-411`).
- `read_writer`, and `read_project` with its two `E-ITER-PROJECT-FIELD` cases (exit 2).
- The Project comparison gives `E-ITER-REPO-REFUSED` (`apply.py:948-959`).
- `TRIES = 3` and `E-ITER-GH-READ` with exit 3 (`gh.py:24`, `311-315`).
- The first log write comes after `project_of`, so a step 3 refusal writes nothing to the log (`apply.py:1066-1071`).

**Step 4 (line 19)**
- Plan order and the intent, write, read-back, result sequence.
- The first non-good required row decides the state.
- A dropped kind gives `failed` ("not run").
- A required row left `verified`, `already-correct` or `left-alone` by an earlier run counts as ended well.
- The Approved-unreadable `drift` message and the `approved_here` exception.

**Step 5 (line 20)**
- `judge` checks run in order and `blocked` is last (`readycheck.py:146-194`).
- `own_skip_word` is `blocked`.
- Only a `verified` row is judged. The "left to a person" reasons match, including `already-correct` and "the approval line left out approved" (`readycheck.py:342-365`).

**Step 6 (line 21)**
- Every `ends_11` condition, including `jf` mtime strictness and the "no journal needed" case (`state.py:858-913`).
- A dry run records no approval id.
- `status --final` closes the run and builds escalations with outcome `partial` (`iterplan.py:2526-2536`, `closeout.py:222-261`).

**Line 25**
- The state definitions.
- The timeout regex and the exit codes 124 and 125 (`apply.py:298-301`, `872`).
- The `assignee-add` answer rules (`apply.py:821-838`).
- The four pre-call `failed` cases (`apply.py:762-794`).
- A refused call from the gh wrapper becomes `failed` with the code in the detail (`apply.py:395-402`).
- Post-call `failed` and `drift`, and the `assignee-remove` outcomes (`apply.py:839-851`).
- `resume` semantics (`apply.py:647-681`). Only rows in `keep` are resumed.
- Unreadable `approved` becomes `unknown` and then `drift`.

**Line 29**
- The count rule's targets via `selection.iteration_moves` (`selection.py:80-89`).
- Each subtraction and the log listing (`apply.py:972-1034`).

**Line 30**
- `verdict` uses `journal.last_states` over all actions and wins `FAILED` over `DRIFT` (`apply.py:1037-1056`).
- `ready-check` exit 1 with `E-ITER-WATCH-NOT-READY` and its message (`iterplan.py:2431-2442`).

**Line 31**
- Two board reads, one in `approved_run` and one in `count_rule`.
- `SnapshotError` for a spill is raised with exit 3 and code `E-ITER-GH-READ` (`snapshot.py:185-192`).
- `write_restricted` runs after `count_rule` (`apply.py:1092-1093`).
- A per-row board re-read is caught and the row ends `failed` (`apply.py:148-152`, `395-402`).

**Line 35**
- Unregistered verbs `prepare place` and `prs` are `None`-wave, and the wave 8 and wave 12 verbs are unbuilt (`iterplan.py:110-116`, `320-338`).
- `pull --refresh` gives exit 2 (`iterplan.py:673-676`).
- `pairs --new` is wave R (`iterplan.py:1231-1242`).
- The `handoffs` and `refresh` targets are unbuilt in `qa.unbuilt_message` (`qa.py:55-59`).

## Not verified

- `render.untrusted_title` and `render.fenced` behaviour, since `render.py` was not read. The text's claim covers GitHub text only. The approver's line is logged through `render.fenced` (`apply.py:1070`), which I treated as not GitHub text.
- `release-pieces.json` `write_calls`, `tables.py`, `keys.py`, `rulings.read_effective` and `planrecord.py` internals, which I did not open.
- "An approval has no effect on any of them" (line 35). I found no code path through which an approval reaches an unbuilt verb, but I did not trace every unbuilt verb.
- The wording "publication and messages" for wave 12 (line 35).
- The `ledger.py` internals beyond the status set (`open`, `resolved_check`, `resolved`, `regressed`, `deferred`). `review.py` decides the blocking rule.

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/`:
- `skills/sc-iteration-plan-protocol/refs/apply.md`
- `skills/sc-iteration-plan-protocol/scripts/iterplan.py`
- `skills/sc-iteration-plan-protocol/data/error-codes.json`
- `skills/sc-iteration-plan-protocol/data/vocabulary.json`
- `cli/review/ledger.py`
- in `skills/sc-iteration-plan-protocol/scripts/lib/`: `apply.py`, `journal.py`, `readycheck.py`, `writeplan.py`, `gh.py`, `live.py`, `state.py`, `qa.py`, `review.py`, `snapshot.py`, `selection.py`, `intake.py`, `closeout.py`, `config.py`
