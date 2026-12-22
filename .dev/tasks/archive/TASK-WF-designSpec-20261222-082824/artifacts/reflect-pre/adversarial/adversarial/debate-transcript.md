# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2
- Convergence achieved: 100% (28 of 28 points agreed after round 2; 57.1%, 16 of 28, after round 1 alone)
- Convergence threshold: 80%
- Focus areas: All
- Advocate count: 2
- Subject: two reviewer cards of one plan against one spec snapshot (variant 1: FAIL, variant 2: PASS)
- Debated points: 28 (S 7, C 7, X 4, A 10); U-001 to U-009 are not debated
- Inputs read: `diff-analysis.md` and `debate/round-1-advocate-1.md`, `round-1-advocate-2.md`, `round-2-advocate-1.md`, `round-2-advocate-2.md` (all under this folder)

## Round 1: Advocate Statements

Full statements: `debate/round-1-advocate-1.md` (variant 1, FAIL) and `debate/round-1-advocate-2.md` (variant 2, PASS). Summaries only.

### Variant 1 advocate (`debate/round-1-advocate-1.md`)
- Position: FAIL is better supported. Source rule L4 says "non-wrapper level-2 headings after Priority" (`source.md:48`); the plan (lines 21, 34, 123, 136) never says "level-2". `ISSUE-FULL.md` has six `###` headings (267, 271, 278, 293, 297, 301) after `## Pick-up note` (265), so the plan's acceptance sentence for FULL is false as written. Second finding: "committed red" (plan 26) adds a commit step the spec (`source.md:97`) lacks.
- Concessions: the "blocking" label is arguable (plan points to source section 3); the spec's own prose at `source.md:89` omits the level; label slip "Medium" versus MAJOR; Task 7 overreach; counts are unrun predictions; variant 2's four omissions are true.
- Stated positions: variant 1 on C-001, C-002, C-003, C-006, C-007, X-001 to X-004, S-005, A-006, A-010; variant 2 on C-004 and S-004. No position stated on S-001, S-002, S-003, S-006, S-007, C-005. Shared assumptions: ACCEPT A-001, A-003, A-004, A-007, A-008; QUALIFY A-002, A-005, A-006, A-009; REJECT A-010.

### Variant 2 advocate (`debate/round-1-advocate-2.md`)
- Position: keeps its evidence-record finding (four spec obligations with no matrix row, each carried by the plan) but concedes variant 1 is superior overall: the PASS does not address the level-2 boundary against the FULL subheadings, and the plan's added "committed red" step is real.
- Concessions: heading-boundary point and overall verdict; the coverage record can hide a lost qualifier (INF-014 matched at 0.7273); added commit step; weaker evidence trail and `other` category; neither card addressed the sparse coverage flag (20 unmapped inferred rows).
- Stated positions: all of S-001 to S-007, C-001 to C-007, X-001 to X-004 (X-004 "2 locally, 1 overall"). Shared assumptions: ACCEPT A-004; QUALIFY A-001, A-002, A-003, A-005, A-006, A-007, A-008; REJECT A-009, A-010.

### Round 1 agreement
Same winner from both advocates on 11 of the 18 S, C and X points (S-004, S-005, C-001, C-002, C-003, C-004, C-006, C-007, X-001, X-002, X-003) and the same A position on 5 of 10 (A-002, A-004, A-005, A-006, A-010). Not agreed: S-001, S-002, S-003, S-006, S-007, C-005 (advocate 1 stated no position), X-004 (advocate 2 split local versus overall), A-001, A-003, A-007, A-008 (ACCEPT versus QUALIFY), A-009 (QUALIFY versus REJECT). Round 1 convergence: 16 of 28 = 57.1%.

## Round 2: Rebuttals

Full rebuttals: `debate/round-2-advocate-1.md` (variant 1) and `debate/round-2-advocate-2.md` (variant 2). Summaries only.

### Variant 1 rebuttal (`debate/round-2-advocate-1.md`)
- New evidence: whole-line bold labels after Pick-up note exist at `ISSUE-FULL.md:284` and `ISSUE-STANDARD.md:66`; the reader's `_classify` returns kind and level, and plan line 34 does not say to keep only level-2 headings for the closing set. Withdraws the "FULL only" blast-radius claim and the Task 7 overreach concession (section 1.1).
- Softens the card headline: "cannot pass" is overstated because plan line 21 and Task 1 point to the source section that carries the limit; blocking holds only in a narrow form (about 60 to 65 percent; Medium if the gate requires "no correct implementation can pass") (section 1.2).
- Concedes: commit finding is a Note, not MAJOR; label mismatch; variant 2's four omissions; unrun predictions (section 1.3).
- Final positions in section 4; merged grades in section 5.

### Variant 2 rebuttal (`debate/round-2-advocate-2.md`)
- Withdraws the PASS; merged verdict FAIL until the closing-heading acceptance wording is repaired. Concedes every round-1 criticism of its card (missed defect, blanket assurance, missed commit step, thin trail).
- Agrees with variant 1's softened position on every point in its "Agreed positions" table (S, C, X, U, A rows); there "agree" means agreement with variant 1's latest qualified position.
- Remaining disputes, none of which changes a winner: the Standard bold label is a conditional risk, not a demonstrated failure (C-007); the claim that the missing row at `source.md:52` caused the lost qualifier is not established, because the matrix row already quoted "level-2" (C-004, A-009, A-010); the exact blocking threshold; variant 2's four-item sentence is true locally (X-004).
- Merged grades in its "Merged verdict and severity" section.

### Round 2 agreement
All 28 points end with one position from both advocates (matrix below). Qualified agreements, flagged because they rest on a stated limit rather than a clean match: C-007 (FULL has six real `###` headings; the STANDARD bold label is a conditional risk only), X-004 (true for the four listed items, not as a general proof), A-003 and A-008 (accepted only for the passages and the design actually read), A-001, A-002, A-005, A-006, A-007 (QUALIFY).

## Scoring Matrix

Confidence rule applied: unanimous = 90 to 100; +10 where the losing advocate conceded the point; never 100 unless both advocates conceded; 50 and unresolved for a split. Where an open qualification remains (blocking versus Medium, conditional Standard risk) the figure was held below the maximum. "Neither" means the point gives no advantage to either card. A-points use ACCEPT, REJECT or QUALIFY instead of a winner. Positions are written advocate 1 / advocate 2; "-" means no position stated; V1 and V2 are variants 1 and 2.

### Position record

| Point | Level | After round 1 | After round 2 | Agreement (final) |
|---|---|---|---|---|
| S-001 | L1 | - / Neither | Neither / Neither | Unanimous |
| S-002 | L1 | - / Neither | Neither / Neither | Unanimous |
| S-003 | L2 | - / V1 | V1 / V1 | Unanimous |
| S-004 | L2 | V2 / V2 | V2 / V2 | Unanimous |
| S-005 | L2 | V1 / V1 | V1 / V1 | Unanimous |
| S-006 | L1 | - / V1 | V1 / V1 | Unanimous |
| S-007 | L1 | - / V1 | V1 / V1 | Unanimous |
| C-001 | L3 | V1 / V1 | V1 / V1 | Unanimous |
| C-002 | L3 | V1 / V1 | V1 / V1 | Unanimous |
| C-003 | L3 | V1 / V1 | V1 / V1 (weight lowered to Note) | Unanimous |
| C-004 | L2 | V2 / V2 | V2 / V2 | Unanimous |
| C-005 | L2 | - / V1 | V1 / V1 | Unanimous |
| C-006 | L3 | V1 / V1 | V1 / V1 | Unanimous |
| C-007 | L2 | V1 / V1 | V1 / V1 (qualified: card's FULL-only claim incomplete) | Unanimous |
| X-001 | L3 | V1 / V1 | V1 / V1 | Unanimous |
| X-002 | L3 | V1 / V1 | V1 / V1 | Unanimous |
| X-003 | L3 | V1 / V1 | V1 / V1 | Unanimous |
| X-004 | L2 | V1 / V2 locally, V1 overall | V2 locally, V1 overall / same | Unanimous (qualified) |
| A-001 | L2 | ACCEPT / QUALIFY | QUALIFY / QUALIFY | Unanimous |
| A-002 | L3 | QUALIFY / QUALIFY | QUALIFY / QUALIFY | Unanimous |
| A-003 | L3 | ACCEPT / QUALIFY | ACCEPT as held at read time / agrees, scoped to passages read | Unanimous (qualified) |
| A-004 | L2 | ACCEPT / ACCEPT | ACCEPT / ACCEPT | Unanimous |
| A-005 | L3 | QUALIFY / QUALIFY | QUALIFY / QUALIFY | Unanimous |
| A-006 | L3 | QUALIFY / QUALIFY | QUALIFY (V1 reading) / agrees narrowly | Unanimous |
| A-007 | L2 | ACCEPT / QUALIFY | ACCEPT on evidence quality / QUALIFY on evidence quality only | Unanimous (qualified) |
| A-008 | L2 | ACCEPT / QUALIFY | ACCEPT / agrees for this design | Unanimous (qualified) |
| A-009 | L3 | QUALIFY / REJECT | REJECT / REJECT | Unanimous |
| A-010 | L3 | REJECT / REJECT | REJECT / REJECT | Unanimous |

### Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | Neither | 90% | Header identity fields do not show plan correctness (R1-adv2 table; R2-adv1 4.1; R2-adv2 agreed table). |
| S-002 | Neither | 90% | Number of findings is no quality measure (same sources). |
| S-003 | V1 | 95% | Blocking status rests on the FULL acceptance conflict, narrowed to conflicting acceptance text; variant 2 withdrew PASS (R2-adv2 agreed table). |
| S-004 | V2 | 95% | Variant 1 labels its second finding "Medium" in text and MAJOR in the block; variant 1 conceded (R2-adv1 1.3 e). |
| S-005 | V1 | 95% | Variant 1 quotes every citation; variant 2 gives line ranges only; variant 2 conceded (R2-adv2 table). |
| S-006 | V1 | 95% | Cited positive-check list versus an uncited prose list (R1-adv2; R2-adv1 4.2). |
| S-007 | V1 | 95% | Specific categories versus `other` (R1-adv2; R2-adv1 4.2). |
| C-001 | V1 | 95% | `source.md:48` against plan 21, 34, 123, 136 and FULL 267-301; PASS withdrawn; the headline "cannot pass" softened to "conflicting written checks"; blocking-versus-Medium grade open (R2-adv1 1.2, R2-adv2 position). |
| C-002 | V1 | 98% | No "level-2" in the plan; six `###` headings after `## Pick-up note`; variant 2 conceded, variant 1 conceded only the headline. |
| C-003 | V1 | 95% | Plan 26 "committed red" adds a commit absent from `source.md:97`; weight lowered to Note, not a conflict with "push nothing" (R2-adv1 1.3 b; R2-adv2 table). |
| C-004 | V2 | 95% | Four matrix omissions (`source.md` 28, 52, 66, 93) are true and each is carried by plan 22-23, 34, 61, 159; variant 1 never opened the matrix (conceded). |
| C-005 | V1 | 95% | Cited, repeatable checks versus an uncited list; this is presentation, not a rerun (R2-adv2 table). |
| C-006 | V1 | 95% | Variant 1 names lines and wording for the fix; its Task 7 mention is now supported by the bold label at `ISSUE-STANDARD.md:66` (R2-adv1 4.2). |
| C-007 | V1 | 90% | Variant 1 bounded the problem and variant 2 gave no per-template statement; the "FULL only" claim is incomplete because of the conditional STANDARD bold-label risk (R2-adv1 1.1, R2-adv2 remaining disputes). |
| X-001 | V1 | 95% | FAIL, with the softened headline; both advocates give merged verdict FAIL until the wording is repaired. |
| X-002 | V1 | 98% | The heading defect exists: FULL retains six real subheadings that plan line 136 excludes. |
| X-003 | V1 | 95% | "Committed" is extra against `source.md:97`; Note grade. |
| X-004 | V1 overall (V2 locally) | 90% | Variant 2's sentence is true for its four items and false as a blanket claim (plan 21, 34, 123, 136; plan 26). |
| A-001 | QUALIFY | 90% | Scope stated in both documents; excluded files not diffed against the base revision. |
| A-002 | QUALIFY | 90% | Snapshot was never compared with the earlier requirements file; `source.md:89` omits the level while `source.md:48` has it. |
| A-003 | ACCEPT (scoped) | 90% | Quotes and line numbers match the passages both advocates re-read; not every historical citation. |
| A-004 | ACCEPT | 95% | Counts of 28, 5 and 23 are predictions with a stop rule (plan 67, `source.md:97`). |
| A-005 | QUALIFY | 90% | Reader returns kind and level (`issue_criteria.py:173-181`) but the plan never says to filter on level for the closing set; nothing was run. |
| A-006 | QUALIFY | 90% | Threshold is sound; the FULL acceptance sentence meets it narrowly; exact blocking line stays open. |
| A-007 | QUALIFY | 90% | Variant 1's cites are supportive; satellite-file lines not all re-read. |
| A-008 | ACCEPT (this design) | 90% | Helpers exist and the commented fallback is kept (plan 34). |
| A-009 | REJECT | 95% | Four omissions do not exhaust the matrix problem: sparse flag, 20 unmapped rows, INF-014 false match. |
| A-010 | REJECT | 98% | A shared phrase does not prove a rule is carried; plan 21 and 34 drop "level-2". Marked CONTRADICTED in the diff analysis. |

## Convergence Assessment

- Points resolved: 28 of 28 (S 7, C 7, X 4, A 10; U-001 to U-009 are not debated)
- Alignment: 100% after round 2 (28 of 28); 57.1% after round 1 alone (16 of 28)
- Threshold: 80%
- Status: CONVERGED
- Unresolved points: none (no split on any winner or A-label)
- Taxonomy coverage: L1 covered (4 points: S-001, S-002, S-006, S-007), L2 covered (11 points), L3 covered (13 points); all three levels are debated and every level converged.
- Caveats on the 100%: advocate 2's round-2 "Agree" entries mean agreement with advocate 1's latest qualified position, so the second round is partly a concession by the PASS side, not two independent readings. Nine points carry a stated qualification (C-007, X-004, A-001, A-002, A-003, A-005, A-006, A-007, A-008). Three disagreements remain on rationale or grade only, with no effect on any winner: (1) whether the missing matrix row for `source.md:52` caused the lost qualifier (advocate 1 section 5 says yes; advocate 2 says it is not established, because the matrix row already quoted "level-2"); (2) whether the Standard bold label at `ISSUE-STANDARD.md:66` is a failing case or only a conditional risk; (3) whether the heading finding is Blocking or Medium (advocate 1: 60 to 65 percent Blocking; advocate 2: Blocking, Medium if the gate needs "no correct implementation can pass").
- Nothing was run: no checker, test or `/sc:implement` behaviour was executed by either advocate.

## Merged findings (from the debate)

Round 2.5 runs in parallel with this assembly; its gate is applied separately and is not part of this transcript. Grades below come from `debate/round-2-advocate-1.md` (section 5, lines 121-146) and `debate/round-2-advocate-2.md` (Merged verdict and severity, lines 100-115); the two agree on every grade.

1. **Blocking (Decision)**, narrow: plan lines 21, 34, 123 and 136 restate rule L4 without the level and kind limits; `source.md:48` counts only non-wrapper level-2 headings, while `ISSUE-FULL.md` has six `###` headings (267, 271, 278, 293, 297, 301) and a whole-line bold label (284), and `ISSUE-STANDARD.md` has a whole-line bold label (66), after the Priority position. Repair: state "level-2 (`##`), not `###`, not bold labels" in those four places, without removing bold labels from criteria-source detection. One root defect, not four blockers. Both advocates grade it Blocking only for the written acceptance text, not for "no correct implementation can pass"; if the gate requires the latter it is Medium and must still be fixed before execution (R2-adv1 section 5, R2-adv2 lines 106 and 115).
2. **Medium** (subsumed by item 1, not a separate finding): plan line 34 does not state which classified items form the closing set, so a checker that uses every item the reader returns would over-count (R2-adv2 line 107). Report it as a conditional risk; do not report an observed Standard failure.
3. **Note**: plan line 26 "committed red" adds a commit step not in `source.md:97`; replace with "written and run red"; a local commit does not contradict "push nothing" (R2-adv1 section 5; R2-adv2 line 108).
4. **Note**: the coverage matrix has no row for `source.md` lines 28, 52 (primary classification sentence), 66 and 93 (whole-line check); the plan carries each at lines 22-23, 34, 61, 159 (R2-adv2 line 109).
5. **Note**: the matrix is `parsed-sparse` with 20 unmapped inferred rows, and INF-014 shows the closing-set rule as matched by containment (0.7273) although the plan lost "level-2"; do not claim a missing row caused the defect (R2-adv2 lines 110 and 40; advocate 1 section 5 states the causal reading and advocate 2 disputes it).
6. **Note**: the Task 4 edge row `full_style_nested_criteria` (plan 75) does not name its opening criteria heading (R2-adv1 section 5; R2-adv2 line 111).
7. **Note**: the tiers prose (`source.md:89`, plan 146) omits the level; align it when the rule is clarified (R2-adv2 line 112).
8. **Note**: card slips: "Medium" versus MAJOR in variant 1, and "next bullet" for a staging sentence that sits at plan line 20 (R2-adv1 section 5; R2-adv2 line 113).

Dropped by both advocates: variant 2's PASS verdict and its blanket "the plan already includes the missing obligations"; variant 1's "cannot pass" headline and its "FULL only" blast-radius claim.

Not verified by the debate: no checker or test was run, `/sc:implement` per-task QA behaviour was not read, the snapshot was not compared with the earlier requirements file, and the 28 and 5 red-run counts remain predictions.
