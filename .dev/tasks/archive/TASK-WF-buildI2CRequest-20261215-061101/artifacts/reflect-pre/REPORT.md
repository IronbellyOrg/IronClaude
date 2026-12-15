# Pre-execution review of the plan TASK-WF-buildI2CRequest-20261215-061101

Status: complete
Form: shortened. One fresh read-only `reflect-reviewer` agent (no second reviewer, no blind calibration, no adversarial merge, no evidence-validator agent). The same shortened form was used for the I-2b plan. The reviewer ran no command and wrote no file; I (the orchestrator) saved its answer here.
Reviewer verdict: FAIL (one Blocking finding)

finding_counts: {blocking: 1, label_high: 0, medium: 4, note: 8}

## Findings

| # | Grade | Task | Finding |
|---|---|---|---|
| F1 | Blocking (Decision) | 2 | The body says a colliding group "is not stored over the first" (so the first pair's task stays under the id), but the acceptance line says the call "never returns a single task for the id". Both cannot hold; a test written to one fails against code written to the other. Pick one shape (keep the first and drop the second, or drop both) and state it in the body, the acceptance line and the test. Evidence: plan Task 2 body and acceptance; `scripts/lib/workmap.py` lines 299 to 311. |
| F2 | Medium | 5, 6 | The N3 item "rule 5 ignores partners placed by rule 5" is routed to `select.md` (Task 5), but the sentence is in `refs/assign.md` line 30 (row 5, `same-owner`); `assignment.py` lines 217 to 226 follow any placed partner. Task 6 leaves it out. Also the select.md item should say the ruling list omits `person`. |
| F3 | Medium | 4 | Task 4's acceptance asks for one negative per check id, weaker than the Constraints rule (a failing negative per added condition). |
| F4 | Medium | 4 to 16 | No ledger column marks "differs from the requirement", so Task 16 cannot collect DV15 differences from the ledger. |
| F5 | Medium | 16 | The 37 to 38 edit list is incomplete (design copy lines 92, 486, 776, 898 also hold counts, two are sums) and the acceptance line "no statement of 37 remains" would force edits that break a sum. |
| F6 | Note | 6 | `assign.md` line 18 also says a person or theme-owner ruling "is the approver's own act". |
| F7 | Note | 9 | The "router" check does not name its three files; `tests/skills/iteration_plan/test_approved_guard.py` lines 133 and 136 also say "router". |
| F8 | Note | 8, 9 | Cited test line numbers move after Tasks 3 to 7; re-read before relying. |
| F9 | Note | 17 | "The five known warnings of the base head" was never compared with the base. |
| F10 | Note | 4 | `map_25` runs to line 578, not 560. |
| F11 | Note | all | The spec's review cap and "stage `.dev/tasks`" are not in the plan; Task 17 leaves the `Status: STUB` line of the result file open. |
| F12 | Note | 1, 7 | `fmt_value` quotes a value with a space or quote, so `dir=` may print quoted. |
| F13 | Note | 16 | The two design files differ by scrubbed names, so "identical text" must read "identical changed hunks". |

## Whole-line output tests (Task 1 risk)

The reviewer found no test that compares a whole `ITERPLAN` output line; helpers filter on the `ITERPLAN ` prefix and read `key=value` with a regex. Adding `dir=` is very unlikely to break one.

## What the reviewer checked

Coverage of items 1 to 9 against Tasks 1 to 17 (gaps are F2 and F4); every cited code line (state.py 80 and 122, iterplan.py 310/370/379/405, workers.py 404, the guard lines, config.py 21 and 429 to 439, workmap.py 304 and 443, closeout.py 42, the mapcheck, selection, assignment and writeplan lines, the test and command lines, `cards.md:7` against `thresholds.json`); that `test_config.py:291` already covers the loader refusal; that a non-empty `problems` fails `build map`; that adding `E-ITER-USAGE` changes no behaviour of `closeout`; that the guard hook, the size rule and the eight ClickUp names are untouched; that every `Depends on` names a lower task. Not checked: no test or tool was run.

## Route

`remediate.py route --blocking 1 --label-high 0 --medium 4`: surgical. Only F1 is repaired. F2 to F13 are follow-up candidates, never repaired in the plan; Tasks 5, 6, 10 to 15 and 16 give the executor the room to handle F2, F4 to F7 and F13 as part of their own method (recorded in the result file).
