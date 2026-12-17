# Round 1: Variant 2 Advocate (qa persona, default model)

<!-- Persisted unchanged in substance by the orchestrator, 2026-12-10T20:52Z -->

### Position summary
Variant 2 is the better card on the two things a pre-execution QA review has to get right: a concrete fix for every finding that would keep a check from passing, and judging the owner-go stop against what the source actually asks for. Variant 1 has more findings and catches real problems Variant 2 missed, but it overstates plan adherence (V1:9), is anchored on the T1 card (V1:20), and its F5 holds the plan to a requirement the source does not set.

### Steelman of Variant 1
Depth with checked evidence; five real problems Variant 2 missed: vacuous negative cases (V1:22; confirmed: `_tail` appends filler after the records, tests/sweep/test_asks.py:74-84, so the cut tail holds only filler, `is_relay_job` is False and `ask_coverage_unknown` True whatever the code does); session-id source mismatch (F4, V1:31); contract timing (F5, V1:32); stale module docstring report.py:23-26 (F7, V1:34); unclear Run scope in Task 7's test (F9, V1:36). Seven negative checks (V1:12-18) make its clean claims auditable; the resolution-consumer check is confirmed (`reply_observed`/`resolution` only in store.py lines 13, 77, 94, 132-143). Severities agree between prose and block. On X-001 its grading is better supported.

### Strengths claimed
1. The F1 fix makes the test check itself: "put padding before the command and assert that the tail is incomplete and still contains the matching command" (V2:19, V2:42). The guard assertion fixes the positive case and also rescues the two vacuous negative cases. V1 only points to test_asks.py:436-455, which checks reply presence but has no command-survival guard.
2. The F2 fix is exact: test_report.py:770-774, :783-787, :797-801, add `"excluded_rows": []` (V2:20); all three compare with `==` against a three-key dict.
3. The owner-go reading is anchored to the source: source.md:23 asks for a separate task that stops for the go; the plan does that at plan:107-111 (V2:31).
4. It caught the omitted review step that V1's headline denies: merged-output.md:26, :41; no task in plan:85-103 (X-002).
5. Coverage accounting fits a QA lens: 46 units (45 spans plus the omitted review, V2:26); INF-045 unverifiable (V2:29); unmatched rows not automatically omissions, five verified by direct reading (V2:31).
6. Verdict and action: "FAIL — three blocking findings" (V2:13), "Correct F1–F3 before execution" (V2:37).
7. Findings block categories and roles consistent (V2:42-45; design citations role "spec", V2:44).

### Weaknesses identified in Variant 1
1. V1:9 "The plan follows the merged design" is false as written (merged-output.md:26, :41; own F8 V1:35).
2. It substitutes its own check for the plan's step (V1:16, graded MINOR at V1:35): no protection against a consumer added between review and implementation, and no record in the package.
3. F5 holds the plan to a requirement the source does not set: source.md:23 scopes the go to the contract line with a separate stop task; the plan complies (plan:111); merged-output.md:82's release-order risk is a design-level note, not a plan deviation; F5 gives no fix (e.g. move Task 8 first, or hold Tasks 3-7 behind a flag).
4. Anchored on the earlier card (V1:20).
5. F3 overstates the setup problem ("forces ... an Orca join", V1:30; U-004); plan also offers the window setup at :141 (plan:68).
6. Citation roles wrong: code and test files tagged "plan" (V1:28-31).
7. F1 gives no fix beyond a pattern that lacks the command-survival guard.

### Concessions
- Table labels contradict the block (S-004).
- "Drift" misuses the UC-2 taxonomy (S-005; refs/deviation-taxonomy.md:3).
- Reviewer identity cannot be confirmed (S-002; V2:48 "OpenAI ChatGPT").
- Missed real findings: vacuous negative cases (named problem), session-id mismatch (U-001), stale docstring (U-005), Run scope (U-006).
- F3 as blocking is over-graded: should be non-blocking but a real plan gap.
- F4 should be MINOR, not MAJOR.

### Shared assumptions
- A-001: QUALIFY. A `pad_before` option or reordering would work, but the plan names `_tail` "with padding" (plan:57) with no layout; following it literally gives a failing or vacuous test; the defect stands; V2's guard assertion catches it whichever helper is used.
- A-002: QUALIFY. Per-task QA could fix the dicts, but a plan whose named changes cannot meet its own acceptance line (plan:81) is a defect on an unpassable-check rubric; blocking under that rubric, low-risk one-line fix.
- A-003: QUALIFY. A design-required review step missing from the plan is a plan defect; blocking only when its outcome would change code; here "none found", so real, non-blocking.

### Per-point positions
- S-001: V2. S-002: V1. S-003: V1. S-004: V1. S-005: V1. S-006: V2. S-007: V2. S-008: V2. S-009: V2.
- C-001: V2 narrowly (V2's fix cures both positive and negative failures). C-002: tie. C-003: V1. C-004: V2 on the fact, V1 on the grade. C-005: V2 on plan adherence, V1 on design risk. C-006: V2.
- X-001: V1. X-002: V2. X-003: split (V2 right that the plan meets source.md:23; V1 names a real risk the source accepted; neither blocking). X-004: V1.

Advocate's note: did not check V1's import-cycle or REPORT.md:62 claims or the session-id mismatch in probes.py and classify.py (relied on the diff analysis).
