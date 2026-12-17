# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: (filled at the end)
- Convergence threshold: 0.80
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (Variant 1 advocate and Variant 2 advocate, both run as sonnet-class general-purpose agents)
- Diff points in the denominator: S-001, S-002, C-001 to C-006, X-001, X-002, A-001, A-002 (12)

## Round 1: Advocate Statements

### Variant 1 Advocate (analyzer card, verdict PASS)

- Position: Variant 1 is right that the plan covers all seven source items, but its "0 deviations, PASS" is wrong. F1 holds, and Variant 1 missed it despite saying it checked the guarantee checks. It argues for Variant 1's coverage conclusion and gives up its verdict.
- Steelman of Variant 2: F1. Task 4's acceptance bullet (plan:69) says `test_route_floor_guarantee_problems_catch_each_mutation` fails if the new sentence is removed. That test runs `guarantee_problems(paragraph.replace(limit, "", 1))` and asserts the result is non-empty (test_issue_protocol.py:2633-2634); with the sentence already missing the `replace` is a no-op and the assert still passes. The test that fails is `test_route_floor_guarantee_paragraph_is_honest` (:2626-2627). The source repeats the mistake (source.md:44). Variant 2 also confirmed F2 and ran concrete existence checks on Tasks 1, 2, 5, 6, 7, 8.
- Strengths claimed for Variant 1: all seven source items map to tasks (variant-2 agrees, variant-2:7); the invalid `--repo` value fails `_REPO` (variant-2:28 agrees); honest scope statement "static plan review" (variant-1:36); the stage-text constraint is already enforced by the existing suite (plan:20).
- Weaknesses in Variant 2: F1 "Blocking ... no correct implementation can meet it" overstates it (a wording defect in a verification bullet; plan:70 runs `-k "route_floor or guarantee"`, which includes the test that does fail); F3 is [INFERRED] and Task 9 sits in the last phase (plan:107-111); F4 to F7 are about `coverage-matrix.yaml`, not the plan; F9 ignores that plan:45 requires only tests 1 and 2 to fail; F8 speculative (not read).
- Concessions: Variant 1 shows no sign of having read `guarantee_problems` or the mutation test, so "independently checked the guarantee checks" (variant-1:33) is wrong on this point. F2 holds (`_check_issue_dir` raises `issue-dir-mismatch` at cli.py:243-250, before the floor gate at :264-265; Task 8's list leaves it out). Variant 1 never examined Tasks 3 and 9 beyond mapping them.
- Shared assumptions: A-001 REJECT (false for the named mutation test, and not shared: Variant 2 read the test body). A-002 QUALIFY (tests 3 and 4 guard against over-refusal, they are not wiring proof; plan:45 claims "fails if replaced" only for the first two).
- Points: S-001 V2; S-002 V1; C-001 V2; C-002 V2; C-003 V1; C-004 V1; C-005 V2 (marginal); C-006 V2 (marginal); X-001 V2 on direction (FAIL/Blocking "one notch too harsh"); X-002 V2.

### Variant 2 Advocate (qa card, verdict FAIL)

- Position: Variant 2 is right that Task 4's second acceptance check names a test that cannot fail. F1 re-checked and holds. FAIL is defensible but probably one grade too harsh. Variant 1's PASS is wrong because it never re-derived what the named test does.
- Steelman of Variant 1: audits seven spec items against Tasks 1 to 9 and finds each has a task (variant-1:27); states the review was static (:36); the plan copies the source faithfully, including the source's own test-name error (source.md:44 against plan:69); on "adherence to the spec" PASS is literally true; calibration C 0.65 admits risk_surface 0.40.
- Strengths of Variant 2: F1 holds (test_issue_protocol.py:2630-2635, :2575, :2626-2627; plan:69). F2 holds (cli.py:243 first call, :150; plan:100; source.md:106). F3 holds structurally (plan:111 "Depends on: Task 8" only, yet Task 9 gates Tasks 1 to 8). The "found sound" list is checkable (`stale_prompt` and `route_floor_refusal` called only at orca_worktree.py:2021, :2077, :2081).
- Weaknesses of Variant 1: "independently checked ... guarantee checks" (:33) misses the one place the check fails; "Fully adherent: 7" (:24) never asks whether acceptance criteria are satisfiable; reports no Task 9 dependency issue, no `issue-dir-mismatch` omission and nothing on whether the enforce tests exercise the new check.
- Concessions: F1 as Blocking is arguable (one-word fix; error inherited from the source; plan:70 does verify the text); F2 better as Low or Note; F3 is [INFERRED] and Tasks 5 to 8 also carry no "Depends on", so Note is the right grade; F4 to F9 real but low value; F8 not re-verified.
- Shared assumptions: A-001 REJECT (false for the guarantee wiring). A-002 QUALIFY (tests 3 and 4 are regression guards, not wiring proof; plan:45 concedes it).
- Points: S-001 V2; S-002 V2; C-001 V2; C-002 V2 (substance; Low grade); C-003 V2 (Note); C-004 V2; C-005 unresolved; C-006 V2; X-001 V2 finding correct but verdict overgraded; X-002 V2.

Omission check: both advocates answered A-001 and A-002. No [OMISSION] flags.

## Round 2: Rebuttals

### Variant 1 Advocate (rebuttal)

- S-002: concede. Variant 2's found-sound list carries checkable file:line evidence (orca_worktree.py:2021, :2077, :2081; handoff.py:96). Variant 1's "Fully adherent: 7" (variant-1:24) is a bare count and was wrong for Task 4; "independently checked ... guarantee checks" (variant-1:33) has no citation behind it.
- C-003: qualify. Task 9 is last by phase order (plan:107-111), but Tasks 3 and 4 already use cross-phase "Depends on" (plan:53, :63), and Task 9 gates Tasks 1 to 8 while naming only Task 8 (plan:111). The failure needs an executor that ignores phase order, which is [INFERRED]; holds on grade.
- C-004: hold. `coverage-matrix.yaml` is a mechanical Wave 1B artifact (`parsed_count: 0`, `coverage_degraded: parsed-sparse`), not the plan or the spec. F4 to F7 are fair as Notes in a coverage report.
- C-005: concede the gap, qualify the impact. Read tests/skills/test_worker_contract.py:4764-4789: it pins H2 as `duties[...].split("\n", 1)[0]` (one line) from WORKER-CONTRACT.md (:4422-4425). Neither Task 3's run (plan:59) nor Task 9's command (plan:117) includes that file, so F8 is true. Task 3's additive text cannot break the pins at :4767-4789; the one risk is an inserted newline in the H2 line. No pinned phrase covers the stale-prompt sentence.
- Grades: F1 Blocking (wrong test name inside an acceptance check, plan:69; plan:70 runs the right test but bullet 69 is false as written). F2 Medium (substance wrong, nothing named rests on it). F3 Note. F8 Note.

### Variant 2 Advocate (rebuttal)

- Grades under the rule: F1 Blocking (wrong test name inside an acceptance check, plan:69; Variant 1's concession stands). F2 Medium (Task 8 comment text, plan:100, omits `issue-dir-mismatch`, cli.py:243, :147-150). F3 Note (conceded: Task 9 is in the last phase, plan:107; Tasks 5 to 8 carry no "Depends on" either, plan:72-98). F8 Note (the pins at test_worker_contract.py:4767-4789 cover other H2 sentences; Task 3's addition cannot break them unless it inserts a newline in the H2 line, :4766). F9 Note (plan:45 claims only tests 1 and 2 fail on a replaced call).
- C-004: a defect of the reflect orchestrator's matrix, not of the plan; F4 to F7 come out of the plan card and stay as orchestrator notes. Conceded to Variant 1.
- To carry from Variant 1: variant-1-original.md:23-27 (the seven-item mapping), :36 (static-review scope statement), :34 (the invalid `--repo` value fails `_REPO`, handoff.py:96, :158). Not to carry: the PASS verdict, "Fully adherent: 7" (:24), "independently checked" (:33).
- New defect N1 (Blocking): Task 4's mandated text (plan:65, source.md:42) puts `(the check reads that line as proof of a typed `--stage`)` into the same one-line paragraph (claim.md:106) that already holds `a typed `--stage``, so the pinned limit appears twice. `paragraph.replace(limit, "", 1)` (test_issue_protocol.py:2633-2634) removes only the first copy, the second keeps the limit in the text, `guarantee_problems` (:2575) returns `[]`, and the mutation assert fails. Plan:70 and Task 9's full run cannot pass as written. Rewording the parenthetical avoids the phrase.
- New defect N2 (Medium): Task 8's comment text (plan:100) lists "an unknown level as `bad-level`" among the refusals after the floor check and concludes any `handoff.create` fault reports `route-floor`; the code skips the gate for an unknown level (`if ready and eff_level in handoff.LEVELS`, cli.py:264) and test_handoff_cli.py:395-400 pins `refused:bad-level`. Source repeats the error (source.md:106).
- No defect found in Task 2's test list or Task 8's new test (helpers exist at test_issue_orca_worktree.py:118, :1436, :1474, :3406-3415).

## Round 2 Convergence Check

All 12 diff points now have an agreed superior approach: S-001 V2, S-002 V2, C-001 V2, C-002 V2, C-003 V2 (valid issue, graded Note), C-004 excluded from the plan card (V1's position), C-005 V2, C-006 V2, X-001 V2 (FAIL direction), X-002 V2, A-001 REJECT (both), A-002 QUALIFY (both). Convergence 12/12 = 1.00 against threshold 0.80. Taxonomy levels L1 (S-001, S-002), L2 (C-002 to C-005) and L3 (C-001, C-006, X-001, X-002, A-001, A-002) are all covered. The invariant-probe gate runs next.
