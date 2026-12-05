# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (Round 1 parallel, Round 2 sequential), plus Round 2.5 invariant probe (see invariant-probe.md); Round 3 skipped: depth=standard
- Convergence achieved: 100%
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (Variant 1 advocate with persona analyzer, Variant 2 advocate with persona qa; both on the session's default model, no override)
- Agent failures: none. Round 2 used fresh advocate agents, each given the Round 1 transcript, because this session's launch-level guard blocks SendMessage to a running agent.
- Shared-assumption omissions: none (both advocates answered A-001 and A-002 in both rounds)

## Round 1: Advocate Statements

### Variant 1 Advocate (default model, persona analyzer)

**Position**: Variant 1 is the stronger review. It found the only defect that stops the plan's own acceptance run (B1), agrees with Variant 2 on the two shared defects, and alone found three real wording risks. Variant 2 rightly catches two spec steps the plan leaves out, which Variant 1 missed; the paper run is overgraded.

**Steelman of Variant 2**: It reads the spec as a list of deliverables. The full regression run is gone: SPEC:366 "Run the 15-file group ... before committing"; the plan copies the four-file block of SPEC:360-363 and drops that sentence (PLAN:68, :100). The paper run kept by SPEC:17 has no task. The vocabulary defect is inherited from SPEC:325. Its verdict that section 0 is not fully covered is fair.

**Key strengths claimed**:
1. B1: Task 3 (PLAN:63) adds `2026-12-04 (O9): ...` among O1-O8 (CONTRACT:309-316); `_check_standing_orders` asserts `len(bullets) == len(STANDING_ORDERS)` ("eight order bullets") and zips `strict=True` (TESTS:4583-4588); no task adds an O9 row; Task 3's own pytest (PLAN:68) cannot pass. Variant 2 never read TESTS:4485-4618.
2. B2 and B3 proved from code and SPEC:13 (section 0 supersedes only the consent tests).
3. M2: CONTRACT:446 has two consent clauses; Task 3 adds the exception to the first only.
4. M3: the real close command is `orca terminal close` (CONTRACT:439); Task 1 requires "terminal close" in the block (PLAN:33); the string the test searches for is unnamed.
5. Positive checks verified (line numbers 5239, 5248, 5413, 5475; 4666-4679; no closeout edit).

**Weaknesses identified in Variant 2**:
1. Missed B1 (read only TESTS:4655-4689 and 5225-5394).
2. QA-1 overgraded: SPEC:330 proves the rule "with phrases pinned by the tests above"; Task 5 walkthrough cases (PLAN:86) carry rows A, C, D, E, F and the level `none` worker; only a re-tallied totals table is missing, which by SPEC:342 "proves nothing" about live behaviour: Medium.
3. QA-5 reviews a pipeline file, not the plan: Note at most.
4. Labels contradict (X-002); self-reported model mismatch.
5. Calls the line 446 exception covered without seeing the second clause (M2).

**Concessions**:
- Missed QA-3 (SPEC:366 is an explicit pre-commit step).
- "Every section 0 rule is covered" overstates: the paper run kept by SPEC:17 is not mentioned.
- Missed QA-1 as a gap (argued Medium).
- B3 is the weakest of its three Blocking findings; Task 7 checks section 9 once by hand (PLAN:111).

**Shared assumptions**: A-001 QUALIFY (designer used an unwritten narrower token rule; PLAN:96 read literally fails; either way the named check must change, so Blocking stands). A-002 QUALIFY (spec lists the test, DS-7 "six standalone tests", only consent tests superseded; hand check is not a lasting test; Blocking (Missing) at the low end).

**Proposed grades**: B1 Blocking (Decision); B2=QA-4 Blocking (Decision); B3=QA-2 Blocking (Missing); M1 Medium; M2 Medium; M3 Medium; N1-N4 Note; QA-1 Medium; QA-3 Blocking (Missing); QA-5 Note.

**Per-point**: S-001 V1; S-002 V1; S-003 Tie; C-001 Tie; C-002 Tie; C-003 V2 (Medium grade); C-004 V2; C-005 V1; C-006 V1; C-007 V1; C-008 V1; C-009 V1; C-010 V1; X-001 V2; X-002 V1; A-001 Tie; A-002 Tie.

### Variant 2 Advocate (default model, persona qa)

**Position**: Variant 2 is the only card that checks the plan against the spec's verification sections (paper run, 15-file regression group, dropped design test). Both cards found the same two Blocking defects. Variant 1 found the most serious defect (B1), which Variant 2 missed. The final list needs B1 from Variant 1 and QA-3 from Variant 2.

**Steelman of Variant 1**: It read the tests the plan touches and found Task 3's own acceptance run cannot pass (TESTS:4581-4588, tuple ends at O8 4558-4568; PLAN:63, :68; no O9 row). Confirmed; a true Decision-class Blocking defect the spec's own design check could not catch because the draft had no O9. M1, M2, M3 are real and carefully reasoned; line numbers verified.

**Key strengths claimed**:
1. QA-3 (unique): SPEC:366 and SPEC:352; the plan runs at most 4 files (PLAN:68, :100, :112, :124). The 15-file evidence at SPEC:352 was gathered against the old draft (SPEC:195-196), which has no O9, no standing-order wording and a different Never entry (SPEC:200); B1 proves the final wording can break pins the design check never exercised.
2. QA-2 = B3, plus: Task 7's one-time hand check (PLAN:111) is not a pin; the F12 test checks only line 3 and the F12 row.
3. QA-4 = B2, plus: inherited from SPEC:325; SPEC:195 also carries `waiting-on-person`.
4. X-001: SPEC:17 lists the paper run under "What stays"; Variant 1 never looks at it.

**Weaknesses identified in Variant 1**: never checks spec section 9 (SPEC:366); X-001 coverage overstated; N2 repeats a check PLAN:79 already makes.

**Concessions**: missed B1 (its coverage line saying O9 is covered is wrong); QA-1 too high at Blocking (walkthrough cases carry rows A, C, D, E, F and the `none` worker; only revised totals and row B missing: Medium); QA-5 is a Note; X-002 label conflict and model mismatch; missed M1, M2, M3.

**Shared assumptions**: A-001 ACCEPT (PLAN:96 states only the literal rule; fixing it redefines Task 6's acceptance check: Blocking (Decision)). A-002 ACCEPT (spec-listed deliverable, only consent tests superseded, hand check pins nothing: Blocking (Missing)).

**Proposed grades**: B1 Blocking (Decision); B2=QA-4 Blocking (Decision); B3=QA-2 Blocking (Missing); QA-3 Blocking (Missing); QA-1 Medium; QA-5 Note; M1 Medium; M2 Medium (borderline Decision, PLAN:63 sets "does not contradict itself" as the goal); M3 Medium; N1-N4 Note.

**Per-point**: S-001 V1; S-002 V1; S-003 Tie; C-001 Tie; C-002 Tie; C-003 V2 (Medium grade); C-004 V2; C-005 V1; C-006 V1; C-007 V1; C-008 V1; C-009 Tie; C-010 V1; X-001 V2; X-002 V1; A-001 Tie; A-002 Tie.

## Round 2: Rebuttals

(Round 2 was run with fresh advocate agents per turn, each given the Round 1 transcript, because this session's launch-level guard blocks SendMessage to a running agent.)

### Variant 1 Rebuttal

**Steelman of Variant 2**: the only card that reads the plan against the spec's verification steps; SPEC:366 vs PLAN:68 (which copies only the four-file line of SPEC:361); X-001 holds because SPEC:17 keeps "the paper acceptance run" and no task schedules it.

**Response to criticisms**:
1. QA-3 (spec section 9): conceded. Variant 1 read the spec in full but did not report SPEC:366; its brief assigned slice INF-001 to INF-007 (S-003), which explains but does not excuse the miss.
2. X-001: conceded in part. The paper run (SPEC:17, SPEC:330-342) is missing, so "every section 0 rule is covered" overstates; every other listed item matches SPEC:15-19.
3. N2: conceded in part. PLAN:79 already requires every new phrase to occur in `_post_merge_block()`; N2 only names which key would fail. Stays a Note.
4. M2: Medium, not Blocking. CONTRACT:446 reads "never removes anything without the person's own yes in chat: every step below that writes to GitHub or removes something waits for that yes". PLAN:63's "so the contract does not contradict itself" is a reason, not an acceptance check; PLAN:66 passes whether or not the clause after the colon is covered; the intended behaviour (release without a yes) is the same either way. A real inconsistency nothing named rests on.

**C-009**: moves to Tie; QA-5 is about a pipeline file; grade Note.

**QA-3**: Blocking (Missing), low end. The four-file run covers 3 of the 15 consumer files; SPEC:352 evidence was gathered against a different draft (SPEC:323 pins Never wording "release a worker terminal without the person's exact-target yes in chat"; PLAN:63 and PLAN:96 use the standing-order wording and add O9); B1 shows such changes break pins the design check never exercised.

**New evidence**: SPEC:323 vs PLAN:96 (Never wording differs from the checked draft); SPEC:337 row D says "Dispatch 1 stays `asked`" while section 0 drops `asked` (SPEC:17), so the paper run cannot be reused as written (supports QA-1 as a real gap, still Medium); PLAN:63 vs PLAN:66 (settles M2).

**Final per-point**: S-001 V1; S-002 V1; S-003 Tie; C-001 Tie; C-002 Tie; C-003 V2 (Medium); C-004 V2; C-005 V1; C-006 V1; C-007 V1; C-008 V1; C-009 Tie; C-010 V1; X-001 V2; X-002 V1; A-001 Tie (QUALIFY, Blocking Decision); A-002 Tie (QUALIFY, Blocking Missing low end).

**Final grades**: B1 Blocking (Decision); B2=QA-4 Blocking (Decision); B3=QA-2 Blocking (Missing); M1, M2, M3 Medium; N1-N4 Note; QA-1 Medium; QA-3 Blocking (Missing); QA-5 Note.

### Variant 2 Rebuttal

**Steelman of Variant 1**: the only card that read the test code Task 3 touches; `_check_standing_orders` (TESTS:4581-4591) asserts the count with "eight order bullets" and zips `strict=True`; tuple ends at O8 (TESTS:4558-4567); PLAN:63 adds O9 and PLAN:68 runs the same file; no task adds an O9 row. M1-M3 are real wording risks.

**Response to criticisms**:
1. B1 missed: conceded; its coverage line counted O9 as covered without checking the pins. B1 is Blocking (Decision).
2. QA-1: conceded, now Medium. PLAN:86 covers fixture rows A, C, D, E, F and the `none` worker; missing are row B (`person-kept`) and the revised totals; SPEC:342 says the run "proves nothing about what Orca does"; row D (SPEC:337) ends in `asked`, dropped by SPEC:17, so the gap is real but nothing named rests on it.
3. QA-5: conceded, Note.
4. X-002: conceded; text grade counts; model self-report mismatch noted.
5. M1-M3 missed and line 446 called covered: conceded.

**On Variant 1's positions**: M2 Medium accepted (PLAN:66 checks only the inserted phrases and the O9 line); QA-3 Blocking (Missing) at the low end agreed (SPEC:366; SPEC:368 budgets "1 hour for regression and lint"; widest plan run is 4 files, PLAN:68); C-009 Tie accepted.

**New evidence**: SPEC:350 and SPEC:352: the design check ran against "a copy with the section 6 draft spliced in"; O9 belongs to section 0 (SPEC:19), so the recorded 1114-passed and 1190-passed results never covered O9, which is why B1 escaped and why the 15-file run cannot be dropped. PLAN:86 vs SPEC:335: no walkthrough case covers `person-kept` (row B). A-001: under the literal PLAN:96 rule `waiting-on-person` is the only token caught (`closed_now`, `left_open`, `no_verdict` use underscores; `other-run`, `shared-handle` are codes); moves to QUALIFY.

**Final per-point**: identical to the Variant 1 rebuttal table (S-001 V1; S-002 V1; S-003 Tie; C-001 Tie; C-002 Tie; C-003 V2 at Medium; C-004 V2; C-005 V1; C-006 V1; C-007 V1; C-008 V1; C-009 Tie; C-010 V1; X-001 V2; X-002 V1; A-001 Tie QUALIFY; A-002 Tie QUALIFY).

**Final grades**: identical to the Variant 1 rebuttal (B1, B2=QA-4 Blocking Decision; B3=QA-2, QA-3 Blocking Missing; M1-M3, QA-1 Medium; N1-N4, QA-5 Note).

## Round 2.5: Invariant Probe

The full table is in invariant-probe.md. 13 findings: 0 HIGH unaddressed, 5 MEDIUM unaddressed (INV-001, INV-005, INV-006, INV-007, INV-008), 2 LOW unaddressed. The fault-finder found no consensus grade wrong under the binding rule.

## Scoring Matrix

Taxonomy: L1 = S-001, S-002, S-003, X-002; L2 = C-002, C-003, C-004, C-008, C-009, C-010, X-001, A-002; L3 = C-001, C-005, C-006, C-007, A-001. All three levels were debated; no forced round was needed.

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|-----------------|
| S-001 | L1 | Variant 1 | 80% | Tiered IDs carry the grade, and the card never contradicts its own labels. Variant 2's table and text disagree |
| S-002 | L1 | Variant 1 | 75% | Concrete "checks that held", verified by line number |
| S-003 | L1 | Tie (both) | 90% | The briefs assigned different slices |
| C-001 | L3 | Tie (both) | 95% | Same defect, same grade (Blocking, Decision). Variant 2 adds that it is inherited from SPEC:325; Variant 1 gives the fix of an explicit token rule |
| C-002 | L2 | Tie (both) | 90% | Same defect, same grade (Blocking, Missing, low end). Both advocates conceded the hand check at PLAN:111 pins nothing |
| C-003 | L2 | Variant 2 | 85% | The paper run is kept by SPEC:17 and has no task. Regraded Medium by concession: PLAN:86 covers rows A, C, D, E and F and the `none` worker; only row B and the revised totals are missing |
| C-004 | L2 | Variant 2 | 90% | SPEC:366 requires a pre-commit run of 15 files; the plan's widest run is 4 files (PLAN:68). Blocking (Missing): the 15-file result at SPEC:352 was taken on a draft without O9 (SPEC:350) |
| C-005 | L3 | Variant 1 | 100% | B1 conceded by Variant 2's advocate; TESTS:4583-4588 against PLAN:63 and PLAN:68 |
| C-006 | L3 | Variant 1 | 90% | M2 confirmed at CONTRACT:446; Medium, because PLAN:66 passes either way |
| C-007 | L3 | Variant 1 | 90% | M1 and M3 Medium, N2 Note; all conceded by Variant 2 |
| C-008 | L2 | Variant 1 | 85% | N3 confirmed (CONTRACT:116 is the only matching sentence) and N4 confirmed (design doc:3) |
| C-009 | L2 | Tie (both) | 85% | QA-5 concerns a pipeline file, not the plan; Note |
| C-010 | L2 | Variant 1 | 90% | Variant 1 read wider test ranges, and that is what found B1 |
| X-001 | L2 | Variant 2 | 90% | Variant 1's "every section 0 rule is covered" overstates; conceded in part |
| X-002 | L1 | Variant 1 | 90% | Variant 2's labels conflict; conceded. The text grade counts as information only |
| A-001 | L3 | Tie (both), QUALIFY | 90% | The literal token rule fails on `waiting-on-person`; the designer's unwritten narrower rule (SPEC:353) must be written down. Either way the named check changes: Blocking (Decision) |
| A-002 | L2 | Tie (both), QUALIFY | 85% | The spec lists the test (SPEC:328; DS-7 at SPEC:38) and only the consent tests are superseded (SPEC:13). Blocking (Missing), low end |

## Convergence Assessment
- Points resolved: 17 of 17 (S 3, C 10, X 2, A 2)
- Alignment: 100% (unanimous in Round 2, after both advocates changed C-009 to Tie and Variant 2 conceded QA-1 to Medium)
- Threshold: 80%
- Taxonomy gate: L1, L2 and L3 all covered
- Invariant gate: 0 HIGH UNADDRESSED, so not blocked. MEDIUM warnings: INV-001, INV-005, INV-006, INV-007, INV-008
- Status: CONVERGED
- Unresolved points: none
