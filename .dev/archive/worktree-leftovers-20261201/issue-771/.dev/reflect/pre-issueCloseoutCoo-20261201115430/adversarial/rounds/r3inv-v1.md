# Round 3 (invariants), Variant 1 (analyzer)

Abbreviations as in r25-faultfinder.md. Every quote was re-read on disk this round.

**INV-001: ACCEPT. Part of C-008's owner question, not its own finding.** ct:337 says `full-submit` "stays refused until the owner approves amendment A5". handoff.py:527 has `SUBMIT_AUTHORIZED = False`. lp:34 says "open no pull request", and lp:27 bans `/sc:pr-submit`. So `pull_request:` (lp:74) is `none` for every agent in scope. I withdraw my Round 2 Note (r2-v1:37): this is every case, not an edge case. The rule is inert today, not wrong. The owner rules whether D1 stays dormant until A5 or the spec names a source of the number before A5.

**INV-002: ACCEPT. C-008's Blocking grade now rests on this.** plan:35 orders only the save before the rename, not the notice. ct:353 runs `complete` with no idle or green condition, and ct:356 renames "Right after `complete`". If checks are not green, or the agent is not idle, at that wake, the notice is lost for good. Blocking (Decision). Change SPEC D1.1 (the notice trigger and a once-only mark), then PLAN Task 1 (Notice sub-bullet), Task 6 (a phrase) and Task 7 (a group).

**INV-003: ACCEPT, Medium.** Parts (a) to (d) are the fix for C-008, not a separate defect. (c) holds: the save happens "At completion", which runs "only under that issue's grant row" (ct:353). Every part goes into the SPEC D1.1 ruling.

**INV-004: ACCEPT, Blocking (Missing).** Steelman: "asks nothing until it is fixed" (plan:39) implies a later question. But the only trigger is "After a closeout whose issue item is `closed_now` or `already_closed`" (plan:39), and closeout does not run again on a closed issue. source:98 requires "after the person unpins it the next wake asks the delete question once". plan:130 keeps only the "no question" half. source:61 has no resume trigger, and plan:19 bars adding one. Change SPEC D4 step 1 (a pending mark and a wake-time re-check), then PLAN Task 1 (Cleanup), Task 6 (`cleanup`) and Task 7.

**INV-005: ACCEPT, Blocking (Missing).** plan:109 pins `idle-prompt probe`, which also occurs at plan:35 and plan:37. So deleting "and that its agent shows an idle, empty prompt on the idle-prompt probe; when either check fails it tells the person and sends nothing" leaves every pinned phrase in place. Spec item 3 (source:87) names "the worktree-exists and idle checks", and each needs a mutation that fails (source:83). This is the same class of defect as C-001. PLAN only: add both clauses to Task 6 `not_done`, plus a Task 7 mutation pair.

**INV-007: ACCEPT, Medium.** Once the mark is set (plan:36), a yes with no grant row runs nothing, and the person is not told why. source:98 ("stops before closeout") still holds, no data is lost, and the person can type `/sc:closeout`. Add one sentence in the SPEC ruling.

**INV-011: ACCEPT, Medium.** lp:74 allows `none`, and lp:24 writes a new result file for each stage a person starts. plan:35 does not say whether `none` replaces a saved number. Nothing named rests on it, because the two-pull-request case in source:98 has A merged first. Add one SPEC sentence: `none` never replaces a saved number.

**INV-012: ACCEPT, Medium, and it joins INV-001's question.** The instruction "never covers ... any push, merge or pull request" (plan:37). ct:279 ends the Full Submit go "when the pull request is merged". The result block (lp:69) belongs to the launch run. So pull request B has no stated producer. The phrases are pinned (plan:107), so no deliverable is absent.

**INV-014: QUALIFY, Medium, not Low.** twc:3804 says "the only typing is the two closed continuation bullets", but the test checks only the literal `terminal send` (twc:3808-3810). plan:22 avoids that literal, while the not-done send types to an agent started by `worker-start` (ct:342). The owner ruled for the send (source:50), so no decision changes. But the existing test's comment and the planned name `..._types_nothing_...` (plan:126) become false. PLAN Task 7: rename the test and extend the allowed-bullet check.

**INV-015: QUALIFY, Medium.** Steelman: source:105 names a step, and the literal Missing rule applies to named steps. But its condition, "if the wake check needs more than a rule plus its tests", is false on the plan's own content: Tasks 1 to 9 are a rule plus its tests. Making the step explicit changes no decision, deliverable or check. My reading is that it is a sizing step outside the deliverable.

**C-008:** Blocking (Decision). It rests first on INV-002 (zero notices on the grant-row path) and second on the no-grant-row repeat case. Both need a pull request number, which exists only after A5 or off-route (INV-001). ct:337 plans for A5, so the shipped text would break source:98 once A5 lands. INV-001, INV-003 and INV-012 belong to the same owner ruling on SPEC D1.1, which is needed before Task 1.

Blocking list: C-001, C-003, C-004 (the Lessons check and order, and the notice pin), C-008 (SPEC D1.1 owner ruling, premise INV-002, with INV-001 folded in), INV-004 (SPEC D4 step 1, then PLAN Tasks 1, 6 and 7), INV-005 (PLAN Tasks 6 and 7).
