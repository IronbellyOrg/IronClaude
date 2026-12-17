# Merge Execution Log

## Metadata

- Base: Variant 3 (reviewer-3 card, opus:refactorer) = variant-3-original.md
- Executor: merge-executor agent
- Changes applied: 12 of 12
- Status: complete
- Timestamp: 2026-12-01
- Output: merged-cards.md (this directory)
- Ground truth re-read for this merge: plan, source.md, contract (lines 1-65), test (lines 120-127, 884-903, 1046-1050, 1205-1284), tech-ref (lines 290-330, 710-714), reflection-card.md, Makefile (sync-dev target), sc-git-protocol refs/safety.md (lines 30-33)

Citation keys are those of refactor-plan.md: `plan`, `source.md`, `contract`, `test`, `tech-ref`. The card also defines `reflection-card.md`.

## Changes Applied

### Change 1: Header, grade legend and verdict line

- Status: Applied
- Source: Base :1-6; caller's output rules; debate-transcript.md Scoring Matrix
- Target: Base header (replaced)
- Before: persona and model lines, title "Reviewer 3 card", `Verdict: FAIL (2 blocking, 1 medium, 5 notes)` with the base's own grades (C-003 Medium, eight findings).
- After: title "Merged review card (pre-execution audit, issue 446 plan)", one line naming the three source cards, citation keys with full repo paths, grade legend (Blocking (Decision / Missing / Safety), Medium, Note), `Verdict: FAIL (2 blocking, 1 medium, 5 notes)` and one sentence naming B1 and B2. The verdict string is unchanged, but its counts now come from the merged findings (C-003 moved to Note, C-008 dropped, N-001 added as Medium).
- Provenance tag: `Base (original, modified) ... merged per Change #1`
- Validation: structural integrity PASS (single H1); references PASS (B1, B2 exist); contradictions none.

### Change 2: B1 = C-005 / X-002, fix strengthened

- Status: Applied
- Source: Base finding 1; invariant probe INV-001, INV-004; Round 2 reorder consensus
- Target: Base finding 1 (fix sentence replaced)
- Before: "Fix: put the lock sub-bullet before the private-index sub-bullet, or allow line 43 to name the private-index bullet directly."
- After: recommended route (plan:28 "directly after" to "directly before", plus a plan:38 criterion that the private-index sub-bullet stays last, plus the M1 carve-out); alternative route (reword contract:43) also amends plan:38; choosing the route is the decision. Evidence kept: plan:28, contract:43, contract:46, plan:38, phrase unique outside `.dev/`.
- Provenance tag: `Base (original, modified) ... merged per Change #2`
- Validation: structural integrity PASS; references PASS (M1 exists); contradictions none (agrees with M1). Citations verified: contract:43 carries "last bullet of this rule"; contract:46 is the private-index sub-bullet; Grep outside `.dev/` finds the phrase only in contract.

### Change 3: B2 = C-002 / X-001, merged statement

- Status: Applied
- Source: Base finding 2; Variant 2 :10; A-001 debate; invariant probe INV-002, INV-003
- Target: Base finding 2 (replaced)
- Before: two behaviours named; fix pinned two phrases "and ideally the no-raise phrase".
- After: all four behaviours from source.md:11 listed; evidence plan:30, :32, :37, :47, :50 and test:897-898; three-part fix (a) exact phrases in plan:37 quoted verbatim in plan:30-32, (b) plan:47 and plan:50 counts replaced by "every phrase listed in Task 1's acceptance criteria", (c) full unique clauses, with "Orca calls" at contract:5 and "is a hint" at contract:149.
- Provenance tag: `Base (original, modified) ... Variant 2 :10 ... merged per Change #3`
- Validation: structural integrity PASS; references PASS; contradictions none. Citations verified: contract:5 contains "Orca calls"; contract:149 contains "is a hint"; Grep finds no "checks again", "as soon as", "long hooks" or "environment change" in contract; test:897-898 is the phrase loop. Correction noted: Variant 2 cited the checker as test:896-902; the plan's test:897-898 is used (896 only unpacks the table).

### Change 4: M1 = N-001 (new)

- Status: Applied
- Source: debate-transcript.md, Variant 1 Rebuttal, New evidence 1; Medium by Advocates 2 and 3
- Target: new finding after B2 (inserted)
- Before: absent.
- After: M1 states plan:28 removes the last sentence of the private-index sub-bullet (contract:46) while plan:38 freezes that sub-bullet; fix: carve the sentence out of plan:38 in the same edit as B1.
- Provenance tag: `Variant 1 (Round 2 rebuttal, new evidence 1 ...), merged per Change #4`
- Validation: structural integrity PASS; references PASS (B1 exists); contradictions none. Citation verified: plan:38 lists "the private-index refs" among unchanged sub-bullets.

### Change 5: N1 = C-003, regraded Medium to Note

- Status: Applied
- Source: Base finding 3; Variant 1 :10
- Target: Base finding 3 (regraded)
- Before: "3. Medium. Two wordings for the age phrase ..."
- After: N1, Note, same evidence (plan:31, plan:37, plan:50), one sentence on why it is a Note, fix "use `age from its modification time` in plan:31 too", reviewer 1 credited as co-finder.
- Provenance tag: `Base (original, modified) ... merged per Change #5`
- Validation: structural integrity PASS; references PASS; contradictions none (consistent with B2 fix (a), which also quotes clauses verbatim in plan:30-32).

### Change 6: N2 = C-004, INV-008 detail added

- Status: Applied
- Source: Base note 4; Variant 1 :11; invariant probe INV-008
- Target: Base note 4 (sentence appended)
- Before: base note citing test:1277-1283 and :1227-1256.
- After: same note citing test:1276-1283 and test:1227-1256, plus the INV-008 sentence: removing the heading phrase alone already fails the check, so `test_rule_check_fails_when_rule_removed[WC-9]` passes whether or not the new pins exist; plan:52 is true of `_check_rule` (test:897-898) but no planned test demonstrates it.
- Provenance tag: `Base (original, modified) ... merged per Change #6`
- Validation: structural integrity PASS; references PASS; contradictions none.
- Citation corrections: (1) base cited test:1277-1283; the plan's test:1276-1283 is used (1276 is the parametrize decorator). (2) The plan cites test:899-902 for "removing the heading phrase alone already fails the check". When the heading phrase is removed, the first assertion that fails is the phrase loop at test:897-898; test:899-902 is the same-line check. The card cites test:897-902 to cover both.

### Change 7: N3 = C-006, base notes 6 and 7 merged with Variant 1's U-002

- Status: Applied
- Source: Base notes 6, 7; Variant 1 :12; Variant 1 Round 2 new evidence 3
- Target: Base notes 6 and 7 (replaced with one note)
- Before: note 6 (`:46` on tech-ref:712 cites WC-10) and note 7 (other stale numbers at tech-ref :292, :325, :712, :713).
- After: one note listing `:59` vs contract:61, `:45` vs contract:46 (both on tech-ref:713), `:46` on tech-ref:712 = WC-10 at contract:47 (not a WC-9 citation); re-read rule (plan:84, :87); tech-ref:292 and tech-ref:325 also cite WC-5 as `:59` and stay out of scope.
- Provenance tag: `Base (original, restructured) ... merged per Change #7`
- Validation: structural integrity PASS; references PASS; contradictions none.
- Citation correction: the plan's unverified wording "(tech-ref :292, :325)" was replaced, per the orchestrator's note, by "tech-ref:292 and tech-ref:325 also cite WC-5 as `:59`". Verified by Read: tech-ref:292 has "`:59` WC-5"; tech-ref:325 has "`--outcome failed` (`:59`)". Also verified: tech-ref:713 cites `:59` and `:45`; tech-ref:712 cites WC-10 as `:46`; contract:47 is WC-10; contract:61 is WC-5.

### Change 8: N4 = C-007, kept

- Status: Applied
- Source: Base note 5; invariant probe INV-009
- Target: Base note 5 (light edit)
- Before: base note 5 (plan:58, test:897, no put-back location).
- After: same note, split into short sentences, plus the clause "If it is put back outside WC-9, the companion fails for the wrong reason."
- Provenance tag: `Base (original, light edit) ... merged per Change #8`
- Validation: structural integrity PASS; references PASS; contradictions none.

### Change 9: N5 = A-001, phrase pins prove wording only (new)

- Status: Applied
- Source: Shared assumption A-001; invariant probe INV-007
- Target: new note after N4 (inserted)
- Before: absent.
- After: N5 citing test:124, test:891-902 and the uniqueness guard `body.count(phrase) == 1` at test:1243; not blocking.
- Provenance tag: `Shared assumption A-001 ... merged per Change #9`
- Validation: structural integrity PASS; references PASS; contradictions none (consistent with B2 fix (c)). Citation verified: test:1243 is `assert body.count(phrase) == 1`.

### Change 10: Drop base note 8 (C-008)

- Status: Applied
- Source: Base note 8
- Target: removed
- Before: "8. Note. Task 3 does not need to depend on Task 2 (plan:56); harmless."
- After: removed; an HTML comment records the removal.
- Provenance tag: `Base note 8 (C-008) removed ... per Change #10`
- Validation: structural integrity PASS; references PASS (no other text referred to note 8); contradictions none.

### Change 11: Section "Note on the audit itself" = C-009

- Status: Applied
- Source: Variant 2 :12-14, narrowed by debate
- Target: new H2 section after the findings, outside the count
- Before: absent from base.
- After: section stating it concerns the reflect coverage matrix, sits outside the count and does not affect the verdict; reflection-card.md:22 cites source.md:19 for text at source.md:20; rows omit source.md:19 and source.md:26, both covered by plan:21 and plan:31. The source.md:27-32 span from Variant 2 was dropped, as the debate agreed.
- Provenance tag: `Variant 2 :12-14, narrowed by debate ... merged per Change #11`
- Validation: structural integrity PASS; references PASS; contradictions none. Citations verified: reflection-card.md:22 is INF-008 citing source.md:19; source.md:20 is the WC-5 row; source.md:26 holds "Age is a hint, not proof a writer has crashed".

### Change 12: Checked list and caveats

- Status: Applied
- Source: Base :20-32; Variant 1 :14-22; Variant 2 :16-23
- Target: Base "Checked and found no defect" (merged) and the caveat (new H2 "Not checked / residuals")
- Before: ten base items and "No commands or tests were run."
- After: base items kept, with "Task 2 needs no new test code" qualified as "for the five planned phrases" and "All 8 inferred requirements map to a task" pointed at the audit note; added from Variant 1: heading phrase and `WC-9` share contract:42 (same-line rule test:899-902), `RULE_PHRASES["WC-9"]` at test:124, `_contract()` at test:887, `_patched_copy` at test:1207; added from Variant 2: the plan keeps the WC-9 git-write restrictions and the WC-5 mapping (plan:21). Residuals section holds the caveat and the INV-006 line (plan:71, plan:75; source.md:11).
- Provenance tag: `Base (original, modified) ... merged per Change #12` (two tags, one per section)
- Validation: structural integrity PASS; references PASS (audit-note section exists); contradictions none. Citations verified: Makefile:109 is the `sync-dev` target and the Makefile does not mention `core`; safety.md:32 is the `index-locked` refusal.

## Post-Merge Validation

### Structural Integrity

- Heading hierarchy: PASS. One H1 (title); H2 sections "Findings", "Note on the audit itself", "Checked and found no defect", "Not checked / residuals"; H3 only under "Findings" (B1, B2, M1, N1-N5). No level is skipped.
- Section ordering: PASS. Header, legend and verdict; Findings (B1, B2, M1, N1, N2, N3, N4, N5); Note on the audit itself; Checked and found no defect; Not checked / residuals. This is the order the caller required.
- Flow: PASS. Each finding states the defect, its evidence, then a one-line fix where the plan gives one (B1, B2, M1, N1). N2-N5 carry no fix because the plan gives none.

### Internal References

- Total: 6 (verdict sentence names B1 and B2; B1 names M1; M1 names B1; the checked list names B2; the checked list names the section "Note on the audit itself").
- Resolved: 6
- Broken: 0
- Verdict counts against findings by grade: Blocking 2 (B1 Decision, B2 Missing), Medium 1 (M1), Note 5 (N1-N5). Equal to `Verdict: FAIL (2 blocking, 1 medium, 5 notes)`. The audit note is outside the count, as planned. No recount difference.

### Contradiction Re-Scan

- New contradictions introduced: 0.
- B1 and M1: both fixes are one plan edit (B1 applies the M1 carve-out; M1 says "in the same plan edit as B1"). They agree.
- B2 (a) and N1: both ask for verbatim wording in plan:30-32 matching plan:37. They agree.
- B2 (c) and N5: both prefer full, unique clauses; N5 adds section scoping as a non-blocking improvement. They agree.
- Checked list "Task 2 needs no new test code for the five planned phrases" and B2: qualified with "B2 still needs more phrases". No conflict.
- Spot-checked citations (all match the files): contract:5, :43, :46, :47, :61, :149; test:124, :887, :897-898, :899-902, :1047-1049, :1207, :1243, :1276-1283; tech-ref:292, :325, :712, :713; plan:21, :28, :31, :37, :38, :47, :50, :52, :58, :84; source.md:11, :19, :20, :26; reflection-card.md:22; safety.md:32; Makefile:109.

## Summary

- Planned: 12
- Applied: 12
- Failed: 0
- Skipped: 0
- Citation corrections: 3 (test:899-902 widened to test:897-902 in N2; tech-ref :292 and :325 wording replaced with the verified "also cite WC-5 as `:59`" in N3; base test:1277-1283 replaced by the plan's test:1276-1283 in N2). Variant 2's checker span test:896-902 was not carried; the plan's test:897-898 is used.
- Post-merge validation: PASS
