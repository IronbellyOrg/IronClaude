# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2, plus the Round 2.5 invariant probe (Round 3 not applicable at depth standard)
- Convergence achieved: 100% (25/25; CONVERGED; see the honesty caveat in the Convergence Assessment)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 3 (Mode A; one advocate per input card; current default model, default persona; read-only general-purpose agents)
- Calibrated card confidence (blind, from artifacts/calibration-{1,2,3}.yaml): V1 0.83, V2 0.88, V3 0.88. Identity: requested-pinned for every reviewer; backend and vendor independence unverified; calibrator_diversity degraded.
- Agent failures: none

## Round 1: Advocate Statements

### Variant 1 Advocate (reviewer-1, analyzer)

**Position**: V1 sticks closest to the brief's output contract. It traces the whole chain from load (panel.py:490-502), through hash (579-582), to the assertion. It names the exact failing test and the fixture path, limits the repair with a parsed-equality bound, and correctly gives no post-execution (UC-2) deviation label in a pre-execution (UC-1) review. V1 concedes that V3 explains the mechanism better (:714) and states which other tests are unaffected.

**Steelman of V2**: The only card to run the full-matrix audit (reviewer-2 brief:175); its 48 + 1 = 49 tally is the completeness claim a UC-1 review exists for; it cites plan:44. Critique: the tally repeats brief:10 and calibration-2 says the counts were not independently read; V2 gives no fixture path, no load site, no "only" limit and no preservation rule.

**Steelman of V3**: Best mechanism: :714 writes `sha256_json(tiers)` into every resolution, so one note edit breaks all three pinned values (fixture:2-4); its other-tests claim is true (A-004); it keeps the frozen fixture unchanged, which test:90-91 needs. Critique: it labels the defect "Drift", its other-tests claim has no citation, and it drops the parsed-equality rule.

**Strengths claimed**:
1. Names `test_packaged_tiers_hash_and_resolutions_are_pinned` (test:75) and the full fixture path.
2. Cites the whole chain: panel.py:490-502, then 579-582, then the golden embedding the hash.
3. Repair keeps parsed equality outside the note (mirrors plan:48), so the regeneration permission cannot be used to slip in data changes.
4. No deviation category is correct: brief:129 has no slot; the taxonomy is UC-2; source.md:51 requires the edit, so the plan does not drift from its spec.
5. States that the optional suggestions do not block (brief:23).

**Weaknesses identified in others**:
1. V2 and V3 call it "Drift (plan omission)"; it is a deliverability gap, not a divergence from source.md.
2. V2: no path, no "only", no preservation rule; its count is anchored to the brief.
3. V3: uncited blast-radius claim, no 579-582, drops parsed equality.

**Concessions**: no :714; no plan:44; does not account for the two Planned rows in its slice (brief:126-127); its repair sentence follows brief:19; it never states the correct classification of the repair (Necessary deviation).

**Shared assumptions**:
- A-003: ACCEPT
- A-005: ACCEPT (cite source.md:51)
- A-006: QUALIFY (a Necessary deviation from plan:22 that the plan must record)
- A-007: REJECT (policy_sha256 changes by design; disclose it)
- A-008: QUALIFY (#926 must regenerate again)
- A-009: ACCEPT (Decision fits: a plan constraint must be amended)
- A-010: REJECT (anchored; independent value lies only in citations added beyond the brief)

**Per-point positions (R1)**:

| Point | Position |
|---|---|
| S-001 | V1 |
| S-002 | V3 |
| S-003 | equal |
| C-001 | equal |
| C-002 | none: plan coverage gap; the repair is a Necessary deviation |
| C-003 | V2 = V3 |
| C-004 | V3 |
| C-005 | V1 |
| C-006 | V3 |
| C-007 | V1 = V3 |
| C-008 | V3 |
| C-009 | V1 = V3 |
| C-010 | none: V1 parsed equality plus V3 frozen fixture and behavior |
| C-011 | equal |
| C-012 | V3 |
| C-013 | equal |
| C-014 | V3 |
| C-015 | V1 = V3 |
| A-003 | none: cite the baseline log |
| A-005 | none: cite source.md:51 |
| A-006 | none: Necessary deviation from plan:22 |
| A-007 | none: disclose the policy_sha256 change |
| A-008 | none: note #926's re-regeneration |
| A-009 | equal (Decision) |
| A-010 | V3 |

### Variant 2 Advocate (reviewer-2, qa)

**Position**: V2 is the only card whose brief asked for the full 49-row audit (reviewer-2 brief:175), so it alone can back "B-001 is the only blocker", and its plan citations (22, 44, 49) are complete. Its mechanism, fixture naming, repair limits and "Drift" label are weaker and should be replaced in the merge.

**Steelman of V1**: The most actionable repair (test name, full path, "only", parsed equality matching plan:48). Leaving out a deviation class is defensible because the taxonomy is UC-2 (deviation-taxonomy.md:3). Critique: omits plan:44 and :714; coverage limited to its slice.

**Steelman of V3**: The best causal chain (:714, three entries at fixture:2-4, frozen fixture kept for test:90-91). Critique: uncited other-tests claim; same Drift mislabel; slice-limited coverage.

**Strengths claimed**:
1. Coverage completeness: all 49 rows audited, no requirement-bearing span missing; agrees with coverage-card:115 ("0 truly unmapped").
2. Complete plan citations, including plan:44.
3. The affected action names the real conflict (deliver the clarification and keep the existing checks; source.md:51 requires the note).
4. Separates lexical misses from real gaps (coverage-card:108, :115).
5. Honest inferred status.

**Weaknesses identified in others**: V1 omits plan:44 and :714 and has no classification slot; V3's other-tests claim is uncited and it omits 579-582; V1 and V3 cannot support "no other blocker" beyond their slices.

**Concessions**:
1. "Drift (plan omission)" is wrong (deviation-taxonomy.md:58: Drift is a change that has already happened); it is a coverage gap (INF-048 PARTIAL, coverage-card:170).
2. No fixture path.
3. The thinnest mechanism.
4. The repair is weaker than its own brief (dropped "only" and the preservation clause from brief-2:19).
5. The 48/1 tally hides three PARTIAL rows (INF-024, INF-048, INF-049; coverage-card:115), and INF-024 is a real Note-level gap (coverage-card:146). The tally repeats brief-2:10.

**Shared assumptions**:
- A-003: ACCEPT (also coverage-card:203: the T1 run recomputed the hash with an appended note sentence and it differs)
- A-005: ACCEPT
- A-006: QUALIFY (an authorized amendment of plan:22)
- A-007: REJECT (disclose)
- A-008: QUALIFY
- A-009: QUALIFY (Blocking holds; "Missing" fits better than "Decision": brief-2:171 and source.md:52 say continue without a scope pause)
- A-010: REJECT

**Per-point positions (R1)**:

| Point | Position |
|---|---|
| S-001 | none: keep the slot, fill it with the C-002 answer |
| S-002 | V3 |
| S-003 | equal |
| C-001 | equal |
| C-002 | none: coverage gap; running the plan unrepaired would produce a Regression (deviation-taxonomy.md:79); the repair is an authorized plan amendment |
| C-003 | V2 = V3 |
| C-004 | V3 |
| C-005 | V1 |
| C-006 | V3 |
| C-007 | V1 = V3 |
| C-008 | V3 |
| C-009 | V1 = V3 |
| C-010 | none: V1 plus V3 |
| C-011 | equal |
| C-012 | V2 |
| C-013 | equal |
| C-014 | V3 |
| C-015 | V2 |
| A-003 | none: cite the baseline log and coverage-card:203 |
| A-005 | none: cite source.md:51 |
| A-006 | none: authorized amendment of plan:22 |
| A-007 | none: disclose |
| A-008 | none: note #926 |
| A-009 | none: Blocking (Missing) |
| A-010 | none: treat as anchored |

### Variant 3 Advocate (reviewer-3, refactorer)

**Position**: V3 traces the failure most completely, with each step checked against the code: :714 puts the hash inside every resolution, and fixture:2-4 holds three entries. It limits the repair most tightly: only the packaged golden is regenerated and the frozen fixture stays. Its "Drift" label is wrong and should be dropped.

**Steelman of V1**: The full chain from load to hash to assertion; names test:75; its parsed-equality condition is the one plan:48 checks; it makes no unsupported taxonomy claim. Critique: no :714, no plan:44, no other-tests statement.

**Steelman of V2**: Answers the coverage question head-on (49/48/1); cites plan:44. Critique: the tally repeats brief:10 and was not re-audited; no path; the repair has no bound.

**Strengths claimed**:
1. :714 explains why both resolution strings break (not in its brief).
2. Three hash entries size the regeneration.
3. Keeping the frozen fixture protects test:90-91 and the exclusion golden.
4. The other-tests claim holds (Grep; test_review_panel.py:308 checks length only; seeds come from run_id, panel.py:626-630).

**Weaknesses identified in others**: V1 never shows why the resolutions break; V2's unbounded repair does not stop an executor from regenerating the frozen fixture; neither says which other tests break.

**Concessions**:
1. "Drift" is wrong (Drift is a change that has already happened); this is a plan coverage gap; once plan:22 is amended the regeneration is an Authorized expansion.
2. The other-tests claim had no citation.
3. "Panel behavior unchanged" holds for selection only; the emitted hash changes and feeds policy_sha256 (manifest.py:97-106).
4. Omits 579-582, the test name and source.md:51; the repair wording mirrors brief:19.

**Shared assumptions**:
- A-003: ACCEPT
- A-005: ACCEPT
- A-006: QUALIFY (amend plan:22 explicitly)
- A-007: REJECT (disclose; manifest.py:432-448)
- A-008: QUALIFY (#926 breaks it again; label the test a targeted check, not #926's)
- A-009: QUALIFY (Blocking holds; Decision fits because the fix amends a stated constraint)
- A-010: REJECT

**Per-point positions (R1)**:

| Point | Position |
|---|---|
| S-001 | none: slot reading "plan coverage gap" |
| S-002 | V3 |
| S-003 | equal |
| C-001 | equal |
| C-002 | none: plan coverage gap; the repair is Authorized once plan:22 is amended |
| C-003 | V2 = V3 |
| C-004 | V3 (add V1's 579-582) |
| C-005 | V1 |
| C-006 | V3 |
| C-007 | V1 = V3 |
| C-008 | V3 |
| C-009 | V1 = V3 |
| C-010 | none: V1 plus V3 |
| C-011 | equal |
| C-012 | V3 |
| C-013 | equal |
| C-014 | V1 |
| C-015 | equal |
| A-003 | none: cite the log |
| A-005 | none: cite source.md:51 |
| A-006 | none: amend plan:22 explicitly |
| A-007 | none: disclose |
| A-008 | none: note #926 |
| A-009 | equal |
| A-010 | none: anchored |

### Omission check (Round 1)
Each advocate answered A-003, A-005, A-006, A-007, A-008, A-009 and A-010. No [OMISSION] flags.

### Orchestrator evidence check of new Round 1 citations (factual, no position taken)

All confirmed by direct read:
- coverage-card.md:115: 39 covered, 10 accounted otherwise, 0 truly unmapped; three partial rows INF-024, INF-048, INF-049.
- coverage-card.md:146: INF-024 PARTIAL (N-001).
- coverage-card.md:170: INF-048 PARTIAL (B-001).
- coverage-card.md:203: the T1 run recomputed the hash read-only; HEAD equals the golden `97740ba4eb18...`; with one sentence appended to the gateway note the hash is `43271a6fb16c...`.
- deviation-taxonomy.md:3: the taxonomy is a reference for Wave 1B (UC-2) and Wave 5 synthesis.
- deviation-taxonomy.md:58: Drift is a change that has already happened.
- deviation-taxonomy.md:79: a previously passing test failing after the diff is a Regression signal.
- reflect SKILL.md:1031: Authorized expansion definition.
- source.md:52: continue without an open-scope pause.
- manifest.py:97-106, :432-448 and panel.py:626-630 were read by advocates; manifest lines also confirmed by the orchestrator.

## Round 2: Rebuttals

### Variant 1 Rebuttal

**Response to criticisms**:
1. Missing :714: conceded; C-004 and C-006 go to V3, with V1's 490-502 and 579-582 added.
2. Missing plan:44: conceded (Low).
3. No other-tests statement: conceded; V3's claim holds (A-004).
4. No deviation-class slot: rejected for deviation classes. UC-1 outputs a coverage matrix, compliance grade and gap registry (reflect SKILL.md:39); the taxonomy serves UC-2 (deviation-taxonomy.md:3); Drift requires work that has already happened (:58); brief:129 has no slot. A tag that is not a taxonomy class ("plan coverage gap") is acceptable.
5. Slice-limited coverage: conceded.
6. Its own R1 label "Necessary deviation" for the repair: withdrawn. Necessary deviation is a constraint "discovered during execution", not pre-authorized (SKILL.md:1045). A pre-execution plan amendment through the surgical route creates the added task item before any code change, which is the Authorized-expansion detection signal (SKILL.md:1035). V1 now adopts V3's label.

**Updated assessment**:
- V2: the full-matrix audit is its brief's alone, and "one blocking gap" holds (B-001 is the only Blocking finding, coverage-card:199-247). But "48 accounted" hides INF-024 and INF-049 PARTIAL. The tally echoes brief:10, and calibration-2 says the counts were not independently read. V2's forward-looking Regression label is correct (deviation-taxonomy.md:74, :79, :106). Its "Missing over Decision" argument confuses the grade with an owner pause.
- V3: the best mechanism and the tightest bound; its repair label is correct.

**New evidence**:
- A-009: reflect-reviewer.md:119 defines Decision as correcting the text changing a named acceptance check or constraint (plan:22, :49). V1 cites :124 as a Decision analogue.
- remediation.md:11: Decision and Missing count the same, so the route does not change.
- A-006 precedent: commit 496664ed2 for #915 changed the JSON (1 line) and this golden (3 lines) together (coverage-card:203); the coverage-card fix (:205) bounds the regeneration to three lines and keeps the parsed-only check.
- A-010: coverage-card:203-204 already holds 579-582, :714 and the test name. Only V1's 490-502, V3's frozen-fixture rule and V3's three-entry count are in neither the briefs nor the coverage card.
- A-003: baseline log:9 shows one test of that file (14 defined) passed without naming it, so A-003 also needs coverage-card:203.

**Final per-point positions (R2)** (changed from R1 marked *):

| Point | Position |
|---|---|
| S-001* | none: V1 label plus a non-taxonomy tag "plan coverage gap (INF-048 PARTIAL)" |
| S-002 | V3 |
| S-003 | equal |
| C-001 | equal |
| C-002* | none: plan coverage gap, no deviation class in a UC-1 card; an unrepaired run would be a Regression; the repair is an Authorized expansion once plan:22 and :49 are amended |
| C-003 | V2 = V3 |
| C-004 | V3 (plus V1's 579-582) |
| C-005 | V1 |
| C-006 | V3 |
| C-007 | V1 = V3 |
| C-008 | V3 |
| C-009 | V1 = V3 |
| C-010 | none: V1 parsed equality plus V3 frozen fixture plus the three-line bound (coverage-card:205) |
| C-011 | equal |
| C-012* | none: V3 slice statement plus a whole-matrix line cited to coverage-card:115 |
| C-013 | equal |
| C-014 | V3 |
| C-015* | equal |
| A-003* | none: cite the log and coverage-card:203 |
| A-005 | none: cite source.md:51 |
| A-006* | none: amend plan:22 and :49, which makes it an Authorized expansion; cite the #915 precedent |
| A-007 | none: disclose policy_sha256 |
| A-008 | none: note #926 |
| A-009 | equal (Decision) |
| A-010* | none: anchored; credit only 490-502, the frozen-fixture rule and the three-entry count |

**Orchestrator evidence check (factual)**:
- Confirmed:
  - coverage-card:171 (INF-049 PARTIAL, mostly out of plan)
  - coverage-card:205 (three-line bound, keeps the parsed-only check)
  - reflect SKILL.md:1035, :1045
  - workflow refs/remediation.md:3, :11 (all Blocking subtypes counted alike)
  - the test file defines 14 tests
  - the baseline log line 9 shows one dot for that file and names no test
- Correction: reflect-reviewer.md:124 (Broken plan check) reads "grade it `Blocking (Decision):`, or `Blocking (Missing):` when a step the plan leaves out is the cause". It names Missing for the omitted-step case and places the finding in the Deviations table. This is put to the remaining rebuttals.

### Variant 2 Rebuttal

**Response to criticisms**:
1. Drift label: the concession is kept (deviation-taxonomy.md:58).
2. No path, thin mechanism, unbounded repair: all conceded.
3. The 48 + 1 tally is anchored to brief:10, was not independently read (calibration-2.yaml:12) and hides three PARTIAL rows: conceded. One part stands: only reviewer-2.md:175 asked for a whole-matrix audit. The merge should carry a corrected whole-matrix line, not V2's numbers.
4. "Missing over Decision confuses the grade with an owner pause": conceded; source.md:52 governs pauses, not grades.

**Updated assessment**: V1's Round 2 is correct on S-001, C-002, C-010, C-012 and A-006; V2 converges with it. Correction to V1 on A-010: V3's three-entry count is already in the coverage card. V3 has the best mechanism and the tightest bound; its Drift label is conceded; its other-tests claim is now backed by A-004.

**New evidence**:
- Every brief names coverage-card.md at line 10, so the independence test is the same for all cards.
- A-010: coverage-card:203 ("3 lines in, 3 out") and :205 ("three changed lines") already hold the three-entry count. Neither "frozen" nor "490" appears in the coverage card. Independent additions are therefore only the load range (V1 490-502, V3 490-495) and V3's frozen-fixture rule.
- A-009:
  - reflect-reviewer.md:124 ends "This does not cover a check that is absent ... grade those by the rules above". The pinned test is absent from the plan's checks (plan:49; coverage-card:204), so :119 governs.
  - Under :119, Decision fits: correcting the plan changes a named constraint (plan:22) and an acceptance check (plan:49).
  - Missing needs a step named by the task, template or acceptance criteria, and none names the regeneration.
  - Even under :124, the root cause is the plan's closed file list (coverage-card:204), a plan choice.
  - remediation.md:11 treats both grades alike.
- C-002: taxonomy:96 (an authorized addition that contradicts a spec criterion is a Regression) does not apply. The golden is test data, not the runtime data source.md:26 protects, and its hash change follows from the edit source.md:51 requires. So the repair is an Authorized expansion once plan:22 and :49 are amended.

**Final per-point positions (R2)** (changed from R1 marked *):

| Point | Position |
|---|---|
| S-001* | none: V1 label (matches brief:177) plus the non-taxonomy tag "plan coverage gap (INF-048 PARTIAL)" |
| S-002 | V3 |
| S-003 | equal |
| C-001 | equal |
| C-002* | none: plan coverage gap, no deviation class in a UC-1 card; an unrepaired run would be a Regression; the repair is an Authorized expansion once plan:22 and :49 are amended |
| C-003 | V2 = V3 |
| C-004 | V3 (plus V1's 490-502 and 579-582) |
| C-005 | V1 |
| C-006 | V3 |
| C-007 | V1 = V3 |
| C-008 | V3 |
| C-009 | V1 = V3 |
| C-010* | none: V1 parsed equality plus V3 frozen fixture plus the three-line bound |
| C-011 | equal |
| C-012* | none: V3 slice and other-tests line plus the whole-matrix line "46 fully accounted, 3 PARTIAL (INF-024 Note, INF-048 = F1, INF-049 mostly out of plan), 0 unmapped" (coverage-card:115) |
| C-013 | equal |
| C-014 | V3 |
| C-015* | equal |
| A-003 | none: cite the log and coverage-card:203 |
| A-005 | none: cite source.md:51 |
| A-006* | none: amend plan:22 and :49 (Authorized expansion); cite the #915 precedent |
| A-007 | none: disclose policy_sha256 |
| A-008 | none: note #926 |
| A-009* | equal (Decision, under :119; :124 does not apply) |
| A-010* | none: anchored; only the load range and the frozen-fixture rule are independent |

**Orchestrator evidence check (factual)**: Confirmed:
- reflect-reviewer.md:124 tail ("does not cover a check that is absent ... grade those by the rules above")
- coverage-card:204 (the plan's checks do not run the test; the ways out violate C4 or source.md:51)
- deviation-taxonomy.md:96
- grep of coverage-card.md for "frozen|490" returns 0

### Variant 3 Rebuttal

**Response to criticisms**:
1. Drift label: conceded (deviation-taxonomy.md:58). The calibrator over-scored V3's classification at 0.95 (calibration-3.yaml:7).
2. Uncited other-tests claim: conceded. The claim holds (A-004) but is not independent: coverage-card:203 already says "Nothing else in the repo outside `.dev` references the hash".
3. Drops parsed equality: conceded; adopt V1's rule.
4. Omits 579-582 and source.md:51: conceded.
5. Slice-limited coverage: conceded; V3:15 states it honestly.
6. A-010 three-entry count: conceded; it is already in coverage-card:203/:205. For B-001, V3's only independent additions are the load range and the frozen-fixture rule.

**Updated assessment**:
- V1 has the best label (no taxonomy class), the test name and parsed equality, and was right to withdraw "Necessary deviation" (deviation-taxonomy.md:42); its Round 2 over-credited V3 on A-010.
- V2's A-009 reading is correct (:124 excludes absent checks, so :119 governs). Its pathless "the golden fixture" is the riskiest wording, because two goldens exist. Its whole-matrix line needs a correction.

**New evidence**:
- Two golden files exist: test_review_panel_exclusion.py:24 loads the frozen tier file, and :54 loads `panel-golden-default-live7.json` (the frozen golden); test:5-6 names both. An unbounded "regenerate the golden" could hit the wrong one, and overwriting the frozen tier file breaks test:91. So the full path and the frozen-fixture rule are load-bearing.
- `sha256_json` hashes the parsed object with sorted keys (panel.py:579-582), so byte formatting cannot change the hash. That confirms V3's plan:22 wording point as Note-grade and parsed equality (plan:48) as the right check. The coverage card never raises the byte/parsed point, so this Note is independent.
- Correction to V2's whole-matrix line: four COVERED rows carry Medium findings (coverage-card:133, :158, :160, :166; M-001, M-002). Read "46 accounted, 4 of them with Medium findings", attributed to coverage-card:115 and not re-audited.
- A-009: source.md:51 names "targeted model-policy and documentation-related tests", so Missing would fit the test-run half, not the regeneration. Decision covers both halves.
- Why amend before execution: a Necessary deviation requires no spec contradiction (:49), and plan:22 is a plan constraint. Without the amendment the outcome depends on the executor: regenerating with a stated reason is Necessary, leaving the test red is a Regression (:79). Amending plan:22 and :49 first makes it an Authorized expansion (:28, :32).

**Final per-point positions (R2)** (changed from R1 marked *):

| Point | Position |
|---|---|
| S-001* | none: V1 label plus the non-taxonomy tag "plan coverage gap (INF-048 PARTIAL)" |
| S-002 | V3 |
| S-003 | equal |
| C-001 | equal |
| C-002* | none: plan coverage gap, no deviation class in a UC-1 card; an unrepaired run would be a Regression; the repair is an Authorized expansion once plan:22 and :49 are amended |
| C-003 | V2 = V3 |
| C-004 | V3 (plus V1's 490-502 and 579-582) |
| C-005 | V1 |
| C-006 | V3 |
| C-007 | V1 = V3 |
| C-008 | V3 |
| C-009 | V1 = V3 |
| C-010* | none: V1 parsed equality plus the frozen tier file and frozen golden kept unchanged (test:90-91; exclusion:24, :54) plus the three-line bound |
| C-011 | equal |
| C-012* | none: V3 slice and other-tests line plus a whole-matrix line attributed to coverage-card:115 noting the four M-001/M-002 rows |
| C-013 | equal |
| C-014* | V3 |
| C-015 | equal |
| A-003* | none: cite the log and coverage-card:203 |
| A-005 | none: cite source.md:51 |
| A-006* | none: amend plan:22 and :49 before execution (Authorized expansion); cite the #915 precedent |
| A-007 | none: disclose policy_sha256 |
| A-008 | none: note #926 |
| A-009 | equal (Decision, under :119) |
| A-010* | none: anchored; only the load range and the frozen-fixture rule are independent |

**Orchestrator evidence check (factual)**: Confirmed:
- test_review_panel_exclusion.py:24 and :54
- coverage-card:133, :158, :160, :166 (COVERED rows that see M-001 or M-002)
- coverage-card:203 ("Nothing else in the repo outside `.dev` references the hash")
- deviation-taxonomy.md:28, :32, :42, :49

### Round 2 convergence check (orchestrator; computed from the Round 2 final tables)

- Points: 25 (S 3, C 15, X 0, A 7).
- Agreed: 25. That is 24 unanimous, plus A-010 by 2/3 majority: V2 and V3 hold that only the load range and the frozen-fixture rule are independent; V1's Round 2 table also credited the three-entry count, before V2's grep evidence showed that count in coverage-card:203/:205.
- Diff-point agreement: 25/25 = 1.00, against a threshold of 0.80.
- Taxonomy coverage gate (auto-tag priority L3 > L2 > L1; default L2):
  - L1: S-002, S-003, C-014
  - L2: S-001, C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-011, C-012, C-013, C-015, A-005, A-010
  - L3: C-006 (invariant), C-009 (boundary), C-010 (invariant), A-003 (state), A-006 (boundary), A-007 (state/transition), A-008 (concurrency/ordering), A-009 (guard)
  - All three levels are covered, so no forced round.
- The invariant-probe gate (Round 2.5) is still to run. Convergence is not declared until it passes.
- Caveat recorded for honesty: all three advocates ran on the same current default model, and several unanimous answers are syntheses ("none: ...") close to the impacts the diff analysis proposed. High agreement here means advocates on one model agreed under shared framing. It is not proof from independent judges.

## Round 2.5: Invariant Probe

See invariant-probe.md. 11 findings: 0 HIGH UNADDRESSED; 2 MEDIUM UNADDRESSED (INV-001, INV-004) as warnings; invariant gate PASS.

## Round 3

Skipped: depth=standard.

## Scoring Matrix

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|-----------------|
| S-001 | L2 | V1 (label form) plus synthesized non-taxonomy tag | 95% | V2 and V3 conceded Drift; all agree on V1's label plus "plan coverage gap (INF-048 PARTIAL)" |
| S-002 | L1 | V3 | 90% | Unanimous: a separate note keeps the blocker clean (it needs a label; see T5) |
| S-003 | L1 | equal | 90% | By design |
| C-001 | L2 | equal | 95% | Identical HIGH, Blocking (Decision) |
| C-002 | L2 | none (synthesis) | 95% | Plan coverage gap with no class in a UC-1 card; an unrepaired run would be a Regression (taxonomy:79); the repair is an Authorized expansion once plan:22 and :49 are amended (taxonomy:28, :32); V2 and V3 conceded |
| C-003 | L2 | V2 = V3 | 90% | Both cite plan:44; V1 conceded |
| C-004 | L2 | V3, plus V1's 490-502 and 579-582 | 95% | :714 explains why the resolution strings break; V1 conceded |
| C-005 | L2 | V1 | 90% | Only card naming the test function (test:75) |
| C-006 | L3 | V3 | 95% | Fullest chain to the embedded hash; V1 conceded |
| C-007 | L2 | V1 = V3 | 95% | Full path; V2 conceded; two goldens exist (exclusion:54) |
| C-008 | L2 | V3 | 85% | Three entries verified (fixture:2-4); not independent of coverage-card:203/:205 |
| C-009 | L3 | V1 = V3 | 95% | "only" plus a named file; V2 conceded |
| C-010 | L3 | none (synthesis) | 95% | V1 parsed equality, plus V3's frozen tier file and frozen golden unchanged, plus the three-line bound (coverage-card:205) |
| C-011 | L2 | equal | 95% | All FAIL |
| C-012 | L2 | none (synthesis) | 85% | V3 slice and other-tests line, plus a whole-matrix line cited to coverage-card:115 (with V3's M-001/M-002 correction); not re-audited |
| C-013 | L2 | equal | 95% | All honestly inferred |
| C-014 | L1 | V3 | 85% | The byte/parsed Note is independent (absent from the coverage card); V1's note restates brief:23 |
| C-015 | L2 | equal | 90% | Same action in substance |
| A-003 | L3 | none: cite baseline log and coverage-card:203 | 90% | The log does not name the test; coverage-card:203 shows HEAD hash = golden and a differing hash after a note append |
| A-005 | L2 | none: cite source.md:51 | 95% | No card cited the spec |
| A-006 | L3 | none: amend plan:22 and :49 before execution; cite the #915 precedent | 95% | Authorized expansion once amended |
| A-007 | L3 | none: disclose policy_sha256 change | 95% | manifest.py:97-106, :432-448 |
| A-008 | L3 | none: note #926 must regenerate again; this test is a targeted check | 90% | 922.md:15, :34 |
| A-009 | L3 | equal (Blocking (Decision)) | 90% | reflect-reviewer.md:119 governs (:124 excludes absent checks); remediation.md:11 treats subtypes alike |
| A-010 | L2 | none: anchored | 75% | Majority (V2, V3): only the load range and the frozen-fixture rule are independent of briefs and coverage card |

Points won (outright 1, tie 0.5):
- V1 3.0 (S-001, C-005; ties C-007, C-009)
- V2 0.5 (tie C-003)
- V3 6.5 (S-002, C-004, C-006, C-008, C-014; ties C-003, C-007, C-009)

Counting ties as 1 gives V1 4, V2 1, V3 8, the same order.

## Convergence Assessment
- Points resolved: 25 of 25
- Alignment: 100%
- Threshold: 80%
- Taxonomy coverage gate: PASS (L1 3, L2 14, L3 8)
- Invariant-probe gate: PASS (0 HIGH UNADDRESSED; MEDIUM warnings INV-001, INV-004)
- Status: CONVERGED
- Termination: max rounds for depth=standard (2) reached with all gates passing. 24 points unanimous, A-010 by majority.
- Unresolved points: none
- Honesty caveat: the three advocates ran on one model, the current default. Several agreed answers are syntheses close to the diff analysis's proposed impacts. The cards' shared blocking finding was pre-seeded in all three briefs (A-010). Convergence 1.00 measures agreement among those advocates under that framing. It does not show independent judges, verified backend diversity (identity requested-pinned), or an observed test failure. The post-edit failure rests on code reading plus the T1 hash recomputation at coverage-card:203.
