R1 Medium | ref line 10 | code state.py:589-615, state.py:446-447, review.py:285-291, iterplan.py:2004 and 2102 | text says: a hand-placed `handoff/` file "marks waves 9 and 10 stale (the run then goes back to wave 9)" | code does: only wave 10 is marked stale. No verb registers wave 9 (the `register(...)` calls in iterplan.py carry waves 0-7 and 10; `prepare qa` and `check qa` carry wave None), so no receipt holds a wave 9 input hash and `stale_waves` can never list 9. Wave 9 goes back because its end check fails. `ends_9` calls `ledger_gate`, and `subject_current` compares the review stub's recorded "Plan hash" with `plan_hash(run)`, so the loop state becomes "stale". `next_wave` then returns wave 9 with `reason=unfinished` (or the `plan_stale` text), not `reason=stale:...`. The end result (resume at 9) is as stated, but the reason a person or script sees differs | suggested text: "...changes the plan code and the approval check. Wave 10 is marked stale. Wave 9's end check stops holding, because the plan review recorded the old plan hash, so the run goes back to wave 9 (`NEXT` shows `reason=unfinished`, not a `stale:` reason)."

R2 Note | ref line 10 | code state.py:238-247 | text says: the fenced body leaves "the marker lines" out | code does: a `BUILT-START` line met while a fence is already open is kept in the body. Only the line that opens a fence and the `BUILT-END` line are dropped. A line containing both markers closes then reopens the fence and is dropped | suggested text: "...with the opening `BUILT-START` line and the closing `BUILT-END` line left out (a second `BUILT-START` line inside an open fence stays in the body)".

R3 Note | ref line 8 | code iterplan.py:1859-1863, 2007-2012, 388-392 | text says: the two `qa` verbs "need `--run` (exit 2 with `E-ITER-USAGE` without it)" | code does: `--target` is also required. A missing `--target` is an argparse error, so `E-ITER-USAGE` and exit 2, and it is raised before the `--run` check and before any run is opened. The ref names `--target handoffs` but never says it is required | suggested text: "they need `--target` and `--run` (either missing is exit 2 with `E-ITER-USAGE`)".

R4 Note | ref line 8 | code state.py:179-192, 727-734 | text says: a missing or other-session lock is `E-ITER-RUN-LOCKED`, and a stopped run is exit 4 with the recorded stop code, listed as parallel cases | code does: `hold` checks the lock first and checks "stopped" only after the lock passes. A stopped run whose lock is missing or held by another session reports `E-ITER-RUN-LOCKED`, not the stop code | suggested text: "...a stopped run, once this session holds the lock, is exit 4 with the code recorded when it stopped".

R5 Note | ref line 7 | code iterplan.py:328-336 | text says: "If the run cannot be found, held or is stopped, that is ignored" | code does: it ignores a `StateError` from `open_run`, `hold` and `refuse_if_stopped` (and the other `KNOWN_ERRORS`). The sentence is grammatically broken, because "cannot be ... is stopped" mixes forms | suggested text: "If the run cannot be found, this session does not hold it, or it is stopped, that is ignored..."

R6 Note | ref line 7 | code iterplan.py:341-350 | text says: "The flag parser takes the next token as the value of `--run` or `--session` even when that token is another flag" | code does: this is correct. It also lets the last occurrence of a repeated flag win. A trailing `--run` with no next token gets no value, so no run is opened. Both are unstated | suggested text: add "A repeated flag: the last one wins. A `--run` or `--session` with no token after it is ignored."

CODE-QUESTION: iterplan.py:330-332 calls `open_run`, which removes group and other permission bits from the whole run folder, before `hold` checks the lock. A not-built verb therefore changes permissions on a run that another session holds, or that is stopped, and then ignores the refusal. The ref states this behaviour correctly.

Everything else matches the code:
- The reply line, exit 2, no flags parsed beyond `--run` and `--session`, and the session fallback order.
- The "write nothing except the wave 8 line" rule.
- The traceback cases for a damaged `run.lock` or `state.json`: a bad lock parse is an uncaught `ValueError`, a lock with no `session` an uncaught `KeyError`, and an unparsable `state.json` is hit only after the lock check passes.
- The `prepare qa` and `check qa` path: `run=` and `dir=` added, no wave 8 line, one record line and one receipt, and nothing logged for refusals.
- Wave end by whole-line match, and `intake` writing the line on a new run and appending it on a resume.
- The `handoff/` hash rules: any depth, `.tmp-*` skipped, a no-marker file adds its path with an empty body, an unclosed fence runs to the end of the file.
- The approval brief's launch-route text.
- Wave 13 `partial` with a sentence starting `wave 8 is not built`, and `stopped` with no escalations.
- Every verb, flag, wave number, code and file name the ref names exists in the code.

COUNTS blocking=0 medium=1 note=5
