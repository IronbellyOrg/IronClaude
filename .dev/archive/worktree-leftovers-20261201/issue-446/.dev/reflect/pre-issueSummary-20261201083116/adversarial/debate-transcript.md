# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (plus Round 2.5 invariant probe); Round 3 skipped: depth=standard
- Convergence achieved: 100% (15 of 15 diff points)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 3 (Mode A, no --agents given: each advocate runs on the orchestrator's default model)
- Transport note: the SendMessage tool was blocked by the session's launch-level guard, so each Round 2 rebuttal ran as a fresh local advocate agent that read the Round 1 transcript (and earlier rebuttals) from this file, in input order V1, V2, V3.

## Round 1: Advocate Statements

### Variant 1 Advocate (reviewer-1 card, sonnet:analyzer)

**Position**
Variant 1 is accurate in everything it reports and is the only card that warns Task 5's executor not to just shift citations by one. But it missed two real defects, the broken "last bullet" pointer and the untested behaviours, so its PASS verdict does not hold. The advocate concedes the PASS verdict: the merged card should say FAIL.

**Steelman of Variant 2**
The issue asks for "a contract test for those requirements" (source.md:11). "Those requirements" include re-checking after each wait, continuing once the lock is gone, not lengthening the wait for long hooks, and adding no environment changes to Orca calls. The plan pins only five phrases (plan:37, :50), and the checker only looks for the listed phrases (test:897-898). So deleting those four instructions would leave every planned test passing. Variant 2 also correctly finds that INF-008 cites source.md:19 when the WC-5 row is on :20 (reflection-card.md:22 against source.md:20).

**Steelman of Variant 3**
The same gap as Variant 2, plus a defect only Variant 3 found. The local-commit sub-bullet says the pins "stay within the refs the last bullet of this rule allows" (WORKER-CONTRACT.md:43). Today that last bullet is :46. Task 1 adds the new sub-bullet "directly after" it (plan:28), so the pointer would now aim at the lock bullet, which allows no refs. Task 1's own acceptance criteria forbid changing the existing sub-bullets (plan:38), so the executor cannot repair it.

**Key strengths claimed**
1. Found the two wordings for the age phrase: plan:31 vs plan:37.
2. Explains plan:52 correctly: the existing removal test strips all phrases at once (test:1279-1280), while `_check_rule` checks each phrase separately (test:897-898).
3. Only card to say citations are already stale before any edit: WC-5 cited `:59` but at :61; lock sentence cited `:45` but at :46 (tech-ref:713).
4. Its "no defect" checks are true (heading on :42, `RULE_PHRASES["WC-9"]` at test:124, `_contract` :887, `_patched_copy` :1207, WC-10 at :47).

**Weaknesses identified in Variant 2**
1. Labels the finding "Drift / MEDIUM" and also "Blocking (Missing)" (variant-2:10): inconsistent grade.
2. Missed the :43 pointer defect and the age-phrase mismatch.
3. Coverage-matrix note concerns the reflect artifact, not the plan.
4. Ran no commands (variant-2:23).

**Weaknesses identified in Variant 3**
1. Note 6 is only partly right: tech-ref :712 `:46` does cite WC-10, but plan:84 already limits Task 5 to WC-9; also WC-10 is now at :47, so that citation is stale too.
2. "All 8 inferred requirements map to a task" (variant-3:30) overlooks the INF-008 off-by-one.
3. Note 8 needs no action.

**Concessions**
- C-002 is real; "Task 2 needs no new test code" (variant-1:19) is mechanically true but does not cover source.md:11.
- C-005 is real (WORKER-CONTRACT.md:43, :46; plan:28, :38).
- Variant 1's verdict should be FAIL.

**Shared assumptions**
- A-001: QUALIFY. Phrase pins are the repo's form of contract test for wording-only rules (test:124, :891-902) and the spec keeps the rule wording-only (source.md:32); adding the missing phrases closes C-002 to the repo's standard, but proves wording only.
- A-002: QUALIFY. Prose (plan:30-32) binds what the executor writes, but not the separate test requirement in source.md:11, because QA checks acceptance criteria (plan:37).

**Per-point positions**

| Point | Superior | Merged grade |
|---|---|---|
| S-001 | V3 | – |
| S-002 | V3 | – |
| C-001 | V2=V3 | FAIL |
| C-002 | V3 | Blocking-Missing |
| C-003 | V1=V3 | Medium |
| C-004 | V1=V3 | Note |
| C-005 | V3 | Blocking-Decision |
| C-006 | V1=V3 | Note |
| C-007 | V3 | Note |
| C-008 | V1=V3 | Drop |
| C-009 | V2 | Note (reflect artifact, not plan) |
| X-001 | V2=V3 | – |
| X-002 | V3 | – |
| A-001 | QUALIFY | – |
| A-002 | QUALIFY | – |

**Verdict defended:** FAIL (two blocking defects: :43 pointer, untested behaviours from source.md:11).

### Variant 2 Advocate (reviewer-2 card, haiku:qa)

**Position**
Variant 2 is right that the plan fails and right about the most important gap: source.md:11 asks for a contract test covering re-check after each wait, continue once gone, no raised bound for long hooks, no Orca environment changes; the plan pins none. Variant 2 missed a real blocker that Variant 3 found and its grade label is muddled. Merged card should take Variant 3's grading plus Variant 2's coverage-matrix note.

**Steelman of Variant 1**
The plan is small and mostly correct. Task 2 needs no new test code (test:1276-1283). The heading stays on the line `_check_rule` requires (:899-902, contract :42). Variant 1 alone noticed Task 5 citations are already stale (`:59` vs :61, `:45` vs :46; tech-ref:713), so "shift by +1" would be wrong.

**Steelman of Variant 3**
Most thorough card, grades every finding. Finding 1 is correct and unique: contract :43 "last bullet of this rule"; Task 1 adds a bullet after :46 (plan:28); plan:38 freezes existing sub-bullets so :43 cannot be repaired.

**Key strengths claimed**
1. Coverage gap is real and blocking: plan:30, :32 require the behaviours; plan:37, :47, :50 do not pin them; checker is a plain substring search (test:897-898).
2. Only card that audits the coverage matrix: INF-008 cites source.md:19, text is at :20; rows omit source.md:19 and :26 rules.
3. No-defect checks hold (plan:47 vs test:901; plan:21).

**Weaknesses identified in Variant 1**
1. Misses C-002; lists "Task 2 needs no new test code" as no-defect.
2. Misses C-005.
3. PASS cannot stand.

**Weaknesses identified in Variant 3**
1. Medium for C-003 is too high: plan:37 gives the exact phrase and per-task QA checks acceptance criteria; Note is enough.
2. Fix for C-002 says "ideally" for the no-raise phrase; spec makes all required.
3. Finding 6 is self-correcting: plan:84 says "Do not renumber citations for unrelated rules".

**Concessions**
- C-005 is true; Variant 2 missed a Blocking finding.
- Label "Drift, labelled MEDIUM, graded Blocking (Missing)" mixes scales; merged card should say "Blocking (Missing)".
- Missed C-003, C-004, C-006, each real.
- Wrote source.md:27-32 but only :27 and :32 carry the named requirements.

**Shared assumptions**
- A-001: QUALIFY. Adequate only if every required clause is pinned; `_check_rule` searches the whole file (:897) so it proves words exist, not that they sit inside WC-9.
- A-002: QUALIFY. Prose binds wording, not the spec's explicit test demand; C-002 is blocking because source.md:11 demands a test.

**Per-point positions**

| Point | Superior | Merged grade |
|---|---|---|
| S-001 | V3 | — |
| S-002 | V3 | — |
| C-001 | V2=V3 | FAIL |
| C-002 | V2=V3 | Blocking-Missing |
| C-003 | V1 | Note |
| C-004 | V3 | Note |
| C-005 | V3 | Blocking-Decision |
| C-006 | V1+V3 | Note |
| C-007 | V3 | Note |
| C-008 | V3 | Note |
| C-009 | V2 | Note |
| X-001 | V2=V3 | Blocking-Missing |
| X-002 | V3 | Blocking-Decision |
| A-001 | QUALIFY | — |
| A-002 | V2=V3, qualified | — |

**Verdict defended:** FAIL (unpinned wait behaviours; :43 pointer re-targeted with repair forbidden by plan:38).

### Variant 3 Advocate (reviewer-3 card, opus:refactorer)

**Position**
Variant 3's FAIL is correct; both blocking findings hold against the files. Variant 2 independently found the same coverage gap. Variant 1's PASS misses both.

**Steelman of Variant 1**
The plan is small and normative, already tells the executor to re-read the edited contract (plan:84, :87). V1 alone caught that Task 5's citations are already wrong (`:59` vs :61, `:45` vs :46; tech-ref:713).

**Steelman of Variant 2**
States the coverage gap most completely, naming all four unpinned behaviours, tying them to source.md:11 and the substring checker (test:896-898); also noticed the matrix omissions.

**Key strengths claimed**
1. C-005/X-002 confirmed: contract :43 vs :46, plan:28, plan:38; phrase "last bullet of this rule" found only at :43 outside `.dev/`. Fix needs a choice (reorder, or amend :43 and criteria): Blocking (Decision).
2. C-002 with a concrete fix target (plan:37, :47, :50).
3. C-004/U-003: per-phrase mutation pattern at test:1227-1256 vs all-at-once test:1276-1283.
4. U-005: `_check_rule` searches the whole file (test:897-898); "inside WC-9" enforced only by Task 3, for one phrase.
5. U-004: tech-ref:712 `:46` cites WC-10, yet plan:84 lists it.
6. Only card that grades every finding.

**Weaknesses identified in Variant 1**
1. "Task 2 needs no new test code" hides the missing pins.
2. Checked :46 but not the :43 reference.
3. PASS rests on A-002, which does not close the test gap.

**Weaknesses identified in Variant 2**
1. Muddled grading (V2:10).
2. Misses C-005.
3. Misses C-003, C-006.
4. Matrix note is about the audit's matrix, not the plan.

**Concessions**
- V2's fix for C-002 is more complete: V3 said "ideally" for no-raise and omitted the Orca environment ban; merged fix should pin all four.
- V1's U-002 is concrete and should go into the merged card.
- Second fix option for C-005 also requires amending plan:38; reordering is cleaner.
- C-008 is trivial.
- Medium for C-003 is arguable; acceptance criteria decide and QA would catch it.

**Shared assumptions**
- A-001: QUALIFY. Established form for normative rules, adequate only if every required clause is pinned and scoped to WC-9 (test:897).
- A-002: QUALIFY. Prose binds the executor but does not answer the test requirement of source.md:11.

**Per-point positions**

| Point | Superior | Merged grade |
|---|---|---|
| S-001 | V3 | — |
| S-002 | V3 | — |
| C-001 | V2=V3 | FAIL |
| C-002 | V2=V3 | Blocking-Missing |
| C-003 | V3 (found by V1 too) | Medium |
| C-004 | V3 | Note |
| C-005 | V3 | Blocking-Decision |
| C-006 | V1=V3 | Note |
| C-007 | V3 | Note |
| C-008 | V3 | Drop |
| C-009 | V2 | Note (audit matrix, not plan) |
| X-001 | V2=V3 | — |
| X-002 | V3 | — |
| A-001 | QUALIFY | — |
| A-002 | V2=V3 | — |

**Verdict defended:** FAIL.

### Round 1 omission check
All three advocates answered A-001 and A-002 (all QUALIFY). No [OMISSION] flags.

### Round 1 open disagreements (carried into Round 2)
- C-003 grade: Medium (Adv 1, Adv 3 tentatively) vs Note (Adv 2; Adv 3 conceded "arguable").
- C-008 grade: Drop (Adv 1, Adv 3) vs Note (Adv 2).
- C-002 fix scope: pin all four behaviours (Adv 2, Adv 3 conceded) — whether pins must also be scoped to the WC-9 section (Adv 2, Adv 3 under A-001) or whole-file pins suffice (Adv 1).
- C-005 fix route: reorder bullets (Adv 3) vs amend :43 plus plan:38.
- C-009: whether a finding about the reflect coverage matrix belongs in a plan review card at all.

## Round 2: Rebuttals

### Variant 1 Rebuttal

**Response to criticisms**
- C-002 missed: conceded (variant-1:19 passes over the gap).
- C-005 missed: conceded; the card checked the :46 anchor (variant-1:17) but never read :43.
- "Task 2 needs no new test code": partly defended. True for the five planned phrases (test:1047-1049, :1276-1283); Variant 3 lists the same item as no-defect. The fault was omitting the missing pins.
- PASS rests on A-002: conceded. QA checks acceptance criteria (plan:37); source.md:11 makes the test a separate requirement. Verdict should be FAIL.

**Updated assessment**: Variant 2 has the most complete statement of C-002; its INF-008 claim checks out (quote at source.md:20, reflection-card.md:22 cites :19); grade label mixes scales. Variant 3 is the best card overall.

**Open disagreements**
- C-003: Note (moves off Round 1 "Medium"). plan:37 matches source.md:11 exactly; copying plan:31 fails Task 1's own acceptance check and QA catches it.
- C-008: Drop.
- C-002 scope: pin all four behaviours with full clause wording. Whole-file pins suffice only if the phrase is unique: "Orca calls" already appears at WORKER-CONTRACT.md:5 (orchestrator re-checked: Grep hit at :5), so pin the longer clause. Scoping all pins to WC-9 (as test:1230-1256 does) is better but only a Note.
- C-005: Blocking-Decision; recommend reordering ("after" -> "before" in plan:28) so the private-index bullet stays last and :43 stays true.
- C-009: move to a note on the audit artifact; does not affect the plan verdict.

**New evidence**
1. Task 1 removes a sentence from the private-index sub-bullet (plan:28, contract :46), yet plan:38 lists "the private-index refs" sub-bullet as unchanged: plan:38 contradicts Task 1 and needs a carve-out under either route (new Note).
2. "Orca calls" at WORKER-CONTRACT.md:5 would mask a deleted short-form pin in a whole-file search.
3. Tech-ref :712 cites WC-10 at `:46` but WC-10 is at :47: stale before any edit (supports C-006).

**Final table**: S-001 V3 Drop; S-002 V3 Drop; C-001 V2=V3 FAIL; C-002 V2+V3 Blocking-Missing; C-003 V1=V3 Note; C-004 V3 Note; C-005 V3 Blocking-Decision (reorder recommended); C-006 V1+V3 Note; C-007 V3 Note; C-008 V3 Drop; C-009 V2 Note (audit artifact); X-001 V2=V3 Blocking-Missing; X-002 V3 Blocking-Decision; A-001 QUALIFY (Note: pins prove wording, use full clauses); A-002 V2=V3 (rejected as a defence of PASS).

**Verdict defended:** FAIL.

### Variant 2 Rebuttal

**Response to criticisms**
- Muddled grade label (variant-2:10): conceded; merged card should say only Blocking (Missing).
- Missed C-005: conceded (contract :43 vs :46; plan:28).
- Missed C-003, C-004, C-006: conceded; all real (plan:31 vs :37; plan:52 vs test:1276-1283; tech-ref :712-713).
- Coverage-matrix note is about the reflect artifact: conceded. INF-008 slip is real (reflection-card.md:22 cites source.md:19; WC-5 text at :20) but does not change the plan verdict.
- source.md:27-32 citation: conceded; only :27 and :32 carry the named requirements.

**Updated assessment**: Variant 1 is accurate where it speaks; its Round 2 evidence holds (plan:38 lists the private-index sub-bullet as unchanged while Task 1 removes a sentence from it; "Orca calls" at contract :5). Variant 3 is the best card overall; weaker than Variant 2 only on C-002's fix ("ideally", omits the Orca environment ban).

**Open disagreements**
- C-003: Note.
- C-008: Drop (moves to majority).
- C-002: pin all four behaviours with full clause wording; WC-9 scoping (as test:1241-1253 does) is a Note. Short pins can be satisfied outside WC-9: "Orca calls" at :5 and "is a hint" at :149.
- C-005: Blocking-Decision; recommend reordering ("after" -> "before" in plan:28).
- C-009: move to an audit note.
- plan:38 contradiction: Medium. QA checks acceptance criteria (plan:37-38); followed literally, Task 1 cannot pass its own check, which could halt the run. Fix in the same plan edit as C-005.

**New evidence**
1. "is a hint" already appears at WORKER-CONTRACT.md:149 ("The row is a hint from a file"); a short pin for the age-is-a-hint caveat (source.md:26) would pass even if WC-9 lost it.
2. None of "checks again", "as soon as", "long hooks", "environment change" appears in the contract today; safe as pins.

**Final table**: S-001 V3 Drop; S-002 V3 Drop; C-001 V2=V3 FAIL; C-002 V2+V3 Blocking-Missing; C-003 V1=V3 Note; C-004 V3 Note; C-005 V3 Blocking-Decision (reorder recommended); C-006 V1+V3 Note; C-007 V3 Note; C-008 V3 Drop; C-009 V2 Note (audit artifact, not plan); X-001 V2=V3 Blocking-Missing; X-002 V3 Blocking-Decision; A-001 QUALIFY (Note: full unique clauses, WC-9 scope preferred); A-002 V2=V3 (dropped as a defence of PASS). New row: plan:38 contradiction (found by V1) — Medium.

**Verdict defended:** FAIL.

### Variant 3 Rebuttal

**Response to criticisms**
- C-003 at Medium: conceded, now Note (plan:37 matches source.md:11 word for word; Task 1's own check catches a copy of plan:31).
- C-002 "ideally": conceded; the merged fix pins all four behaviours.
- Note 6: partly conceded; tech-ref:712 `:46` points at WC-10, but plan:84 says "Do not renumber citations for unrelated rules"; folds into C-006 as a Note.
- "All 8 inferred requirements map to a task" (variant-3:30): conceded; mapping checked, citations not; INF-008 off-by-one missed.
- Second C-005 fix option also needs plan:38 amended: conceded; another reason to prefer reordering.

**Updated assessment**: Variant 1 is the only card to catch the already-stale citations (U-002), and its plan:38 find is the best new evidence this round. Variant 2 has the most complete C-002 statement and fix. Variant 3 remains the best card on finding and grading.

**Open disagreements**
- C-003: Note. C-008: Drop.
- C-002: pin all four behaviours with full, unique clauses. "Orca calls" (contract :5) and "is a hint" (:149) are not safe short pins (re-checked by grep); "checks again", "as soon as", "long hooks", "environment change" do not occur in the contract today. WC-9 scoping (test:1227-1256 pattern) is a Note.
- C-005: Blocking-Decision; recommend "directly after" -> "before" at plan:28; the :43 rewording route also needs plan:38 changed.
- C-009: Note on the reflect audit artifact, not the plan.
- plan:38 contradiction: Medium (accepts Variant 2's grade); fix in the same plan edit as C-005.

**New evidence**
1. plan:28 itself calls the private-index sub-bullet "the last sub-bullet", confirming it is last today and that inserting "directly after" it changes which bullet is last (supports C-005 / X-002).
2. Grep re-verification of the phrase-uniqueness facts above.

**Final table**: S-001 V3 Drop; S-002 V3 Drop; C-001 V2=V3 FAIL; C-002 V2+V3 Blocking-Missing; C-003 V1=V3 Note; C-004 V3 Note; C-005 V3 Blocking-Decision (reorder recommended); C-006 V1+V3 Note; C-007 V3 Note; C-008 V3 Drop; C-009 V2 Note (audit artifact); X-001 V2=V3 Blocking-Missing; X-002 V3 Blocking-Decision; A-001 QUALIFY (Note); A-002 V2=V3 (Drop as a defence of PASS); plan:38 contradiction V1 Medium.

**Verdict defended:** FAIL.

### Post-Round-2 convergence check (orchestrator)
- All 15 diff points (S-001..S-002, C-001..C-009, X-001..X-002, A-001..A-002) carry the same superior-variant call and the same merged grade from all three advocates after Round 2. Agreed: 15 of 15.
- New point raised in Round 2 (not in the diff-analysis denominator): N-001 plan:38 contradiction. Advocate 1 graded it Note; Advocates 2 and 3 graded it Medium. Majority (2/3) = Medium; agreed by majority.
- Taxonomy coverage: L1 (S-001, S-002), L2 (C-004, C-006..C-009), L3 (C-001..C-003, C-005, X-001, X-002, A-001, A-002) all addressed. No forced round needed.
- Provisional convergence: 15/15 = 1.00, subject to the Round 2.5 invariant probe gate.

## Round 2.5: Invariant Probe

See invariant-probe.md. 10 findings: 6 ADDRESSED, 4 UNADDRESSED (0 HIGH, 3 MEDIUM: INV-001, INV-002, INV-003; 1 LOW: INV-006). No HIGH + UNADDRESSED items, so the gate does not block convergence. WARNING logged for INV-001, INV-002, INV-003: the stated fixes for C-005 and C-002 are not sufficient alone (C-005 needs a plan:38 criterion that the private-index sub-bullet stays last; C-002 needs the counts at plan:47 and :50 changed and the new clauses quoted verbatim in plan:30-32 as well as plan:37). These are carried into the refactor plan.

## Scoring Matrix

Winner = variant whose position on the point was judged superior by the advocates after Round 2. Merged grade = grade the merged card carries.

| Diff Point | Level | Winner | Confidence | Merged grade | Evidence Summary |
|------------|-------|--------|------------|--------------|-----------------|
| S-001 | L1 | Variant 3 | 95% | Drop (layout) | All three advocates prefer V3's single graded findings list; V1 and V2 advocates conceded |
| S-002 | L1 | Variant 3 | 95% | Drop (layout) | Verdict with counts per grade; unanimous |
| C-001 | L3 | Variant 2 = Variant 3 | 100% | Verdict FAIL | V1 advocate explicitly conceded PASS in Round 1 and Round 2 |
| C-002 | L3 | Variant 2 (scope) + Variant 3 (target lines) | 100% | Blocking (Missing) | source.md:11 demands a test; plan:37, :47, :50 pin none of the four behaviours; checker is substring-only (test:897-898); V1 conceded |
| C-003 | L1->L3 | Variant 1 = Variant 3 (finding), Variant 1 (grade) | 90% | Note | All three moved to Note in Round 2: plan:37 matches source.md:11 and Task 1's own check catches a copy of plan:31 |
| C-004 | L2 | Variant 3 | 95% | Note | test:1276-1283 strips all phrases at once; per-phrase pattern at test:1227-1256 |
| C-005 | L3 | Variant 3 | 100% | Blocking (Decision) | contract :43 pointer vs :46 last bullet; plan:28 inserts after; plan:38 forbids repair; V1 and V2 conceded |
| C-006 | L2 | Variant 1 + Variant 3 | 95% | Note | `:59` vs :61, `:45` vs :46 already stale (V1); `:46` on tech-ref:712 is WC-10 (V3); plan:84 bars renumbering unrelated rules |
| C-007 | L2 | Variant 3 | 90% | Note | `_check_rule` whole-file (test:897); Task 3 scopes one phrase; companion lacks a put-back location |
| C-008 | L2 | Variant 3 (raised) | 90% | Drop | Task 3 depending on Task 2 costs nothing; unanimous Drop after Round 2 |
| C-009 | L2 | Variant 2 | 90% | Note (audit artifact, not plan) | reflection-card.md:22 cites source.md:19 for text at :20; does not affect plan verdict |
| X-001 | L3 | Variant 2 = Variant 3 | 100% | Blocking (Missing) (same as C-002) | Resolved against V1 by V1's own concession |
| X-002 | L3 | Variant 3 | 100% | Blocking (Decision) (same as C-005) | Resolved against V1's implied "Task 1 safe" |
| A-001 | L3 | QUALIFY (all) | 95% | Note | Phrase pins are the repo's contract-test form for normative text but prove wording only; use full unique clauses ("Orca calls" at contract :5, "is a hint" at :149 already occur); WC-9 scoping preferred |
| A-002 | L3 | Variant 2 = Variant 3 | 100% | Drop as a defence of PASS | Prose (plan:30-32) binds wording but not the test demand of source.md:11; QA checks acceptance criteria |
| N-001 (new, Round 2) | L3 | Variant 1 (raised) | 70% | Medium | plan:38 lists the private-index sub-bullet as unchanged while plan:28 removes a sentence from it; Adv 2 and 3 Medium, Adv 1 Note (majority) |

## Convergence Assessment
- Points resolved: 15 of 15 (diff-analysis denominator S + C + X + A). N-001 raised in Round 2 is outside the denominator and agreed by 2/3 majority.
- Alignment: 100%
- Threshold: 80%
- Taxonomy gate: L1, L2, L3 all covered
- Invariant gate: 0 HIGH + UNADDRESSED; 3 MEDIUM warnings (INV-001, INV-002, INV-003)
- Status: CONVERGED
- Unresolved points: none
