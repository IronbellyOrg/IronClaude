# Round 1 advocate for V1 (reviewer 1, analyzer)

## Position summary
V1 finds the two defects the plan most depends on (the gate that cannot pass, F1, and the acceptance sentence that cannot be shown, F2); V2 finds only the first of them. V2 is better on line-number accuracy and on not producing a false finding. V1's net coverage of blocking defects is larger.

## Steelman of V2
V2's strongest case: it gives an explicit FAIL verdict, and its citations (plan 240-243, 253-258, 186-196) are all right. It states for each finding what correcting it changes (the blocking rule's test) and marks F2 and F3 as non-blocking. It finds two real defects V1 missed: Task 12 lists `Depends on: Task 11, Task 7` but needs all 28 items, which include the templates of Tasks 8-10 (C-003, plan 186-196), and the coverage matrix has only INF-031 to INF-035 for source lines 118-119 (C-004). It also avoids V1's false F4. For F1 it adds that the gate timing must move ("when the passing-test gate runs"), which is true: the gate at plan line 243 sits before the fixture work of Task 17. This is a tighter, lower-noise card.

## Strengths claimed (V1)
1. F1 is the highest-value finding and V1 gives the full mechanism. Plan line 243 says `uv run pytest tests/skills/test_issue_prepare.py -q` "still passes"; plan 253 says "change or remove no existing test"; plan 258 says "no removed assertion line". Tests at `test_issue_prepare.py:1025-1033`, `1052-1062`, `1079-1089`, `1152-1159` assert whole `lines == [...]` lists with no `Project Priority` or `Priority check` row. V1 names all four, explains the fake World has no `priorityField` before Task 17, and offers two repairs. V2 names two of the four (1025-1062).
2. F2 (C-002, X-005) is true and V2 has no counterpart. Plan line 40 says the mutation items show every message except two; the mutation list (plan 61) names no row for `Acceptance Criteria is not after Priority` (source.md:63, 76). A `layout_problems` that never emits it passes all 28 items.
3. F3 is true: `issue_criteria.py:74` is `_FENCE`, 75 `_ATX`, 76 `_BOLD_LINE`. Minor but correct.
4. Consistent encoding: prose and block agree on blocking and minor (S-004); V2's F2 and F3 say "Medium" in prose and `MAJOR` in the block.
5. The 14-bullet "checked and found true" list (S-006) lets the next reader skip ground already covered; the "Not verified" paragraph names the 9-failed/19-passed prediction and the 20,000-character check as stop-rule risks (C-007).
6. Highest calibrated confidence on the finding both cards share (F1 0.90 against V2's 0.85) and a higher card score (0.77 against 0.72).

## Weaknesses identified (V2)
1. Misses F2/C-002 while saying it checked "acceptance checks". An unshown required message (L4b) is an acceptance-check defect (blocking by rule 5).
2. Its F1 cites only 1025-1062, so the repair brief covers two of four affected tests (1079-1089 and 1152-1159 are unlisted); its repair text ("explicit updates to existing expectations and earlier test-fixture changes") is vaguer than V1's.
3. F3's claim "Tasks 16-17 carry them" is false for case-insensitive option matching: plan line 240 says only "a value missing from its options gives `option not found`". The claim is true for read-back, the `priority check` line and mismatch-to-partial. (Mitigation I concede to V2's side: `issue_prepare.py:1285` already maps the typed word through `PRIORITY_WORDS` to `High`, so the gap bites only if the Project's option names differ in case, which source.md:112 says was never read.)
4. Severity encoding is inconsistent (S-004, X-003) and the labels "Decision" and "consumer-unknown" are not the four taxonomy words; "Drift" for a plan-internal defect is a stretch (S-007).
5. No quote fields on any citation, one-sentence coverage statement (S-005, S-006), and an unidentifiable self-report ("ChatGPT; exact runtime model identifier unavailable").

## Concessions (V1)
- F4 is false: Task 20 (plan line 290) names `done-check.md` as a lead (C-006, X-001). Calibrated 0.15.
- Four plan line ranges are wrong in F1, F2, F3 (calibrator: 55, 76, 97, 69; real: 24, 40, 61, 34), so its opening claim that "almost every ... line ... exists exactly as quoted" overstates (X-004).
- No explicit PASS or FAIL word (S-003).
- F2 does not say how `layout_problems` behaves when `## Priority` (mutation 7) or `## Acceptance Criteria` (mutation 1) is absent; L4b may fire there.
- V1 missed C-003 and C-004, and (with V2) `test_a_run_with_every_item_stays_inside_the_call_budget` (`test_issue_prepare.py:1180-1189`), which also breaks (A-003).
- Its self-report identity (`claude-gw-tier1b`) differs from its header (`claude-sonnet-5-5`).

## Shared assumptions
- A-002: ACCEPT. I re-read plan 238-262, source.md 114-121 and test 1176-1191 today; they match what both cards quote.
- A-003: REJECT. The four exact-list tests are not the whole breakage: lines 1185-1188 assert `prepare: complete`, the 30-call budget and a `--priority` result, and fail before Task 17 extends the World.
- A-004: QUALIFY. It is a local plan edit, not an owner decision, because "change or remove no existing test" is the plan's own wording (source.md:46 asks only for new cases), but the edit must relax plan lines 24 and 258 and move the gate; V2's "Decision" label overstates and V1's "plan edit" understates.
- A-005: QUALIFY. Nothing named rests on it, since the plan reports `field not found` and `option not found` and never creates them; it matters only for C-004's case-insensitivity.
- A-006: ACCEPT. It is the caller's rule and I apply it below.

## Vote table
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

## Severity calls
- C-001: blocking. Task 16's acceptance gate (plan 243) cannot pass under Task 17's rule (plan 253, 258); correcting it changes the gate and the rule.
- C-002: blocking, moderate confidence. Plan line 40 is an acceptance sentence the plan rests on, and the required L4b message (source.md:76) has no test that shows it; the unspecified behaviour under mutations 1 and 7 is the one doubt.
- C-003: Medium. Numeric order runs the tasks correctly; no named decision or check changes, only the declared list.
- C-004: Medium. A coverage-inventory gap; the helper behaviour is carried, and the case-insensitivity gap is small because `ctx.priority` is already canonical.
- C-005: Note. A true statement with a range one line too wide.
- C-006: not a defect (Task 20 names `done-check.md`); at most a Note.
