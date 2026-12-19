# Round 3 (invariant response), Variant 3 (refactorer)

Abbreviations as in r25-faultfinder.md. Every quote was re-read on disk this round.

**INV-001: ACCEPT as fact, QUALIFY as finding.** On disk, `full-submit` "stays refused until the owner approves amendment A5" (ct:337), `SUBMIT_AUTHORIZED = False` (handoff.py:527), level full "open no pull request" (lp:34), and level worktree bans `/sc:pr-submit` (lp:27). So today every agent in scope writes `pull_request: none` (lp:74), and D1 stays dead until A5. A person's own typed `/sc:pr-submit` (ct:279) is the only way around this, and no rule carries its number into `result.md`. Steelman: owner answer 1 (source:111) assumes a pull request exists. But the text governs after A5, and nothing is lost. This is part of C-008's owner question ("D1 is inert until A5: accept, or name a number source?"). On its own it is Medium.

**INV-002: ACCEPT. Blocking (Decision).** plan:34 says "This duty follows Completion". ct:356 says "Right after `complete` the coordinator renames `result.md` to `result.done`". plan:35 triggers the notice on `result.md` and puts only the number save "before `result.md` is renamed". If the coordinator reads in order, it sends zero notices. If it checks the notice first, a wake with checks not yet green still loses the notice for good. source:33 has the same trigger, so the fix starts in the SPEC (D1.1 trigger and order), then the PLAN (Task 1 Notice, Task 6 phrase, Task 7 group).

**INV-003: ACCEPT (a) and (c), QUALIFY (b) and (d). Medium, folded into the C-008 fix.** Point (c) holds: complete runs "only under that issue's grant row" (ct:353), and "At completion" (plan:35) is undefined without it. Point (b) asks for a named read for a stated outcome. Point (d) is a Note.

**INV-004: ACCEPT. Blocking (Missing, and needs a Decision).** The only cleanup trigger is the closeout (plan:39), and spec D4 step 1 has none either (source:61). source:98 requires "after the person unpins it the next wake asks the delete question once", and plan:130 keeps only the pinned half. Steelman for Medium: the failure is safe, because the worktree is kept. But a wake-time re-check is a new coordinator step that needs the owner's approval, as open item 2 did (source:118). Fix: SPEC D4 step 1 (re-check at wake, with a pending mark), then PLAN Task 1 Cleanup and Task 7. This is its own item, not part of C-008.

**INV-005: ACCEPT. Blocking (Missing).** `idle-prompt probe` occurs at plan:35 and twice at plan:37, and `` still exists in `orca worktree list` `` comes before the clause. So deleting "and that its agent shows an idle, empty prompt on the idle-prompt probe; when either check fails it tells the person and sends nothing" keeps every not_done phrase (plan:109). source:87 and source:83 require that a mutation removing these checks fails. This is the same class as C-001. Fix in the PLAN only: add `when either check fails it tells the person and sends nothing` to Task 6 not_done (unique: plan:39 says "asks nothing") and to Task 7.

**INV-007: QUALIFY. Medium (C-009 moves up from Note).** The mark is set at the question with or without a grant row (plan:36). But source:98 asks only that "a missing grant row stops before closeout", and the plan meets that. The person can still type `/sc:closeout` (source:15). What the coordinator tells the person is unstated, and per INV-003(c), a number may not even exist without a grant row.

**INV-011: ACCEPT. Medium.** lp:74 allows `none`. plan:35 "replaces the saved number" leaves open whether `none` replaces a saved number, which would leave pull request A unchecked. The person keeps their own route. Fix with one clause in the C-008 ruling.

**INV-012: ACCEPT. Medium.** plan:37 never covers "any push, merge or pull request". `result` is the launch run's last step (lp:69), and lp:24 covers only a stage "a person tells you" to begin, so pull request B has no producer on route. The pinned rules stay right if B appears. Joins the INV-001 owner question.

**INV-014: ACCEPT. Medium.** twc:3804 says "the only typing is the two closed continuation bullets", but the test checks only the literal `terminal send`, while plan:37 types through "the same send". The owner approved the route (source:112). Fix: rename the planned `..._types_nothing_...` test (plan:126) and extend the existing test to cover this third path.

**INV-015: QUALIFY. Medium.** The plan already answers the gate in source:105: Tasks 1, 6 and 7 are "a rule plus its tests", so "reclassify Complex" does not apply. Only the recorded estimate is missing. Read literally, this would be Missing; I use the substance reading.

**C-008:** still Blocking (Decision), now resting on INV-002 (zero notices on the normal grant-row path). The no-grant-row repeat case is secondary. Both happen only after A5 or off route. INV-001 belongs to C-008's owner question and is not a finding of its own.

Blocking list: C-001, C-003, C-004 (Lessons/order and notice pin), C-008 (SPEC D1.1, premise INV-002), INV-004 (SPEC D4 step 1, then PLAN Task 1 Cleanup and Task 7), INV-005 (PLAN Task 6 not_done and Task 7).
