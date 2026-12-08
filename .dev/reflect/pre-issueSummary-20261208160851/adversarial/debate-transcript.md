# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (plus the Round 2.5 invariant probe; Round 3 skipped: depth=standard)
- Convergence achieved: 100% (18 of 18 points; 89% after Round 1)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 3 (one per input card, general-purpose subagents on the session model; Round 2 advocates were fresh agents given their own Round 1 statement, because messaging the Round 1 agents was blocked by the session's launch-level guard)
- Weighting: blind-calibrated confidences, Variant 1 0.80, Variant 2 0.82, Variant 3 0.77 (calibrator class opus = Variant 3's class, so Variant 3's calibration is the least independent). Self-reported scores were not used.
- Evidence rule: every advocate re-Read the cited repository lines and ran the plan's grep (read-only). Each statement ends with a "citations re-read" list; summarised below.

## Round 1: Advocate Statements

### Variant 1 Advocate (reviewer-1, sonnet analyzer)
**Position**: Variant 1 is the most accurate card and the only one with the cost-rule (F5) and gate-outcome-set (F6) findings; it over-grades F3 and under-grades F4.

**Steelman of Variant 2**: all three findings are real; only card to see the free-gate-stop branch (plan:36 allows a halt, plan:37 still demands `run-1.log`, Task 2 at plan:46 reads it); grades attempt-2 as blocking. Critique: misses Task 3 values, cost and the gate set; cites one grep hit (`test_harness.py:1606`) only; INF-007 "partial" is weak because `uv run pytest tests/paid -q` (plan:51) runs the pin tests (`test_harness.py:1962,2097-2121`).

**Steelman of Variant 3**: fullest grep evidence (`test_confirmation_channels.py:125,240`, `test_harness.py:2097`); only card to raise design 8.5, the collect-only miscount and `.gitignore:256`; correct MEDIUM on Task 3 values. Critique: its F3 overstates the design 8.5 issue: plan:20 declares this run the single rerun and the harness was built for a carry-over attempt (`harness.py:726`); the gap is a missing landing route, not missing authority.

**Key strengths claimed**:
1. F1 hit list matches the live grep (`test_harness.py:1606,1686,1769,1770,1786,1962,2003,2120`; `test_terminal_asks_real.py:152`); design 7.1 (design-spec:427) still expects "no hits", so the plan copied a stale check.
2. F2 exact: `capture_titles("at-end")` at `:544` after assertions `:522-543`; `print_relay` at `:164` after `:140-163`.
3. F5 unique and correct: `Budget` seeded with `IRONCLAUDE_PAID_SPENT_*` (`harness.py:727-730`), `total_usd` written cumulatively (`:752`); per-session `costs` (`:736`) exclude the carry-over.
4. F6 unique and correct: plan's three outcomes (plan:73) have no label for "complete capture, prefix lost"; design 367 and 376 are themselves inconsistent.
5. "Checked and found sound" list verified (633, 659, 691; 728-729).

**Weaknesses identified in other variants**: V2 F1 single citation; V2 misses Task 3 values; V3 F3 grades scope wording as MAJOR; V3 F1 "def-only grep" still has to exclude pin tests.

**Concessions**: F3 over-graded (plan:62-64 do not require V2/V3; transcripts copied at `harness.py:766-771`) → MEDIUM. F4 under-graded → BLOCKING (attempt-2 is a planned branch, plan:46; U3 gate is a named decision, design:499). F1 missed `tests/skills` hits.

**Shared assumptions**: A-001 QUALIFY (only `run-1.log` separates halt from FAIL; `case()` at `:91-98`; a `BudgetStop` from `case_failed` is both). A-002 ACCEPT. A-003 QUALIFY (holds for the grep and C4 files, not for every unmeetable sub-clause).

**Citations re-read**: plan 31, 36, 37, 46, 51, 59, 62-64, 70, 73; `test_terminal_asks_real.py:66-174, 495-546`; `harness.py:633-771`; `test_harness.py:1606,1786,1962,2003,2097-2121`; `test_confirmation_channels.py:125,240`; `.gitignore:256`; design 367, 376, 416, 427, 464, 480-482, 499. All matched.

### Variant 2 Advocate (reviewer-2, haiku qa)
**Position**: grep and unconditional C4 files block; Variant 2 adds the free-gate-stop branch and INF-005..008 verdicts; concedes its attempt-2 blocking grade to MEDIUM and that it missed the Task 3 values.

**Steelman of Variant 1**: most complete evidence; F2 adds `relay-messages.txt` (`:164`); F3 alone shows unsaved values. Critique: F3 blocking, but design:482 "asserts no equality" and plan:62-64 do not require the values.

**Steelman of Variant 3**: broadest grep evidence; ties F2 to the forbidden rerun (plan:23, design:464); only card with design 8.5. Critique: F7 and F8 form-only; F5 misses that V2 (push type) is missing too (`:523`).

**Key strengths claimed**: (1) free-gate-stop branch (plan:36 vs 37 vs 46); (2) captures go under `self.evidence` (`harness.py:664,717`), so attempt 2 writes `attempt-2/`; new: attempt 2 has a new `run_id` (`harness.py:672`); (3) `:522` precedes `:544`; (4) INF-007 verdict.

**Weaknesses identified**: V1 F3 over-graded; V3 F3 overstated; V1 F4 and V3 F4 miss the new Run id; nobody notes that the grep also returns binary `__pycache__` hits.

**Concessions**: own F3 MEDIUM (path needs a C4 halt plus fix; "deferred" is a safe fallback); F1 thin citation; missed C-004, C-008, cost, gate set; INF-007 weak; "Drift" label fits a pre-execution plan poorly.

**Shared assumptions**: A-001 QUALIFY (log can, case JSON cannot: `save` writes no exception type, `harness.py:750-755`). A-002 ACCEPT (binary `.pyc` hits make it worse). A-003 QUALIFY (for C-002 the stronger ground is the scope rule).

**Citations re-read**: plan 20, 23, 31, 36, 37, 46, 51, 59, 62-64, 70, 73; `test_terminal_asks_real.py:66-101, 118-174, 495-545`; `harness.py:633-771`; `test_harness.py` pins; `test_confirmation_channels.py:125,240`; design 367, 376, 464, 473, 482, 499; `.gitignore:256`. All matched.

### Variant 3 Advocate (reviewer-3, opus refactorer)
**Position**: best evidence on the two stopping findings and the only design 8.5 finding; concedes its attempt-2 grade should be blocking; Variant 1's unsaved-values finding is over-graded.

**Steelman of Variant 1**: widest content; `relay-messages.txt` dependence; push type not stored (`:523`); unique F5 and F6; verified-sound list. Critique: F3 blocking, but Task 3 still produces `results.md`; transcripts copied (`harness.py:766-771`); only the ledger `receipt` is truly lost.

**Steelman of Variant 2**: disciplined blocking grade on attempt-2 (planned branch plan:46; design:376 "deferred" closes U3 with no code); free-gate-stop branch. Critique: misses most grep hits; uses UC-2 "Drift" label on a UC-1 plan.

**Key strengths claimed**: (1) 12 source hits plus 4 binary; only card citing `tests/skills`; "list the expected hits" is the cheapest fix; (2) all four capture calls only in C4 (`:508-510`, `:544`), tied to the forbidden rerun; (3) design:499 one-rerun decision; (4) `.gitignore:256`, collect-only miscount.

**Weaknesses identified**: V1 F3 over-graded; V1 F1 first fix needs `delivery_seconds` dropped too; V2 F1 thin; V2 "Drift".

**Concessions**: own F4 → BLOCKING; `test_confirmation_channels.py:240` holds `relay_count`, not `relay_counts`; `harness.py:325` is the ledger path, a weak citation; missed V2 push type, cost, gate set, free-gate branch; inconsistent grade words.

**Shared assumptions**: A-001 QUALIFY (traceback names the exception with `-v`; later cases skip "OPEN BLOCKER", `:84-85`; JSON alone cannot; holds only while the failed-case limit is ≥7, `:95-98`). A-002 ACCEPT (an executor might "fix" `:152` by deleting a live key Task 3 reads). A-003 QUALIFY.

**Citations re-read**: plan 20, 23, 31, 36, 37, 46, 50-51, 59, 64, 70; `test_terminal_asks_real.py:66-171, 495-546`; `harness.py:633-771`; `test_harness.py` pins; `test_confirmation_channels.py:125` (match), `:240` (wording differs); design 367, 376, 464, 499; `.gitignore:256`. Matched except the two self-conceded citations.

## Round 2: Rebuttals

### Variant 1 Rebuttal
- Rejects the criticism of its F1 fix: the card's fix both drops `delivery_seconds` and scopes the grep, so `:152` is not hit. Concedes the missing `tests/skills` hits.
- Holds attempt-2 BLOCKING: design:376 ("U3 closes as deferred, no code") and design:367 (decision written in the issue before U3 code) make "deferred" the posted decision; design:367 reads the gate from the U1 rerun's captures; plan:20 makes this the single rerun; plan:70 reads only the top-level folders.
- New evidence: any harness stop in C0-C3 sets `suite.halted` and skips the later cases (`test_terminal_asks_real.py:84-85, 92`), so C4's only captures then land in `attempt-2/`. New Run id confirmed (`harness.py:368-375, 671-672, 707-708`); no case note stores it; plan:70 never says which Run id.
- `asks.json` temp-folder rotation is real (`:72, :111`; no retention option in pyproject) but belongs to the Task 3 MEDIUM: plan:62-64 do not require those values and a PASS already proves `delivery == "delivered"` and a receipt (`:159-163`).

### Variant 2 Rebuttal
- Accepts the thin F1 citation (now ≥ nine hits listed) and the wrong "Drift" label (form only).
- Raises attempt-2 to BLOCKING: its "safe fallback" argument fails because "deferred" closes U3 (design:367, 376), there is no later rerun (plan:20), Task 4 reads the wrong folder (plan:70, 73), and the path is likely (`:84-85`); a C4 stop before `:508` leaves no attempt-1 captures. The Run id mismatch is part of the same defect.
- Confirms `at-end` at `:544` after asserts `:522, :524, :527, :529`; a C4 FAIL that "is not rerun" (plan:46) loses `titles/at-end-*` for good.
- Notes a skipped case writes no `C<n>.json` (skip at `:85` precedes the `try`), consistent with plan:37's "per case that ran" (no false finding).

### Variant 3 Rebuttal
- Adds that `no_second_relay` at `:537` also precedes the at-end capture.
- Keeps design 8.5 at MEDIUM: attempt 2 finishes the one rerun for cases the harness never ran (plan:46 forbids rerunning a recorded FAIL); source.md:11 tells 1118 to do the remaining work through the 1142 follow-up; source.md:15 rules out only product-code change; plan:21, 50 bound the edits. The gap is the missing approver and merge route for a `tests/paid` fix.
- Merge the free-gate-stop branch into the C4-files finding: same flaw (an unconditional criterion at plan:37 against a path the plan itself permits), one edit fixes both; while the grep defect stands it is the expected path; add "Tasks 2-5 record not reached" to the same fix.
- Final: 3 BLOCKING, 4 MEDIUM, 4 NOTE, identical to the other two advocates.

## Round 2.5: Invariant Probe

See `invariant-probe.md` (fault-finder findings and the convergence gate result).

## Scoring Matrix

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|-----------------|
| S-001 | L1 | Variant 1 | 90% | All three advocates: the verified-citations section adds checkable evidence. |
| S-002 | L2 | Variant 1 | 92% | Blocking flag plus class maps onto the grading rule; V2 conceded "Drift" is a UC-2 label. |
| S-003 | L1 | Variant 3 | 85% | Broadest set of distinct defects; V2 conceded its card is thin. |
| C-001 | L3 | Variant 3 | 90% | Fullest hit list incl. `tests/skills`; V1's extra test_harness lines merged in; V3's `:240` wording corrected. |
| C-002 | L3 | Variant 2 (merged with V1, V3) | 80% | All three block; V2's free-gate-stop branch, V1's `:164` dependence and V3's forbidden-rerun reasoning merge into one finding. |
| C-003 | L3 | Variant 2 | 88% | Blocking after Round 2 by all three; V1 and V3 conceded upward, V2's own concession withdrawn in Round 2. |
| C-004 | L3 | Variant 3 (grade), Variant 1 (content) | 92% | MEDIUM by all three; V1 conceded its blocking grade. |
| C-005 | L2 | Variant 2 | 75% | Only card covering INF-005..008; V1's INF-001..004 merged; INF-007 kept as a NOTE. |
| C-006 | L1 | tie | 95% | All 3/5. |
| C-007 | L2 | Variant 3 | 85% | Explicit FAIL with a count of blocking findings. |
| C-008 | L1 | Variant 3 | 90% | Adds `.gitignore:256`; NOTE by all three. |
| X-001 | L3 | Variant 2 | 88% | Blocking (see C-003). |
| X-002 | L3 | Variant 3 | 95% | MEDIUM; Variant 1 conceded. |
| X-003 | L2 | Variant 3 | 85% | "Partial": the grep defect stops the only paid run before any spend. |
| X-004 | L1 | Variant 1 / Variant 3 | 80% | Label immaterial; all three call it blocking. |
| A-001 | L3 | QUALIFY (unanimous) | 90% | Halt vs FAIL is separable only from `run-1.log` tracebacks and skip reasons, not from the case JSON (`harness.py:750-755`). |
| A-002 | L3 | ACCEPT (unanimous) | 95% | plan:31 "stop on any failure" plus plan:36 "no hit" leave no licence to judge hits harmless. |
| A-003 | L2 | QUALIFY (unanimous) | 90% | Holds for the grep and the C4-files check; not a general rule (collect-only stays a NOTE). |

## Convergence Assessment
- Points resolved: 18 of 18 (Round 1: 16 of 18; C-003 and X-001 split)
- Alignment: 100%
- Threshold: 80%
- Taxonomy coverage: L1 5, L2 5, L3 8 (all levels covered; no forced round)
- Invariant gate: 1 HIGH-severity UNADDRESSED invariant (INV-001: the paid run outlives a foreground shell call and a killed pytest skips teardown, leaving the looping coordinator and the C5 automation running); 4 MEDIUM warnings (INV-002, INV-003, INV-005, INV-007). See `invariant-probe.md`.
- Status: BLOCKED_BY_INVARIANTS (agreement 100% ≥ 80%, taxonomy covered, but INV-001 is HIGH and UNADDRESSED; depth standard has no Round 3, so it is carried to the return contract and flagged for review)
- Unresolved points: none among the 18 diff points
