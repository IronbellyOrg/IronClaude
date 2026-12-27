First review: there are no earlier blocking findings to mark.

**Acceptance criteria**

- **T1.AC1 met** (tests for the numbers-only edge cases in section 5.3 of the experiment's spec): `.dev/eval-workspaces/exp-find-then-disprove/tests/test_passrule.py:40-46`, `:53-61`.
- **T1.AC2 unmet** (token limit and stand-ins, meaning the estimated token count used for a timed-out call): F1.1, `.dev/eval-workspaces/exp-find-then-disprove/ftd/passrule.py:49-50`. The token limit itself and the stand-in cases where tokens are within the limit behave correctly (`tests/test_passrule.py:66-75`).
- **T1.AC3 met** (one missed security case fails line 2 and the reason is not "incomplete"): `ftd/passrule.py:47-48`, `tests/test_passrule.py:84`.
- **T1.AC4 met** (reason words, and listing line numbers for mixed failures): `ftd/passrule.py:57-63`, `tests/test_passrule.py:81-89`.
- **T1.AC5 met** (saved failing and passing runs): `T1.AC5@.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/t1-red.md:18`, `T1.AC5@.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/t1-green.md:8`.

**Findings**

F1.1 ac=T1.AC2 at=.dev/eval-workspaces/exp-find-then-disprove/ftd/passrule.py:50 anchor="4 stand-ins of arm B, or a missing stand-in, do not meet it and give `incomplete`" chk=y,n,n,n family=standin-reason-word fix=give line 3 the word "incomplete" whenever the stand-in condition fails (too many or missing), not only when the token ratio passes, and update the expectation at tests/test_passrule.py:87 covers="4 stand-ins of arm B, or a missing stand-in ... give `incomplete`": when there are too many or missing stand-ins and the token ratio also fails, the reason comes out as "lines 3" instead of "incomplete". The spec says without qualification that with more than 3 stand-ins "line 3 is not met and the reason word is \"incomplete\"" (SPEC.md:272). Plan decision D5 (how a missing stand-in is treated) says the same for a missing one. A missing stand-in in the one-step arm (arm A) lowers its token total, which can itself make the ratio fail and so hide "incomplete".

There is a counter-reading. Plan decision D9 (how the reason word is chosen) and the fourth criterion list line numbers when two different kinds of failure occur, and the implementer treated "too many tokens plus too many stand-ins" that way. Both failures sit on line 3, and the spec's stand-in sentence makes no exception, so I marked it unmet. The pass or fail result is the same either way; only the reason text differs.

I did not rerun the tests or check the hashes of the saved raw logs.
