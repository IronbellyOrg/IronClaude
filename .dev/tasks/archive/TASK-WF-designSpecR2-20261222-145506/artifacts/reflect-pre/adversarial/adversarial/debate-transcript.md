# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (Round 1 parallel, Round 2 sequential) plus Round 2.5 (invariant probe); Round 3 skipped (depth=standard)
- Convergence achieved: 100% of diff points (24 of 24 agreed after Round 2; 21 of 24 agreed after Round 1 alone)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (advocate for V1 = reviewer 1's card; advocate for V2 = reviewer 2's card), both `general-purpose` agents (the skill names no dedicated advocate agent type)
- Fault-finder: 1 (`general-purpose`, Round 2.5; `debate-orchestrator` role was played by the executor of this run)
- Taxonomy levels: L1 surface, L2 structural, L3 state mechanics and guards; all three covered by debated points (L1: S-001, S-002, S-005, S-006, C-005, C-006, X-001, X-003, X-004; L2: S-003, S-004, S-007, C-003, C-004, C-007, A-002, A-006; L3: C-001, C-002, X-002, X-005, A-003, A-004, A-005); no forced round was needed
- Calibration weighting: both advocates were told to weight the debate by the blind-calibration blocks at the end of each card (V1 card 0.77, findings F1 0.90, F2 0.70, F3 0.85, F4 0.15; V2 card 0.72, findings F1 0.85, F2 0.80, F3 0.70). V1's F4 (calibrated 0.15) was withdrawn by its own advocate and rejected by both.
- Round files (full text below, copied unchanged from `debate/`): `debate/round-1-advocate-1.md`, `debate/round-1-advocate-2.md`, `debate/round-2-advocate-1.md`, `debate/round-2-advocate-2.md`; probe: `invariant-probe.md`


## Round 1: Advocate Statements

### Round 1 advocate for V1 (reviewer 1, analyzer)

#### Position summary
V1 finds the two defects the plan most depends on (the gate that cannot pass, F1, and the acceptance sentence that cannot be shown, F2); V2 finds only the first of them. V2 is better on line-number accuracy and on not producing a false finding. V1's net coverage of blocking defects is larger.

#### Steelman of V2
V2's strongest case: it gives an explicit FAIL verdict, and its citations (plan 240-243, 253-258, 186-196) are all right. It states for each finding what correcting it changes (the blocking rule's test) and marks F2 and F3 as non-blocking. It finds two real defects V1 missed: Task 12 lists `Depends on: Task 11, Task 7` but needs all 28 items, which include the templates of Tasks 8-10 (C-003, plan 186-196), and the coverage matrix has only INF-031 to INF-035 for source lines 118-119 (C-004). It also avoids V1's false F4. For F1 it adds that the gate timing must move ("when the passing-test gate runs"), which is true: the gate at plan line 243 sits before the fixture work of Task 17. This is a tighter, lower-noise card.

#### Strengths claimed (V1)
1. F1 is the highest-value finding and V1 gives the full mechanism. Plan line 243 says `uv run pytest tests/skills/test_issue_prepare.py -q` "still passes"; plan 253 says "change or remove no existing test"; plan 258 says "no removed assertion line". Tests at `test_issue_prepare.py:1025-1033`, `1052-1062`, `1079-1089`, `1152-1159` assert whole `lines == [...]` lists with no `Project Priority` or `Priority check` row. V1 names all four, explains the fake World has no `priorityField` before Task 17, and offers two repairs. V2 names two of the four (1025-1062).
2. F2 (C-002, X-005) is true and V2 has no counterpart. Plan line 40 says the mutation items show every message except two; the mutation list (plan 61) names no row for `Acceptance Criteria is not after Priority` (source.md:63, 76). A `layout_problems` that never emits it passes all 28 items.
3. F3 is true: `issue_criteria.py:74` is `_FENCE`, 75 `_ATX`, 76 `_BOLD_LINE`. Minor but correct.
4. Consistent encoding: prose and block agree on blocking and minor (S-004); V2's F2 and F3 say "Medium" in prose and `MAJOR` in the block.
5. The 14-bullet "checked and found true" list (S-006) lets the next reader skip ground already covered; the "Not verified" paragraph names the 9-failed/19-passed prediction and the 20,000-character check as stop-rule risks (C-007).
6. Highest calibrated confidence on the finding both cards share (F1 0.90 against V2's 0.85) and a higher card score (0.77 against 0.72).

#### Weaknesses identified (V2)
1. Misses F2/C-002 while saying it checked "acceptance checks". An unshown required message (L4b) is an acceptance-check defect (blocking by rule 5).
2. Its F1 cites only 1025-1062, so the repair brief covers two of four affected tests (1079-1089 and 1152-1159 are unlisted); its repair text ("explicit updates to existing expectations and earlier test-fixture changes") is vaguer than V1's.
3. F3's claim "Tasks 16-17 carry them" is false for case-insensitive option matching: plan line 240 says only "a value missing from its options gives `option not found`". The claim is true for read-back, the `priority check` line and mismatch-to-partial. (Mitigation I concede to V2's side: `issue_prepare.py:1285` already maps the typed word through `PRIORITY_WORDS` to `High`, so the gap bites only if the Project's option names differ in case, which source.md:112 says was never read.)
4. Severity encoding is inconsistent (S-004, X-003) and the labels "Decision" and "consumer-unknown" are not the four taxonomy words; "Drift" for a plan-internal defect is a stretch (S-007).
5. No quote fields on any citation, one-sentence coverage statement (S-005, S-006), and an unidentifiable self-report ("ChatGPT; exact runtime model identifier unavailable").

#### Concessions (V1)
- F4 is false: Task 20 (plan line 290) names `done-check.md` as a lead (C-006, X-001). Calibrated 0.15.
- Four plan line ranges are wrong in F1, F2, F3 (calibrator: 55, 76, 97, 69; real: 24, 40, 61, 34), so its opening claim that "almost every ... line ... exists exactly as quoted" overstates (X-004).
- No explicit PASS or FAIL word (S-003).
- F2 does not say how `layout_problems` behaves when `## Priority` (mutation 7) or `## Acceptance Criteria` (mutation 1) is absent; L4b may fire there.
- V1 missed C-003 and C-004, and (with V2) `test_a_run_with_every_item_stays_inside_the_call_budget` (`test_issue_prepare.py:1180-1189`), which also breaks (A-003).
- Its self-report identity (`claude-gw-tier1b`) differs from its header (`claude-sonnet-5-5`).

#### Shared assumptions
- A-002: ACCEPT. I re-read plan 238-262, source.md 114-121 and test 1176-1191 today; they match what both cards quote.
- A-003: REJECT. The four exact-list tests are not the whole breakage: lines 1185-1188 assert `prepare: complete`, the 30-call budget and a `--priority` result, and fail before Task 17 extends the World.
- A-004: QUALIFY. It is a local plan edit, not an owner decision, because "change or remove no existing test" is the plan's own wording (source.md:46 asks only for new cases), but the edit must relax plan lines 24 and 258 and move the gate; V2's "Decision" label overstates and V1's "plan edit" understates.
- A-005: QUALIFY. Nothing named rests on it, since the plan reports `field not found` and `option not found` and never creates them; it matters only for C-004's case-insensitivity.
- A-006: ACCEPT. It is the caller's rule and I apply it below.

#### Vote table
| Point | Superior or true position | Confidence | One-line evidence |
|---|---|---|---|
| S-001 | NEITHER | 55 | V1 header says sonnet, self-report says gateway tier1b; V2 says haiku, self-report says ChatGPT |
| S-002 | V1 | 65 | 3 of V1's 4 findings hold; V2's 3 hold with F3 partly wrong |
| S-003 | V2 | 70 | V2 opens "FAIL"; V1 has no verdict word |
| S-004 | V1 | 80 | V2 F2 and F3 prose "Medium" against block `MAJOR` |
| S-005 | V2 | 65 | V2 plan ranges right but no quotes; V1 quotes but four ranges wrong (calibrator citation grounding 0.90 against 0.72) |
| S-006 | V1 | 70 | 14 verified-true bullets against one sentence |
| S-007 | NEITHER | 55 | V1 gives none; V2's labels are not the taxonomy words |
| C-001 | V1 | 85 | Both true; V1 names four tests, the World cause and two repairs (plan 243, 253, 258; test 1025-1159) |
| C-002 | V1 | 75 | Plan 40 and 61 show no row for L4b; source.md:76 requires it |
| C-003 | V2 | 85 | Plan 186-188 `Depends on: Task 11, Task 7`; Tasks 8-10 absent |
| C-004 | V2 | 70 | Matrix has INF-031 to 035 only; but its "plan carries them" is false for case-insensitivity |
| C-005 | V1 | 85 | `issue_criteria.py:74` `_FENCE`, 75 `_ATX`, 76 `_BOLD_LINE` |
| C-006 | V2 | 85 | Plan 290 names `done-check.md`; V1's F4 is wrong |
| C-007 | BOTH | 70 | Both disclose nothing was run; plan 67 and 181 hold the predictions |
| X-001 | NEITHER | 85 | V1's claim is false (plan 290); V2 says nothing |
| X-002 | V2 | 65 | Read-back, check line and partial rule are in plan 240; case-insensitivity is not, and matters little (`issue_prepare.py:1285`) |
| X-003 | V1 | 80 | V1's prose and block agree; V2's do not |
| X-004 | V2 | 85 | V1's plan ranges 55, 76, 97, 69 are off; V2's are right |
| X-005 | V1 | 75 | No mutation names L4b (plan 61); V2 silent |
| A-002 | ACCEPT | 80 | Live reads today match both cards' quotes |
| A-003 | REJECT | 85 | `test_issue_prepare.py:1180-1189` also fails and is not an exact-list test |
| A-004 | QUALIFY | 70 | Plan's own wording (source.md:46); needs relaxing plan 24 and 258 and moving the gate |
| A-005 | QUALIFY | 70 | Plan 240 handles missing field and option; only case-insensitivity depends on it |
| A-006 | ACCEPT | 90 | The caller's rule |

#### Severity calls
- C-001: blocking. Task 16's acceptance gate (plan 243) cannot pass under Task 17's rule (plan 253, 258); correcting it changes the gate and the rule.
- C-002: blocking, moderate confidence. Plan line 40 is an acceptance sentence the plan rests on, and the required L4b message (source.md:76) has no test that shows it; the unspecified behaviour under mutations 1 and 7 is the one doubt.
- C-003: Medium. Numeric order runs the tasks correctly; no named decision or check changes, only the declared list.
- C-004: Medium. A coverage-inventory gap; the helper behaviour is carried, and the case-insensitivity gap is small because `ctx.priority` is already canonical.
- C-005: Note. A true statement with a range one line too wide.
- C-006: not a defect (Task 20 names `done-check.md`); at most a Note.

### Round 1 advocate for V2 (reviewer 2, persona qa)

#### Position summary
V2 finds the one defect that decides the plan (the Task 16 gate that cannot pass), gives the right verdict (FAIL), and is the only card to find the Task 12 dependency gap, which is true. V1 is stronger on detail and finds the L4b gap V2 misses; V2 is stronger on locators and on stating a verdict. Neither card is complete.

#### Steelman of V1
V1 is the better-evidenced card. Its F1 names four exact-list tests (`tests/skills/test_issue_prepare.py:1025-1033, 1052-1062, 1079-1089, 1152-1159`), explains the mechanism (the fake World has no `priorityField`, so the new row is `not set ... field not found` and the last line becomes `prepare: partial`), and gives two repairs. Its F2 is a real catch: Task 1 says the eight mutations show every `layout_problems` message except two, yet L4b (`source.md:63`, `source.md:76`, "Acceptance Criteria is not after Priority") appears in no mutation row. Its 14-bullet "checked and true" list lets a reader see the ground covered. Calibrated, F1 0.90, F2 0.70, F3 0.85, card 0.77 beats V2's 0.72.

#### Strengths claimed (V2)
1. F1 is the same blocking defect, with correct plan ranges. Plan lines 243 ("still passes before the new tests of Task 17"), 253 ("change or remove no existing test") and 258 ("no removed assertion line") are exactly what V2 cites (240-243, 253-258). Calibrator: "F1 holds", 0.85. V1's plan ranges for the same claim (55, 76, 97, 69) are wrong (X-004).
2. F2 (Task 12 dependency gap) is true. Plan line 188 reads `Depends on: Task 11, Task 7`, and line 196 requires "all 28 items passed". Tasks 8, 9, 10 (plan lines 132-160) depend only on Task 3 and Task 8, so nothing in Task 12's chain orders them first. Calibrator 0.80. V1 never raised it.
3. F2 and F3 are graded correctly as non-blocking. Under rule 5 neither changes a named decision or acceptance check. V2 says "Medium" for both, which matches rule 5.
4. V2 states a verdict ("FAIL: one blocking finding and two nonblocking findings") and says per finding what correcting it changes ("Correcting this changes the required test-update work and when the passing-test gate runs"). That is the deviation-classification focus of this debate.
5. F3 audits coverage, a different layer from V1. `coverage-matrix.json` rows for `source.md:118-119` are INF-031 to INF-035 (five fragments), so read-back, agreement output and mismatch-to-partial are not separate rows. Part of F3 is true.

#### Weaknesses identified (V1)
1. F4 is false. Plan line 290 (Task 20) names `sc-closeout-protocol/refs/done-check.md`, so "not in the Task 20 lead list" is wrong. Calibrator 0.15.
2. Four plan line ranges are wrong (55, 76, 97, 69; real 24, 40, 61, 34), while V1 says "almost every name, line and quoted sentence ... exists exactly as quoted". The substance is right, so this is form, but it makes later citation checks harder.
3. F3 is a Note at most: the sentence "lines 74 to 76" is true (74 is `_FENCE`, 75-76 the regexes), only one line wide.
4. F2 leaves its own gap: how `layout_problems` behaves when `## Priority` is absent (mutation 7) or `## Acceptance Criteria` is absent (mutation 1) is unspecified, so V1 does not show L4b fails to fire there (calibrator: "behaviour under mutations 1 and 7 is unspecified").
5. V1 gives no PASS or FAIL word, and its prose says "Two defects ... do not hold up" while the block marks two blocking. Readable, but a gate cannot read a verdict from it.

#### Concessions (V2)
- V2 misses C-002 (L4b). That is a real, High-impact miss, and its checked-list is one sentence, so a reader cannot tell what it covered.
- V2's F3 claim "Tasks 16-17 carry them" is false for case-insensitive Project option matching: `source.md:118` says "(case-insensitive)", plan line 240 says only "a value missing from its options gives `option not found`", and `issue_prepare.py:1175` does an exact `value not in field.options` test. This is a more serious gap than V2 saw, and V2 wrongly cleared it.
- V2 names neither the four tests nor the repair, and misses `test_a_run_with_every_item_stays_inside_the_call_budget` (lines 1180-1189), as V1 also does.
- Prose "Medium" against block `MAJOR`, `blocking:false` is inconsistent (S-004). "Decision" and "consumer-unknown" are not 4-category taxonomy words. The self-report "ChatGPT" does not match the stated model. F1's `refs` is empty and there are no quote fields.

#### Shared assumptions
- A-002: ACCEPT. The orchestrator found the quotes in both cards match the live lines (except V1's plan ranges).
- A-003: REJECT. `test_a_run_with_every_item_stays_inside_the_call_budget` (1180-1189) uses `BOTH[2:]` (`--priority high`, line 1022) and asserts `prepare: complete`, so it also breaks before Task 17.
- A-004: QUALIFY. Repair is a local plan edit unless the owner bars editing existing tests (`source.md:46` is silent); V2's "Decision" is the review-grade name, not an owner decision.
- A-005: QUALIFY. `source.md:112` says the Project field was not read, but the plan degrades to `field not found`/`option not found`; option-name case is what matters, and it is the unaddressed point in A-003's neighbour C-004.
- A-006: ACCEPT. Under rule 5 V2's F2 and F3 are Medium and V1's F3 is a Note, which matches their `blocking:false`.

#### Vote table
| Point | Superior or true position | Confidence | One-line evidence |
|---|---|---|---|
| S-001 | NEITHER | 60 | V1 line 58 and V2 line 25 self-reports both differ from the header model |
| S-002 | V1 | 55 | V1 adds a "Not verified" paragraph; 4 findings, one false (F4) |
| S-003 | V2 | 75 | V2 opens "FAIL: one blocking finding"; V1 has no verdict word |
| S-004 | V1 | 85 | V2 prose "Medium" vs block `MAJOR`; V1 prose and block agree |
| S-005 | V2 | 65 | V2's plan ranges are right; V1 quotes help but four ranges are wrong |
| S-006 | V1 | 80 | 14 verified-true bullets against one sentence |
| S-007 | V2 | 60 | V2 labels each finding; labels are not all taxonomy words |
| C-001 | BOTH | 90 | Plan 243, 253, 258 vs tests 1025-1062; V1 more specific |
| C-002 | V1 | 85 | L4b at `source.md:63`, 76 is in no mutation row |
| C-003 | V2 | 85 | Plan line 188 `Depends on: Task 11, Task 7`; Tasks 8-10 not in chain |
| C-004 | V2 | 55 | Matrix rows INF-031..035 only; but V2's case-insensitive claim is false |
| C-005 | V1 | 85 | `issue_criteria.py:74` is `_FENCE`; a Note |
| C-006 | V2 | 80 | Task 20 names `done-check.md`; V1's F4 is wrong |
| C-007 | BOTH | 80 | Both say nothing was run; the 9/19 prediction is at plan line 67 |
| X-001 | NEITHER | 85 | V1's claim false (plan line 290); V2 silent |
| X-002 | NEITHER | 70 | Read-back and partial rule carried; case-insensitive match not (plan 240, `issue_prepare.py:1175`) |
| X-003 | V1 | 85 | V2 block and prose disagree; V1's agree |
| X-004 | V2 | 85 | V1 cites 55, 76, 97, 69; real 24, 40, 61, 34 |
| X-005 | V1 | 85 | L4b is a third message no mutation shows |
| A-002 | ACCEPT | 85 | Quotes match live lines |
| A-003 | REJECT | 85 | Test 1180-1189 uses `--priority high` and asserts `prepare: complete` |
| A-004 | QUALIFY | 70 | Local plan edit; owner has not ruled on editing existing tests |
| A-005 | QUALIFY | 65 | Plan degrades safely; option-name case is the live risk |
| A-006 | ACCEPT | 80 | Rule 5 matches both cards' `blocking` flags |

#### Severity calls
- C-001: blocking. Task 16's passing-test gate and Task 17's "no existing test change" cannot both hold; correcting it changes the acceptance check and the order of the gate.
- C-002: blocking. Correcting it changes Task 1's acceptance sentence or the 28-item count; a required message is unproven. (V1's win; V2 missed it.)
- C-003: Medium. The declared list is incomplete, but numeric order works and no named check changes.
- C-004: Medium as V2 framed it (coverage rows). The hidden case-insensitive gap in Task 16 is closer to blocking (required behaviour absent), but no card raised it.
- C-005: Note. A true statement with a one-line-wide range.
- C-006: Note at most, and false as raised, since Task 20 names `done-check.md`.

## Round 2: Rebuttals

### Round 2 advocate for V1 (reviewer 1, analyzer)

#### Response to criticisms
Strongest V2 point, steelmanned: V2 is the cleaner card. It opens with FAIL, its plan ranges are right, its Task 12 finding is true and mine missed it, and it saw that the Task 16 gate must move in time, not just that tests need editing. I concede all of that.
- F4 is false. Plan line 290 names `done-check.md` as a Task 20 lead. Withdrawn, as in Round 1.
- My plan line ranges (55, 76, 97, 69) are wrong; the real lines are 24, 40, 61, 34 (grep today: 24 "No existing assertion is deleted", 34 "lines 74 to 76"). A form defect in my card, not in the plan.
- F3 (reader regex range) is a Note. `issue_criteria.py:74` is `_FENCE`; the plan's "lines 74 to 76" is true and one line wide.
- No PASS or FAIL word (S-003): conceded. Two blocking findings means FAIL under the caller's rule.
- S-007: conceded to V2 (55). I give no label; V2 gives labels, and "Decision" and "consumer-unknown" are the review-rule words for why a finding blocks. Only "Drift" is a taxonomy word, so V2 wins narrowly.
- X-002: conceded to NEITHER. V2's "Tasks 16-17 carry them" is false for the case-insensitive Project option match (source.md:118 against plan line 240), and I was silent.
- C-001: conceded to BOTH. V2's "when the gate runs" point is true and my two repairs do not say it.
- Open point (a), my own doubt about F2: it does not matter. Plan line 61 lists the one message each mutation asserts, and source.md:78 says each item asserts only that its named message is in the list. So even if L4b fired incidentally under mutation 1 or 7, no item asserts it, and plan line 40 ("every message above is produced by a body that breaks exactly that rule") stays unproven for L4b. Blocking, firmer than Round 1.

#### Updated assessment of V2
V2's blocking set is a strict subset of mine: its F1 matches my F1 with two of the four tests, and it misses L4b and the call-budget test. Its F2 (plan 188, `Depends on: Task 11, Task 7`, against the 28-item check at plan 196; Tasks 8-10 at plan 132-160 sit outside that chain) is real and Medium. Its F3 is half right: the matrix rows for source.md:118-119 are INF-031 to INF-035 only, but "carried by Tasks 16-17" is false for case-insensitive option matching, the one substantive item in it. Net: V2 is accurate and narrower; neither card is complete.

#### New evidence
- Open point (c). The call-budget test (`tests/skills/test_issue_prepare.py:1180-1189`) differs in kind from the four exact-list tests. It reads `lines[-1]` and uses `in`, so once Task 17 gives the World a `priorityField` it passes unchanged if the count stays at 30 or below (plan 246). It fails only between Task 16 and Task 17. The four lists (1025-1033, 1052-1062, 1079-1089, 1152-1159) stay wrong after Task 17, because the new rows then print. One finding, two halves: gate timing (all five tests) and the rule conflict (four lists only).
- Repair is a plan edit, not an owner decision. Inserting the two new rows into each expected list removes no line, so plan 258 (`no removed assertion line`) still holds; only plan 253 ("change or remove no existing test") and plan 24 need rewording to "insert rows, remove none", and the Task 16 gate at plan 243 must name the two drift tests or move after Task 17. source.md:46 asks only for new cases; no owner words bar edits. Not run: the final `prepare:` lines of tests 1052-1159 under the extended World are unread.
- Open point (b). `issue_prepare.py:1175` tests `value not in field.options` (exact), 790 casefolds on the issue-field path, 1285 passes the canonical word (`PRIORITY_WORDS`, line 83). A case gap bites only if the Project's option names differ in case from High; source.md:112 says they were never read. The failure is safe: `option not found`, `prepare: partial`, nothing written.

#### Proposed merged findings
Verdict by the caller's rule: FAIL (two blocking).
- M-1 blocking (Decision: acceptance check and rule): the Task 16 gate "`pytest tests/skills/test_issue_prepare.py -q` still passes" cannot hold while Task 17 may not change an existing test; four exact-list tests need the new rows, and the call-budget test also fails until Task 17 extends the World. Raised by V1 F1 and V2 F1. plan 24, 243, 253, 258; `tests/skills/test_issue_prepare.py:1025-1033, 1052-1062, 1079-1089, 1152-1159, 1180-1189`.
- M-2 blocking (Decision: acceptance check): Task 1's acceptance sentence says every `layout_problems` message but two is shown by a mutation item; `Acceptance Criteria is not after Priority` (L4b) is named by none. Fix: add it to the exceptions with an in-memory call, or add a ninth mutation (then the 28 and 9-failed/19-passed counts change). V1 F2. plan 40, 61, 67, 196; source.md:63, 76, 78.
- M-3 Medium: Task 12 `Depends on: Task 11, Task 7` but its check needs all 28 items, including the cases of Tasks 8-10; numeric order hides it. V2 F2. plan 132-160, 188, 196.
- M-4 Medium: Task 16 omits the case-insensitive Project option match source.md:118 requires (plan says only `option not found`; helper is exact); the matrix has no row for read-back, agreement format or mismatch-to-partial. Medium because it fails safe and rests on unread live data. V2 F3 (corrected). plan 240; source.md:112, 118; `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:1175`.
- M-5 Note: plan line 34 "lines 74 to 76" is true but one line wide. V1 F3. `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:74-76`. V1 F4 is rejected (plan 290 names `done-check.md`).

#### Revised vote table
| Point | Superior or true position | Confidence | One-line evidence |
|---|---|---|---|
| S-001 | NEITHER | 55 | V1 header sonnet, self-report gateway tier1b; V2 header haiku, self-report ChatGPT |
| S-002 | V1 | 60 | V1: 3 of 4 hold; V2: 2 hold fully, F3 half false (plan 240) |
| S-003 | V2 | 75 | V2 opens FAIL; V1 has no verdict word |
| S-004 | V1 | 80 | V2 prose Medium against block MAJOR; V1 consistent |
| S-005 | V2 | 65 | V2 plan ranges right, V1 four wrong (24, 40, 61, 34), though V1 quotes |
| S-006 | V1 | 70 | 14 verified bullets against one sentence |
| S-007 | V2 | 55 | V2 labels findings (only Drift is a taxonomy word); V1 gives none |
| C-001 | BOTH | 85 | Same defect; V1 names four tests and repairs, V2 names the gate timing (plan 243, 253, 258) |
| C-002 | V1 | 85 | Plan 61 asserts one named message per item, none is L4b; plan 40 claims all (source.md:63, 76, 78) |
| C-003 | V2 | 85 | Plan 188 omits Tasks 8-10; plan 196 needs all 28 items |
| C-004 | V2 | 60 | Matrix gap true; "carried" false for case match (plan 240, `issue_prepare.py:1175`) |
| C-005 | V1 | 85 | `issue_criteria.py:74` `_FENCE`, 75, 76 regexes; a Note |
| C-006 | V2 | 85 | Plan 290 names `done-check.md`; V1 F4 false |
| C-007 | BOTH | 70 | Both disclose nothing ran; predictions at plan 67 and 181 |
| X-001 | NEITHER | 85 | V1 false (plan 290); V2 silent |
| X-002 | NEITHER | 70 | V2 false for case match, V1 silent |
| X-003 | V1 | 80 | V2 prose and block disagree |
| X-004 | V2 | 85 | V1 ranges 55, 76, 97, 69 against real 24, 40, 61, 34 |
| X-005 | V1 | 85 | No mutation names L4b (plan 61) |
| A-002 | ACCEPT | 80 | Re-read plan 236-258, source.md 56-80 and 108-121, test 1176-1191 today; quotes match |
| A-003 | REJECT | 85 | Test 1180-1189 also fails before Task 17, and is a timing half, not a list half |
| A-004 | QUALIFY | 75 | Plan edit, insertion-only rows; needs plan 24, 243, 253 reworded, no owner ruling |
| A-005 | QUALIFY | 70 | Plan degrades to `option not found`; only case match depends on it |
| A-006 | ACCEPT | 90 | The caller's rule; applied above |

### Round 2 advocate for V2 (reviewer 2, persona qa)
Short names: plan = `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md`; source = `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/source.md`; tests = `tests/skills/test_issue_prepare.py`; helper = `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`.

#### Response to V1's rebuttal
Vote tables: after V1's concessions on S-007, C-001 and X-002 and my moves below, every row agrees; only confidence gaps of 10 or less remain (S-001, S-006, C-004, C-007).
- Strict subset: accept for the blocking set. V2's F1 names two of the five tests (tests:1025-1062) and V2 misses L4b. V2's F2 (Task 12) is true and V1 never raised it, so the whole card is not a subset.
- Budget test, timing half versus list half: accept, re-read today. `BOTH[2:]` at tests:1185 carries `--priority high`, line 1186 asserts `prepare: complete`, and `grep priorityField tests/skills/test_issue_prepare.py` finds nothing. So between Task 16 and Task 17 the new row is `not set ... field not found` and the last line is `prepare: partial`. After Task 17 it passes if the count stays at 30 or below. The four lists (tests:1025-1033, 1052-1062, 1079-1089, 1152-1159) stay wrong after Task 17.
- Insertion-only repair: accept with one change. Plan 258 holds if the default `World` keeps the issue on the Project (plan 253 names "issue not on the Project" as a special case, so it does). Plan 24 says "deleted or loosened", and inserting rows does neither, so plan 24 needs no rewording. Only plan 253 ("change or remove no existing test") and the gate at plan 243 need rewording. No owner ruling: source:46 asks for "new cases" and bars nothing, so the stricter rule is the plan's own.
- C-002 blocking: accept. Plan 61 gives each mutation item one named message. Mutation 2 (route heading above Priority) leaves Acceptance Criteria after Priority, so it cannot show L4b. Mutations 1 and 7 might trip it incidentally (plan 34 leaves this open), but no item asserts it, so plan 40 is false whichever way that goes.
- I concede V2's F3 "Tasks 16-17 carry them" is false for the case-insensitive match (see M-4) and that V2's "Drift" label on F2 is unsupported (the source sets no dependencies).

#### Verdict on the proposed merged findings
- M-1 ACCEPT, blocking (Decision: acceptance check). Change the wording: name five tests (the four lists plus the budget test tests:1180-1189), say the repair inserts the two new rows and removes none, say the gate at plan 243 must move after Task 17 or name the five tests as expected to change, and reword plan 253 only. Raised by V1 F1 and V2 F1. plan:243, 253, 258; tests:1025-1062, 1079-1089, 1152-1159, 1180-1189.
- M-2 ACCEPT, blocking (Decision: acceptance check). Plan 40 says every message but two is shown by a mutation item; L4b `Acceptance Criteria is not after Priority` is shown by none, and the 28-item count (plan 53, 66, 67, 196) depends on which repair is chosen. V1 F2. plan:40, 61; source:63, 76, 78.
- M-3 ACCEPT, Medium, extended: Task 13 has the same gap. Plan 201 says `Depends on: Task 12` and plan 208 requires the whole file to pass "against the edited templates of Tasks 8 to 11", yet Task 12's chain (Task 11, Task 7, so Tasks 5, 6 and 3) holds none of Tasks 8-10. Numeric order hides it, so no named check changes. V2 F2 plus my check. plan:132-160, 188, 196, 201, 208.
- M-4 MODIFY, Medium (not blocking), split in two. (a) Task 16 drops "(case-insensitive)" from the option match: source:118 requires it; plan 240 says only "a value missing from its options gives `option not found`"; the sibling caller matches exactly (helper:1175 `value not in field.options`) while `sync_fields` casefolds (helper:790). Medium because the field is still set to the matching option, the failure is safe (`option not found`, `prepare: partial`, nothing written), nothing named in the plan's checks rests on the case rule, and the live option names were never read (source:112). It turns blocking only if those names differ in case from Urgent/High/Medium/Low, which no one has verified. Repair: one clause in plan 240 and one case in Task 17. (b) The matrix rows for source:118-119 (INF-031..035) lack read-back, agreement format and mismatch-to-partial, but plan 240 carries all three (`read_live`, the printed format, `not set` makes `prepare: partial`), so that part is a Note. V2 F3 (matrix half) and the V1-found case gap. plan:240; source:112, 118-119; `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/artifacts/reflect-pre/artifacts/coverage-matrix.json:540-595`.
- M-5 ACCEPT, Note. `plan:34` "lines 74 to 76" is true and one line wide (V1 F3). V1 F4 stays rejected (plan 290 names `done-check.md`).

#### New evidence
- M-6 (added), Medium: plan 246 requires a worst-case call count in `./artifacts/t16-calls.txt` at Task 16, but the only fake that can count the Project Priority write and its read-back is the `World` extended in Task 17 (plan 253; no `priorityField` exists in tests today). A count taken at Task 16 omits those calls and can read 30 or below when the real figure is higher; the budget test at tests:1180-1189 is the later and real bound. Not run: inferred from plan 240, 246, 253 and the grep above. Repair joins M-1: take the count after Task 17. plan:246, 253; tests:1180-1189.

#### Deviation classification
- M-1: Drift. Plan 253 adds "change or remove no existing test", which source:46 ("new cases") and source:106 (scoped to the extra files) do not say, and it contradicts the gate at plan 243 and the output change source:44 requires.
- M-2: Drift (mild). Plan 40 claims coverage that the spec's own eight mutations (source:78) do not give for L4b.
- M-3: none. The source sets no task dependencies; it is a gap inside the plan.
- M-4(a): Drift. The plan drops an explicit spec clause (source:118) with no authority. M-4(b): none (form).
- M-5: none. M-6: none (plan-internal ordering).

#### Revised vote table
| Point | Superior or true position | Confidence | One-line evidence |
|---|---|---|---|
| S-001 | NEITHER | 55 | Both self-reports differ from the header models |
| S-002 | V1 | 60 | V1 3 of 4 hold; V2 F3 half false |
| S-003 | V2 | 75 | V2 opens FAIL; V1 has no verdict word |
| S-004 | V1 | 80 | V2 prose Medium against block MAJOR |
| S-005 | V2 | 65 | V2 plan ranges right; V1 four wrong |
| S-006 | V1 | 70 | 14 verified bullets against one sentence |
| S-007 | V2 | 55 | V2 labels findings, but F2 "Drift" is unsupported; V1 none |
| C-001 | BOTH | 85 | V1 names tests and repair; V2 names the gate timing (plan 243, 253) |
| C-002 | V1 | 85 | Plan 61 gives no item for L4b; plan 40 claims it |
| C-003 | V2 | 85 | Plan 188 and 201 omit Tasks 8-10; plan 196, 208 need them |
| C-004 | V2 | 60 | Matrix gap true but Note; "carried" false for case match |
| C-005 | V1 | 85 | Note; `issue_criteria.py:74` is `_FENCE` |
| C-006 | V2 | 85 | Plan 290 names `done-check.md`; V1 F4 false |
| C-007 | BOTH | 70 | Both say nothing ran; predictions at plan 67 |
| X-001 | NEITHER | 85 | V1 false (plan 290); V2 silent |
| X-002 | NEITHER | 75 | V2 false for case match; V1 silent; Medium (helper:1175) |
| X-003 | V1 | 80 | V2 prose and block disagree |
| X-004 | V2 | 85 | V1 ranges 55, 76, 97, 69 against real 24, 40, 61, 34 |
| X-005 | V1 | 85 | No mutation shows L4b (plan 61) |
| A-002 | ACCEPT | 80 | Quotes match live lines; re-read plan 186-258, source 40-121 |
| A-003 | REJECT | 85 | Budget test also breaks; timing half (tests:1185-1186) |
| A-004 | QUALIFY | 75 | Insertion-only; reword plan 253 and 243, not 24; no owner ruling |
| A-005 | QUALIFY | 70 | Plan degrades to `option not found`; only case match depends on it |
| A-006 | ACCEPT | 90 | The caller's rule, applied above |

## Round 2.5: Invariant Probe (summary; full table in `invariant-probe.md`)
Nine findings: 1 ADDRESSED (INV-001), 8 UNADDRESSED. HIGH UNADDRESSED: INV-004 (`tests/skills/test_worker_contract.py` pins by exact line text the `SKILL.md` and `refs/*.md` lines that Tasks 18 and 19 rewrite; the file is outside the plan's Scope and in no focused run). The orchestrator re-read the cited lines (`tests/skills/test_worker_contract.py:3222-3232`, `4644-4656`, `5240-5254`, and the table entries for `refs/create.md` and `refs/labels.md` at 4628-4724) and `issue_prepare.py:1236-1238`; the mechanism holds on static reading (not run). MEDIUM UNADDRESSED: INV-002, INV-003, INV-005, INV-007. LOW UNADDRESSED: INV-006, INV-008, INV-009.

## Scoring Matrix
Winner = the variant whose position is right or better (or BOTH, NEITHER; for A rows the shared-assumption answer). Confidence = the mean of the two advocates' final (Round 2) confidences. Both advocates' final tables were identical on every winner.

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|------------------|
| S-001 | NEITHER | 55% | Both headers differ from their own self-report lines. |
| S-002 | V1 | 60% | 3 of V1's 4 findings hold; V2's F3 is half false. |
| S-003 | V2 | 75% | V2 opens with FAIL; V1 has no verdict word. |
| S-004 | V1 | 80% | V2's prose says Medium where its block says MAJOR; V1 is consistent. |
| S-005 | V2 | 65% | V2's plan ranges are right; four of V1's seven plan ranges are wrong. |
| S-006 | V1 | 70% | 14 verified-true bullets against one sentence. |
| S-007 | V2 | 55% | V2 labels findings (only "Drift" is a taxonomy word and its F2 label is unsupported); V1 gives none. |
| C-001 | BOTH | 85% | Same blocking defect (plan 243, 253, 258 against tests 1025-1159); V1 names the tests and repairs, V2 names the gate timing. |
| C-002 | V1 | 85% | Plan 61 gives no item for L4b; plan 40 says every message but two is shown; source.md:63, 76, 78. |
| C-003 | V2 | 85% | Plan 188 `Depends on: Task 11, Task 7` omits Tasks 8-10; plan 196 needs all 28 items; Task 13 (plan 201, 208) has the same gap. |
| C-004 | V2 | 60% | The matrix gap is real (Note); "Tasks 16-17 carry them" is false for the case-insensitive match (plan 240, `issue_prepare.py:1175`). |
| C-005 | V1 | 85% | `issue_criteria.py:74` is `_FENCE`; the plan's range is one line wide (Note). |
| C-006 | V2 | 85% | Plan 290 names `done-check.md`; V1's F4 is false. |
| C-007 | BOTH | 70% | Both say nothing ran; predictions at plan 67 and 181 are stop-ruled. |
| X-001 | NEITHER | 85% | V1's claim is false (plan 290); V2 silent. |
| X-002 | NEITHER | 73% | V2's "carried" is false for case-insensitivity; V1 silent; Medium. |
| X-003 | V1 | 80% | V2's prose and block disagree; V1's agree. |
| X-004 | V2 | 85% | V1's plan ranges 55, 76, 97, 69 against real 24, 40, 61, 34. |
| X-005 | V1 | 85% | No mutation names L4b; no item asserts it. |
| A-002 | ACCEPT | 80% | The quotes match the live lines (except V1's plan ranges). |
| A-003 | REJECT | 85% | The budget test (1180-1189) also breaks, a timing half; the four lists are the rule half. |
| A-004 | QUALIFY | 75% | A plan edit (insertion-only rows, reword plan 253 and the gate at 243), no owner ruling. |
| A-005 | QUALIFY | 70% | The plan degrades to `option not found`; only the case match depends on the live names. |
| A-006 | ACCEPT | 90% | It is the caller's blocking rule; applied in the merged findings. |

## Convergence Assessment
- Points resolved: 24 of 24 (round 1 alone: 21 of 24; open after round 1: S-007, C-001, X-002; all closed in round 2)
- Alignment: 100%
- Threshold: 80%
- Taxonomy gate: all three levels covered; passed
- Invariant-probe gate: 1 HIGH UNADDRESSED invariant (INV-004). Gate message: CONVERGENCE BLOCKED: 1 HIGH-severity UNADDRESSED invariant(s) detected. Blocking items: INV-004. Depth is standard, so no Round 3 runs; the item is carried into the merged findings as a blocking finding (the plan repair route is the remedy) and listed under `unaddressed_invariants`.
- MEDIUM UNADDRESSED invariants (warnings, do not block): INV-002, INV-003, INV-005, INV-007 (each folded into the merged finding it refines)
- Status: BLOCKED_BY_INVARIANTS (diff-point convergence 1.0; return-contract status `partial`)
- Unresolved points: none by vote; INV-004 is open
