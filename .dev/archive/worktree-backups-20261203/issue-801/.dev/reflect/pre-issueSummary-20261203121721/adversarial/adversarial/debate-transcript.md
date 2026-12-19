# Adversarial Debate Transcript
## Metadata
- Depth: quick
- Rounds completed: 1 (Round 2, Round 2.5 invariant probe and Round 3 skipped: depth=quick)
- Convergence achieved: 88% (15 of 17 points)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 3 (V1 sonnet-class analyzer, V2 haiku-requested qa, V3 opus-class refactorer)

## Round 1: Advocate Statements
Condensed from the three advocate replies (full replies were returned to the orchestrator and not stored; the judgments below are quoted in substance).

### Variant 1 Advocate (analyzer)
- Position: PASS holds with 2-3 small revisions; FAIL over-grades F1.
- Steelman of V3: Task 2 (plan:43) reads as covering every worker question including decision and approval asks (WORKER-CONTRACT.md:369, :61, :417; source.md:12); the fix is one sentence plus one RULE_PHRASES pin.
- Concessions: missed C-002, C-007, C-008; own F2 and F3 are Notes.
- Grading: C-002 real but Medium (Task 2's outcome rule already sends unanswered questions to the person; plan:29 says WC-18 limits unchanged); C-005 Medium narrowly.
- Shared assumptions: A-001 QUALIFY, A-002 QUALIFY, A-003 QUALIFY.
- Self-flagged unverified: did not open tests/skills/test_worker_contract.py.

### Variant 2 Advocate (qa)
- Position: unconditional PASS cannot survive the approval-routing evidence.
- Steelman of V1 and V3 stated; concedes V3 is right on the blocker.
- Concessions: missed the decision-question exception (C-002, 98% V3) and the "chat go" narrowing (C-007, 97% V3).
- Holds: C-003, C-005, C-008 are not demonstrated defects (plan:79-83 scopes the order test to the question clause and requires a swap check; WC-16's list is not exhaustive).
- Shared assumptions: A-001 REJECT, A-002 QUALIFY, A-003 REJECT.

### Variant 3 Advocate (refactorer)
- Position: FAIL with one Blocking finding, held at about 0.6 confidence on the Blocking grade and 0.75 that the defect exists.
- Evidence: Task 2 (plan:43, 46-48) has no exception for decision or approval questions; WC-18 item 5 (WORKER-CONTRACT.md:369); WC-3 (:57); WC-17 (:61, :417); source.md:12 "without weakening ... human-approval limits".
- Concessions: F3 is probably a Note; F2 "chat go" is narrower, so safer, not weaker, but still a mismatch with WC-18's "typed go" (:367).
- Shared assumptions: A-001 REJECT, A-002 QUALIFY (searched the three other test files: none mentions WC-18, WC-19, WC-21 or "Issue pipeline duties"; not run), A-003 REJECT.

## Scoring Matrix
| Diff Point | Winner | Confidence | Evidence Summary |
|---|---|---|---|
| S-001 | not debated | n/a | no advocate raised it; counts as unresolved |
| S-002 | not debated | n/a | no advocate raised it; counts as unresolved |
| C-001 | Variant 3 (FAIL) | 70% | V2 and V3 agree; V1 concedes the gap is real |
| C-002 | Variant 3 | 85% | all three advocates agree the defect exists; severity disputed (Blocking vs Medium) |
| C-003 | Variant 3 (Note) | 75% | V1 concedes Note; V2 sees no defect |
| C-004 | Variant 3 (Note) | 85% | unanimous |
| C-005 | Variant 3 (Note) | 65% | V2 and V3 not Medium; V1 holds Medium narrowly |
| C-006 | all (holds) | 90% | all three cards agree `-k "escalate"` selects only the new entries |
| C-007 | Variant 3 (Medium) | 90% | unanimous |
| C-008 | Variant 3 (Note) | 65% | V3 downgrades; V2 sees no defect; V1 would adopt |
| X-001 | Variant 3 (FAIL) | 70% | 2 of 3 |
| X-002 | Variant 3 (Note) | 85% | unanimous |
| X-003 | Variant 3 (Note) | 75% | V1 concedes; V2 sees none |
| X-004 | Variant 3 (Note) | 65% | V2 and V3 not Medium; V1 Medium |
| A-001 | REJECT as stated (scope to questions of fact) | 90% | V2, V3 REJECT; V1 QUALIFY with the same fix |
| A-002 | QUALIFY | 90% | unanimous; unverified until Task 5 runs |
| A-003 | REJECT (mismatch real) | 80% | V2, V3 REJECT; V1 QUALIFY with the same fix |

## Convergence Assessment
- Points resolved: 15 of 17 (S-001 and S-002 not contested by any advocate and not scored)
- Alignment: 88%
- Threshold: 80%
- Status: CONVERGED on the diff-point gate. Taxonomy gate: L3 (guard condition) covered by C-002 and A-001; L2 (structure) by C-003 and C-005; L1 (wording) by C-007 and S-002. Invariant-probe gate not applied (depth quick).
- Unresolved points: S-001, S-002 (not debated); severity of C-002 (Blocking vs Medium) resolved in base-selection.md by the Blocking rule of the review.
