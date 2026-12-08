# T1 reflection card (UC-1, pre-execution), second review (replacement plan)

Plan: .dev/tasks/to-do/TASK-WF-designRegen-20261204-174057/TASK-WF-designRegen-20261204-174057.md
Spec: .dev/tasks/to-do/TASK-WF-designRegen-20261204-174057/source.md (the old design plus a "Revision 1" section at lines 436 to 461 that lists the four blocking and eight medium findings of the failed first review)
Orchestrator: inline T1 card (hypothesis_source: inline-fallback)

## Coverage

- Pass 1 (labeled IDs): 0 parsed. Pass 2: 26 inferred rows (artifacts/coverage-matrix.json), 24 matched by word containment (union 0.9231). Unmatched: INF-007 (source.md:26) and INF-012 (source.md:39), the same two word-overlap misses as in the first review; Tasks 4 and 6 to 8, and the Constraints, carry them.
- `coverage_degraded: parsed-sparse` (inferred 26 > parsed 0): no Tier 1 stop, so Tier 2.
- Every blocking finding F1 to F4 and every medium finding F5 to F12 of the first review maps to a task: F1 to Tasks 3 and 4, F2 and F3 to Task 8, F4 to Task 10, F5 and F9 to F12 to Task 1, F6 to Task 3, F7 to Task 8, F8 to Task 9.

## Risk findings (grounded in what the orchestrator re-read)

- R1 (Medium). Task 3 requires the O9 key phrase and each limit clause to occur exactly once in the whole contract, but they are only known when the bullet is written; Task 4 then copies them into the test row. The order of tasks (3 then 4) supports this. The deletion tests at tests/skills/test_worker_contract.py:4601-4618 use `text.replace(phrase, "")` over the whole contract, so a phrase repeated elsewhere would change what the test proves.
- R2 (Medium). Task 8's vocabulary test lists the allowed backticked hyphenated tokens; whether any other hyphenated backticked token appears in the final sub-bullets (the plan writes `by-dispatch`, `terminal-*`, six codes, `waiting-on-person`) can only be settled when the text exists.
- R3 (Note). The new source file is the old design plus Revision 1, so the superseded consent text (DS-2 to DS-4, section 5, parts of sections 6, 8, 10) is still in `source.md`; section 0 and Revision 1 say so, and the plan restates every changed rule.
- R4 (Note, process). The package's `source.md` was copied with a byte-comparing `cp` instead of the Write tool the workflow reference names; the bytes are identical (cmp).
- R5 (Note). Installed Orca release syntax, live row shape and issue 1209's landing status are unverified; Task 10 has a no-edit path for 1209.

## Best-practice grade

4 of 5.

## Self-reported confidence

0.78
