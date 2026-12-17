sha256 of the file the reader was given: SKILL.md b796ef986b4b9e1860404a98e326555f8f294f13ddabe9971793991b2b399321; error-codes.json 92aa3c375f113afad7eb5e3ca37a92e2416553f1a024a67a310994213f26e42d
reader prompt: ./artifacts/reader-prompts/final-skill-B-read-1.md

Region B read (error table rows 20-38 of SKILL.md plus matching error-codes.json entries): no disagreements of type A or O found.

DISAGREEMENTS (A and O): none.

NOTES (N, wording only):
N1. Row E-ITER-NO-OWNER, When cell "a story has no candidate". Code: iterplan.py:1537-1560 and lib/assignment.py:198-207 only test the selected stories (`inp.selected`); an unselected story is never checked. The cell reads as the whole rule but names "a story", not "a selected story". Changes nothing a reader would act on, because assign runs after select.
N2. Row E-ITER-LIVE-STALE, the clause "a newer live read is not among the files `plan-writes` read (also in `prepare qa --target plan`, wave 9)". Code: iterplan.py:1903 calls qa.plan_stale (lib/qa.py:62-81) in prepare qa, and that function also gives the missing-file, hand-edit and no-ok-receipt causes. The parenthesis sits on one clause only. Nothing a reader acts on changes: the verbs to run are the same.

WHAT HELD (compared and equal):
- E-ITER-WORKER-STALLED: exit 4 (workers.py:47-48). A `replaced` row for the failed stub in worker --end-check (workers.py:589-596, iterplan.py:853-854). check qa with 2 or more worker ids that held the round stub, only when the report has problems (iterplan.py:2054-2060, workers.worker_ids_for). A worker started on a stub already replaced once (workers.py:371-374). worker --end-check with no start record, no wave-number check (workers.py:478-481). Guard preflight refusal (iterplan.py:877 start_wave, 938, 1126, 1275, 1912; workers.py:250-252). HOME unset at start (preflight, workers.py:144 and 51-57), at end-check (pointer_dir at workers.py:585), at take-over (abandon_started, workers.py:604), and in brief (brief.py:114 via models_text, called from Read.__init__, iterplan.py:2166). Waves 2-4 and 9 are the worker waves (WORKER_WAVES, workers.py:23 and qa.TARGET_WAVE).
- E-ITER-CYCLE: themes.py:174-201, 300-304; ORDER_KINDS are hard, partial, completion, planned-order only (themes.py:34-39); exit 1 through check_buckets (iterplan.py:1190-1199).
- E-ITER-THEME-TOO-LARGE: themes.py:224-227, strictly more than link_slice_size per theme block (a part is its own block); exit 1.
- E-ITER-REVIEW-CAP: qa.py:120-139 (len(rounds) >= cap_reviews, default 3, or last decision ESCALATE; cli/review/ledger.py:63-64, 119-122); review.py:399-411 (strict categories safety, data-loss, missing-requirement, unreadable; status not resolved); callers brief (iterplan.py:2144), ruling approve (2294), apply --approved (apply.py:85); exit 5; waves 4, 9, 10, 11.
- E-ITER-NO-OWNER: wave 6, exit 1, nothing written (iterplan.py:1549-1560).
- E-ITER-ROUTE-MISSING, E-ITER-HAND-EDIT, E-ITER-HAND-EDIT-UNVERIFIED: no raise site anywhere under src/superclaude (grep: only SKILL.md, refs/map.md, error-codes.json name them). "No code raises it in this version" holds.
- E-ITER-LIVE-DRIFT: live.py:125-145 and iterplan.py:1757-1780 (plan-facts.tsv baseline, snapshot baseline on first read, left-plan keys kept by live.write at 384-388, planned_keys at 39-58, move-ruling exemption, opened-since-snapshot); exit 1.
- E-ITER-LIVE-STALE: live.stale_reason (live.py:416-428: no read, map or rulings digest changed); qa.plan_stale (qa.py:62-81: missing file, hand edit, no ok plan-writes receipt, newer live read not in receipt inputs); brief rows differing from the file (iterplan.py:2167-2175); wave 11 newest read not later than approval (apply.py:73-84); `live --require-fresh` exit 4 (iterplan.py:1720-1728); apply with no apply-plan.tsv exits 1 with no code (iterplan.py:2372-2378).
- E-ITER-REVIEW-STALE: iterplan.py:2147-2164 (states none, revise, stale, escalate without Decision row, and the unreachable blocked) and 2294-2308 (ruling approve: escalate needs open decisions all named).
- E-ITER-NOT-APPROVER: iterplan.py:2245-2248.
- E-ITER-APPROVAL-REFUSED: iterplan.py:2249-2273, 2287-2293; brief.py:454-520 (exact line, without list, accept-findings token form, extra words); review.acceptance_problems (review.py:365-386).
- E-ITER-APPROVAL-STALE: apply.py:62-68; iterplan.py:2274-2280 and 2309-2319.
- E-ITER-NOT-APPROVED: apply.py:45-57; guard gh.py:673-678 cannot fire inside a row because check_approved already refused both cases.
- E-ITER-KIND-NOT-APPROVED: apply.py:35, 88-94 (blocked-by kinds only); writeplan.ORDER (writeplan.py:28-37) has no blocked-by kind, so make_row cannot build one; guard gh.py:679-682; filtered() removes dropped kinds before any row runs (apply.py:103-114, 1065).
- E-ITER-WRITE-FAILED: apply.py:1037-1056 (failed or intent last state of any action in the journal, or count-rule problems; wins over drift); causes at 396-402, 404-467, 473-558, 732-798, 853-895; requires() at 384-393 (failed, drift or not-run required row gives failed); gh.py:661-767 guard refusal; count rule apply.py:972-1034.
- E-ITER-WRITE-DRIFT: apply.py:208-216, 418-420, 434-466, 477-499, 543-558, 702-719 and _landed 839-851; verdict 1050-1055.
- E-ITER-WATCH-NOT-READY: readycheck.py:321-387 (only stories whose approved row is `verified`; already-correct goes to the left list; judge() incl. open blocker or unreadable list at 192-193); iterplan.py:2416-2445 exit 1.
- Exit codes, "stop"/"not a stop" effects and wave cells agree for every row read; json entries for these 19 codes read identical to the SKILL.md cells.

NOT VERIFIED:
- "outcome partial" in the E-ITER-WRITE-FAILED row for a run that fails only on the count rule with no failed or drift journal row: closeout.outcome_of (closeout.py:260-261) gives partial only when write_items or escalations list something. I did not find a concrete path where that case is reachable, so not reported as a disagreement.
- Exit codes and waves of ROUTE-MISSING and HAND-EDIT(-UNVERIFIED) (no code to compare against).
- "ISO 8601" for --at is Python's datetime.fromisoformat after replacing a trailing Z (iterplan.py:2262); I did not test which strings it accepts.

NOT READ: iterplan.py lines 470-780; lib files cards, links, rulings (except _approver), selection, workmap, mapcheck, render, tables, keys, snapshot, branches, planrecord, config (except WRITE_KINDS), brief.py 180-380, state.py beyond StateError, take_over, plan_hash/plan_code. For those I used grep for the 19 codes: no other raise site exists.
