# Round 3 (invariants), Variant 2 (reviewer 2, qa)

Abbreviations as in r25-faultfinder.md; prs = sc-pr-submit-protocol/SKILL.md. Every quote was re-read on disk this round.

**INV-001: ACCEPT the fact; it is part of C-008's owner question, not its own finding.** On disk: `full-submit` is refused "until the owner approves amendment A5" (ct:337), `SUBMIT_AUTHORIZED = False` (handoff.py:527), level full has "open no pull request" (lp:34), and level worktree has "Do not run ... `/sc:pr-submit`" (lp:27). A person-typed run (ct:279) comes after the result step, which is the "Last step" (lp:69). I withdraw my Round 2 Note: today every run in scope has no number. Taken alone, D1 just never fires and nothing unsafe happens. But answer 1 (source:111) assumes that a pull request exists, so the owner must say whether D1 waits for A5 or names a producer for the number.

**INV-002: ACCEPT; now C-008's main premise.** The notice keys on `result.md` (plan:35), and the rename comes "Right after `complete`" (ct:356). plan:35 orders only the save before the rename, not the notice. So the trigger holds at one wake at most, and only if the checks are green and the agent is idle then. A CI wait can time out (prs:237: "has run longer than 600s"). With a grant row that gives zero notices; without one it gives a notice at every wake. Both break source:98 "one notice". Blocking (Decision). SPEC D1.1 must name the trigger state and a once-mark; then PLAN Task 1 (Notice), Task 6 (notice phrase) and Task 7 (walkthrough) change.

**INV-003: ACCEPT, Medium.** It is the checklist for the C-008 fix. On (c): "At completion" (plan:35) runs "only under that issue's grant row" (ct:353), so with no grant row nothing is saved.

**INV-004: ACCEPT, Blocking (Missing); its own finding.** The only trigger is "After a closeout ..." (plan:39), and source:61 has no re-check. But source:98 requires that "after the person unpins it the next wake asks the delete question once", and plan:130 keeps only the first half of that case. My Round 2 rule for the notice half of C-004 (Task 7 promises "one assertion group per case of section 6") applies the same way here. The spec already states the behaviour, so no owner decision is needed. SPEC D4 step 1 must add a wake-time re-check with a run-note "cleanup pending" mark; then PLAN Tasks 1, 6 (`cleanup`) and 7 change.

**INV-005: ACCEPT, Blocking (Missing).** `idle-prompt probe` survives the clause deletion, because it also appears at plan:35 and later in plan:37. No phrase holds "sends nothing". source:87 requires "the worktree-exists and idle checks", each with a deletion that "must fail" (source:83). This is the same class as C-001. PLAN only: Task 6 `not_done` adds `its agent shows an idle, empty prompt on the idle-prompt probe; when either check fails it tells the person and sends nothing`, and Task 7's "missing worktree or busy agent" group names it.

**INV-007: QUALIFY, Medium.** The mark set at plan:36 means a yes that arrives with no grant row is never asked for again. source:98 asks only that the run "stops before closeout", and it does. Nothing is lost, the person can type `/sc:closeout` themselves, and no named check rests on it.

**INV-011: ACCEPT, Medium.** lp:74 allows `none`, and lp:24 writes a new result for each stage. plan:35 does not say whether `none` replaces a saved number. This matters only after A5. Fix: "a `none` line never replaces a saved number".

**INV-012: ACCEPT, Medium; part of C-008's owner question.** D3 "never covers ... any push, merge or pull request" (plan:37), and the Full Submit go ends when the pull request "is merged or closed" (ct:279). So pull request B, and any result after D3, has no producer unless a person acts. The rule text holds; the walkthrough premise has nothing to produce it.

**INV-014: QUALIFY, Medium (guard) plus Note (name).** twc:3804 says "the only typing is the two closed continuation bullets", but twc:3810 checks only the literal. plan:22 bans `terminal send` from the new text, which dodges the guard instead of amending it for the send the owner allowed. PLAN Task 7 should update that check and rename `..._types_nothing_...` (plan:126).

**INV-015: QUALIFY, Medium kept.** Steelman: source:105 names a step. But plan:19 takes rules from "sections 3 to 6", and source:105 is in section 7. The plan also builds the wake check as a rule plus tests (Tasks 1, 6, 7), so the reclassify condition is false and the missing step changes no outcome.

**C-008 premise:** INV-002 (zero notices on the normal grant-row path) is primary. The no-grant-row repeat case is a second instance of the same missing trigger state and once-mark. INV-001 and INV-012 sit inside its owner question.

Blocking list: C-001, C-003, C-004 (Lessons check and order; notice pin), C-008 (SPEC D1.1, owner ruling, premise INV-002, INV-001 in the question), INV-004 (SPEC D4 step 1, then PLAN Tasks 1, 6, 7), INV-005 (PLAN Tasks 6, 7).
