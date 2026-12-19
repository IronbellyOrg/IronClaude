# Adversarial Debate Transcript

## Metadata
- Depth: standard (Round 1 parallel, Round 2 sequential, Round 2.5 invariant probe; Round 3 skipped)
- Rounds completed: 2 plus the Round 2.5 invariant probe (Round 3 skipped, depth standard)
- Convergence threshold: 0.80
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (advocate 1 on the opus class for variant 1; advocate 2 on the haiku class for variant 2; judge/orchestrator on the sonnet class, so the judge class differs from both debaters)
- Transcript note: the advocate messages arrived truncated at about 5,000 characters; the missing tails were requested and received. File paths in the statements are shortened by the orchestrator to `plan:N` (the plan file `.dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/TASK-WF-runuseSource-20261201-215551.md`), `source.md:N` (same folder) and `variant-N:N` (this folder); no other text is changed except where marked [orchestrator-condensed].

## Round 1: Advocate Statements

### Variant 1 Advocate (opus class)

**Position summary.** Variant 1 is the more accurate and wider review of the plan. Its F1 (Task 3's `env -i` check fails on a correctly written procedure) is a real defect variant 2 missed, and variant 1 names the repo's own fix. On the one direct conflict (X-001), variant 2 grades more correctly: variant 1's F4 should go up to Blocking (Missing) to match variant 2's F1. Variant 1 should not pull variant 2's F1 down.

**Steelman of variant 2.** source.md:60 makes deterministic tests a required deliverable and names what they must check, including "the procedure contains the guard step". Task 3 (plan:60) only requires the `## Guard` heading plus the literals from Task 1's acceptance criteria (plan:40). None is `orca status --json` or `orca orchestration run-list --json` (plan:34, source.md:29). A procedure that keeps the heading but drops the guard body passes every assertion; Task 5's negative cases (plan:82) only remove headings. The guard is the one thing that stops a write landing on the live runtime (source.md:33). Variant 2 also uses the binary verdict format (variant-2:23). Its point that plan Constraints leave out the commit, push, merge and upstream exclusions is real: source.md:67 lists them and plan:23 does not.

**Strengths claimed.**
1. F1 is correct and only variant 1 has it. Task 3 requires every line with `orca ` and a mutating verb to contain `env -i` (plan:60). Task 1 tells the writer to cite `orca orchestration run-create --help` in Purpose (plan:31), copy the source's `orca serve` and `orca orchestration send` prose into Isolation design (plan:33, source.md:17,28), and use "Observation" as a label (plan:36); with substring matching "Observation" contains "serve". O5 and Cleanup read the live `run-list` from the live session without `env -i` (plan:37,42; source.md:52). The check either fails on a correct document or pushes the writer into wrong content. The repo has the fix: `_fenced_lines` at tests/docs/test_release_procedure.py:55-65, used at :135-151.
2. F2 is a real ordering conflict: plan:32 (guard before every mutating step), plan:60 (`serve` is mutating), plan:34 (guard needs a running second runtime). The source gets the order right (source.md:29,30). Medium.
3. F3 is grounded: plain `check` and `check --ack` drain the bound Run (source.md:19), the live shell is bound to the live runtime (source.md:16), and plan:60 leaves them out. Medium because plan:42 still requires `env -i` at review.
4. F5 is grounded: plan:52 "first `Verdict:` line" against plan:71 "exactly one", with a "How to fill this in" section (plan:49).
5. F7, F10 and the C-04 refinement are correctly Notes.
6. Variant 1 checked the contract sentence Task 4 pins: WORKER-CONTRACT.md:94 carries both phrases on one line.

**Weaknesses identified in variant 2.**
1. It says it checked "every task's acceptance criteria" (variant-2:25) but missed that Task 3's `env -i` rule (plan:60) conflicts with Task 1's required content (plan:31,33,36,42); its C-10 refinement overlooks the line rule.
2. F2 is placed in `coverage-matrix.json`, a review artifact, not the plan (X-002). The one plan-level item (source.md:67 exclusions missing from plan:23) is buried inside it.
3. F1's "not merely its heading" adds variant 2's reading to source.md:60; it does not answer that Task 1's acceptance criteria require the guard commands (plan:34) when the procedure is written. That objection applies equally to variant 1's F4.
4. Confidence 0.93 on 2 findings; no look at the mutating-verb list, guard ordering or `Verdict:` conflict.

**Concessions.**
1. Variant 1's F4 Medium grade is inconsistent with the grading rule: source.md:60 names "the four live Run ids as 'must not appear'" as a required check in the same sentence as the guard step; Task 3 tests only presence. Both findings must share one grade: Missing.
2. F1's Blocking depends partly on substring matching; with whole-word matching a writer can reword and pass. Blocking holds with about 70 percent confidence.
3. Variant 1 has no explicit PASS/FAIL verdict line.
4. F6 is [INFERRED]; the risk depends on the writer's choice.

**Shared assumptions.** A-001: QUALIFY (text checks are what the spec asks for, source.md:60; they stand in for safety content only when scoped to command lines and when they assert the guard commands; they never prove isolation). A-003: ACCEPT (apply it consistently, X-001). A-004: QUALIFY (the source never says which commands are "mutating", source.md:29,72; the plan filled the gap with its own list, plan:60).

**Per-point positions.** S-001: both (60). C-001: both (75; two separate defects in one check, both Blocking). C-002: V1 (70). C-003: V1 (75). C-004: V1 (70; grade up to Blocking). C-005: V2 (55; plan-level item re-filed as Medium against plan:23). C-006: V2 (65). C-007: V1 (85). C-008: V1 (65). C-009: both (60). C-010: V1 (70). C-011: V2 (85). X-001: V2 (70; both Blocking (Missing)). X-002: V1 (70). A-001: both (60). A-003: both (80). A-004: neither (65).

### Variant 2 Advocate (haiku class)

**Position summary.** Variant 2 identifies the clearest missing deliverable: deterministic verification of the guard's substance rather than its heading alone. Retain its Blocking finding and apply the same Missing grade to variant 1's forbidden-id finding, because both test requirements are expressly named in source.md:60.

**Steelman of variant 1.** It asks whether the planned checks reject valid documents and accept unsafe ones, not merely whether requirements are counted. Its strongest contribution is the mismatch between Task 1's blanket environment-prefix rule and Task 3's incomplete verb list: acknowledgment commands can escape the deterministic check even though the manual-document acceptance criterion covers them (plan:42, :60). It also correctly identifies the forbidden-id wording gap and the startup-order tension (variant-1:12-14); these complement variant 2's guard-body finding.

**Strengths claimed.**
1. Variant 2 separates a required document from its required regression protection: Task 1 specifies both guard commands, but Task 3 requires only headings and scattered literals, and Task 5 removes the heading, not the guard body (plan:34,60,82; source.md:60).
2. Its counterexample (delete both guard commands, keep heading, ids and literals; no assertion is violated) shows the omission without relying on Orca CLI behaviour (plan:40-41,60).
3. It distinguishes matching failures from missing requirements: Task 1 adopts the source's six isolation points and five observations, Constraints and Task 5 prohibit runtime execution; the seven unmatched matrix rows are not seven plan defects (plan:19,29,33-36,87; variant-2:15).
4. Its test-placement correction follows the source, which itself suggests `tests/skills/` (source.md:60; variant-2:18).

**Weaknesses identified in variant 1.**
1. The forbidden-id finding is undergraded: requiring the procedure to contain the wording does not satisfy the separately required test of that wording; F4 is Blocking (Missing), not Medium (source.md:60; variant-1:14).
2. "Unpassable" overstates the evidence: Task 1 already requires the prefix on every executable Orca command except the labelled live reads, so the help command is not an unavoidable exception; Task 1 does not require an observation label and its live command on one line, so the substring collision is a formatting-dependent false positive, not proof that every compliant document fails (plan:36,42,60; variant-1:11).
3. The verdict-line contradiction is not established: "first verdict line" does not promise permission for more verdict lines; a single header line satisfies both tasks (plan:49,52,71).
4. The cleanup finding overlooks source adoption: Task 1 adopts the isolation design's six points and the source specifies the startup-printed pid; the shorter cleanup bullet does not revoke it; the unguarded live lookup is not something the plan instructs (plan:29,33,37; source.md:31).

**Concessions.** Variant 2 does not cover the startup-order tension or the omitted mutating verbs (variant-1:12-13). F2 belongs to review quality, not the plan's deviation list; correcting the matrix rows does not change the plan (coverage-matrix.json:312-344; variant-2:12). Neither card establishes runtime safety; the source leaves isolation unverified (source.md:33,65).

**Shared assumptions.** A-001: QUALIFY (text checks protect documents, not runtime safety). A-003: ACCEPT (the supplied consequence rubric governs). A-004: QUALIFY (the source defines scope, not complete operational proof).

**Per-point positions.** S-001: V2 (95). C-001: V2 (96; guard-body omission proven). C-002: both (92). C-003: V1 (96). C-004: V1 (97; precise omission, wrong grade). C-005: V2 (97). C-006: V2 (96). C-007: V1 (99). C-008: neither (96; a single verdict line satisfies both). C-009: both (88). C-010: V1 (96). C-011: V2 (99). X-001: V2 (98). X-002: neither (97; review warning, not a plan deviation). A-001: neither (99). A-003: V2 (98). A-004: neither (97).
X-001 final grades: V1 F4 = Blocking (Missing); V2 F1 = Blocking (Missing).

## Round 1 convergence check (orchestrator)
Agreement on the winning side or on substance, per point: S-001 no (both vs V2); C-001 no (advocate 2 disputes the Blocking grade of V1 F1 as overstated); C-002 yes (V1 F2 survives); C-003 yes; C-004 yes; C-005 yes; C-006 yes; C-007 yes; C-008 no (V1 vs neither); C-009 yes; C-010 yes; C-011 yes; X-001 yes; X-002 yes (both: not a plan deviation); A-001 yes (both QUALIFY); A-003 yes (both ACCEPT); A-004 yes (both QUALIFY).
Agreed 14 of 17 = 0.8235, at or above the 0.80 threshold. The stable-majority rule needs two consecutive rounds, so Round 2 runs. Taxonomy coverage after Round 1: L1 (S-001, C-007, C-009, C-011), L2 (C-005, C-006, C-008, X-002), L3 (C-001 to C-004, C-010, X-001, A-points): all three levels covered.
Open for Round 2: S-001, C-001 (the grade of variant 1 F1), C-008 (variant 1 F5), plus the plan-level item buried in X-002 (source.md:67 exclusions versus plan:23) and the shared-assumption A-004 follow-up (which commands are "mutating").


## Round 2: Rebuttals
Sequential: advocate 1 first, then advocate 2 after reading advocate 1's rebuttal and the Round 1 transcript.

### Variant 1 Advocate (opus class), Round 2 rebuttal

**Responses to criticisms**
- F1 "unpassable" (criticism right): plan:42 already requires `env -i` on every executable orca command except the labelled live reads, so the help citation (plan:31) can carry it, and plan:36 does not force a label and a live command onto one line. A correct document can pass. What remains true: the line rule at plan:60 also scans prose lines (the source's "`orca serve` exits 3", source.md:17) and, if it matches substrings, "Observation" or "observe" lines, so a careful writer has to reword. The repo's `_fenced_lines` (tests/docs/test_release_procedure.py:55-65) removes that friction. This is a real defect, but no acceptance outcome is forced wrong.
- F5 (criticism right): "its first `Verdict:` line" (plan:52) does not permit a second one, and one header line satisfies both plan:52 and plan:71. The "How to fill this in" section (plan:49) can say "set the verdict" without the `Verdict:` token. The conflict is not established; it is a Note at most.
- F6 (criticism right): plan:29 says "Take every fact from source sections ... Isolation design", and that section includes "by the pid printed at start" (source.md:31). The shorter bullet at plan:37 does not revoke it. F6 becomes a Note (wording).
- F4 grade: agreed, Blocking (Missing), the same grade as variant 2 F1. Both halves of the source.md:60 sentence are reduced to presence checks at plan:40,60.

**Concessions.** Variant 1 F1 is Medium, not Blocking. F5 and F6 are Notes. Variant 2 F1 is the stronger finding on C-001.

**Updated positions**
- S-001: superior = both; layout is not graded; confidence 60.
- C-001: superior = both, variant 2 leads. Variant 2 F1 is Blocking (Missing): the guard commands at plan:34 are untested (plan:40,60,82). Variant 1 F1 is Medium: prose and substring false positives are real but passable by rewording, and nothing named rests on the line rule failing. Confidence 75.
- C-008: superior = neither; variant 1 F5 becomes a Note; confidence 75.
- Plan-level item (source.md:67 exclusions not restated at plan:23): Medium. A real gap in the plan's Constraints, but no plan step directs a commit, push or upstream action (plan:27-102), and plan:3,14 point to the source, so nothing named rests on the restatement. Not Safety, because following the plan text crosses no boundary. Confidence 65.
- A-004: QUALIFY. The source defines "mutating" in substance: "creates or switches anything" (source.md:29) and "create, switch, close or reset a Run, worker or terminal" (source.md:71). The plan's verb list (plan:60) diverges: it adds `send`, `reply` and `serve`, and leaves out close and the draining `check --ack` (source.md:19). The plan list should be derived from source.md:71 plus source.md:19. This supports variant 1 F2 (Medium) and F3 (Medium). Confidence 70.

### Variant 2 Advocate (haiku class), Round 2 rebuttal

**Responses**
- Variant 1 F1 remains Medium, not Blocking. Task 1 permits the help command to carry the required environment prefix; it adopts source facts, not verbatim prose; and it does not require O5's label and live read on one line. Also, "Observation" does not contain "serve" (the substring claim in variant 1 F1 is wrong for "Observation"; "observe" would contain it). Prose containing "orca serve exits 3" can trigger the checker, but no required wording makes failure unavoidable (plan:29-42, :60).
- Variant 2 F1 remains Blocking (Missing). Task 1 specifies the guard commands at plan:34, but plan:40 does not enumerate either command among the checked literals. Delivering a correct procedure does not deliver the separately required regression check. Source deliverable 3 requires checking the guard step; an empty heading passes the planned assertions (source.md:29,60; plan:40-41,60,82). The same reasoning makes variant 1 F4 Blocking (Missing).
- Variant 1 F2 needs a stronger grade than the earlier Medium. The plan requires the guard before every mutating step, classifies startup as mutating, and requires a running isolated runtime for the guard. Resolving this requires changing the named ordering rule to allow isolated startup before the guard, not merely polishing prose (plan:32-35,60).
- The exclusions restatement gap is a Note. The source still prohibits publication actions; the plan identifies that source and adds no publication step. Copying the exclusions into Constraints would clarify the governing restriction, not change an instructed action (source.md:67; plan:14-23).

**Concessions.** Variant 2 F2 is a Medium warning about incomplete review evidence, not an implementation-plan deviation. I retract any implication that its embedded exclusions observation independently establishes a substantive plan defect. Variant 1 F5 remains Note at most because one verdict header satisfies both requirements; the alleged contradiction should be withdrawn.

**Final positions**
- variant 2 F1: Blocking (Missing), retain; confidence 98
- variant 2 F2: Medium, review-quality warning only; confidence 96
- variant 1 F1: Medium, narrow to possible prose false positives; confidence 96
- variant 1 F4: Blocking (Missing), retain; confidence 98
- variant 1 F2: Blocking (Decision: startup/guard ordering), retain; confidence 91
- variant 1 F3: Medium, incomplete checker rather than instructed live mutation; confidence 95
- variant 1 F5: Note at most, withdraw contradiction claim; confidence 97
- plan-level exclusions gap: Note, restatement only; confidence 95


## Round 2 convergence check (orchestrator)
After Round 2 both advocates name the same side or substance on every point: S-001 (layout not graded), C-001 (V2 F1 Blocking (Missing); V1 F1 Medium), C-002 (V1 F2 survives), C-003, C-004 (V1 F4 raised to Blocking (Missing), merged with V2 F1), C-005 (V2 F2 is a review-quality warning), C-006, C-007, C-008 (V1 F5 a Note), C-009, C-010, C-011, X-001 (both Blocking (Missing)), X-002 (not a plan deviation), A-001, A-003, A-004. Agreed 17 of 17 = 1.00. Two rounds at or above 0.80 (0.8235, 1.00): stable majority.
Grade splits left to the judge: V1 F2 (advocate 1 Medium, advocate 2 Blocking (Decision)) decided Medium; plan-level exclusions gap (advocate 1 Medium, advocate 2 Note) decided Note. Both decisions are recorded in refactor-plan.md.
Advocate behaviour note: advocate 1 conceded three of four criticisms in one step; the judge re-read plan:27-67 and the repo test helper (`_fenced_lines`, tests/docs/test_release_procedure.py:55) before accepting the downgrades, and advocate 2 independently confirmed the "Observation" substring error.

## Round 2.5: Invariant probe
See `invariant-probe.md` (9 entries; HIGH and UNADDRESSED: INV-002, INV-003). The probe gate blocked convergence until the judge wrote remedies for both into refactor-plan.md (R-1, R-2).

## Round 3
Skipped: depth standard.

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|---|---|---|---|
| S-001 | neither (not graded) | 60% | Layout differences are not defects; V2 has the verdict line, V1 the wider coverage |
| C-001 | both; V2 F1 leads | 85% | V2 F1 Blocking (Missing) confirmed at plan:34, :40, :60, :82; V1 F1 Medium after V1 conceded |
| C-002 | V1 | 80% | F2 survives at Medium (judge); source.md:27 and :29 carry the same ordering tension |
| C-003 | V1 | 90% | Both advocates agree; verb list at plan:60 omits `check --ack` (source.md:19) |
| C-004 | V1 (grade raised) | 90% | Merged with V2 F1 as Blocking (Missing); both advocates agree |
| C-005 | V2 | 85% | Matrix gaps real, but a review-quality warning, not a plan change |
| C-006 | V2 | 80% | Seven matcher misses are covered by the plan in other words |
| C-007 | V1 | 95% | Note: "eight steps" lists seven (plan:35) |
| C-008 | neither | 90% | A single `Verdict:` header line satisfies plan:52 and plan:71; F5 is a Note |
| C-009 | both | 85% | Both Notes |
| C-010 | V1 | 85% | Note: the guard has three conditions, a stale literal weakens one |
| C-011 | V2 | 90% | Source itself suggests `tests/skills/` (source.md:60); no finding |
| X-001 | V2 | 90% | Both Blocking (Missing), one root cause |
| X-002 | neither | 90% | V2 F2 reclassified Medium review-quality warning |
| A-001 | neither | 85% | QUALIFY: text checks stand only with fenced scope, non-empty assertion and guard-command assertions |
| A-003 | both | 90% | ACCEPT with consistent application |
| A-004 | neither | 80% | The source defines "mutating" (source.md:29, :71); the plan list diverges (plan:60) |

## Convergence Assessment
- Points resolved: 17 of 17 (winners); two grade splits decided by the judge
- Alignment: 100% (Round 2), 82.35% (Round 1)
- Threshold: 80%
- Status: CONVERGED on diff points; invariant gate resolved by judge remedies (INV-002, INV-003), see invariant-probe.md
- Unresolved points: none
