# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: 2 (Round 1 parallel statements, Round 2 sequential rebuttals) plus Round 2.5 invariant probe
- Convergence by the diff-point rule (at least 2 of 3 advocates agree): 26 of 26 points = 1.00; unanimous on 20 of 26 = 0.77
- Convergence threshold: 0.80
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 3 (variant 1 analyzer sonnet alias, variant 2 qa haiku alias, variant 3 refactorer opus alias)
- Taxonomy coverage (AD-5): L1 surface covered (S-001, S-002, S-004 answered by all three in Round 2), L2 structural covered (C-005, C-006, C-012, C-013, C-015, X-001, A-002), L3 state mechanics covered (C-001 to C-004, C-007 to C-011, C-014, X-002 to X-004, A-001, A-003). No forced round was needed.
- Status: BLOCKED_BY_INVARIANTS (3 HIGH UNADDRESSED items from Round 2.5)

## Round 1: Advocate Statements

Full statements, saved verbatim as returned by each advocate:

- round1-variant-1-advocate.md
- round1-variant-2-advocate.md
- round1-variant-3-advocate.md

## Round 2: Rebuttals

Sequential order variant 1, variant 2, variant 3, each reading all earlier statements:

- round2-variant-1-rebuttal.md
- round2-variant-2-rebuttal.md
- round2-variant-3-rebuttal.md

Omission check for shared assumptions A-001 to A-003: all three advocates answered all three in Round 1 (no `[OMISSION]` flags).

## Round 2.5: Invariant Probe

See invariant-probe.md (10 findings, 3 HIGH UNADDRESSED).

## Scoring Matrix

Winner = the variant whose position on the point survived the debate (for grade points, the variant whose grade the orchestrator adopts under the review severity rule). Confidence per the debate rule: unanimous 90 percent, majority 60-89 percent.

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|------------------|
| S-001 | none (form) | 90% | All three: Note. |
| S-002 | Variant 1 | 90% | All three: wrong "Drift" tag on a plan is a Note. |
| S-003 | none (form) | 90% | All three: Note. |
| S-004 | none (form) | 90% | All three: Note. |
| C-001 | Variant 1 | 92% | captured-task-list.json:38,40 vs captured-worker-show-3.json:27: worker report time is within 1 ms of `dispatch.completedAt`; no admit time exists. Blocking by all three. |
| C-002 | Variant 1 and Variant 3 | 92% | classify.py:676-690 `under` fallback; `_rule_finished` never compares `kept_dispatch`. Blocking by all three. |
| C-003 | Variant 2 | 88% | probes.py:824-865 turns invalid YAML into an empty record. Blocking by all three after Round 2. |
| C-004 | Variant 1 and Variant 3 | 92% | probes.py:490-491 `parse_time` returns None for a non-string. Medium by all three. |
| C-005 | Variant 3, grade lowered | 90% | plan:128 omits Task 6; plan:110 stops the whole plan if Task 6 blocks. Medium by all three. |
| C-006 | Variant 3 | 95% | test_worker_contract.py:494 pins the phrase Task 9 breaks; Variant 1 conceded. Blocking by all three. |
| C-007 | Variant 3 | 90% | probes.py:2047-2051 appends the gone row; classify.py:930-934, :1071-1072 force unknown. Blocking by all three. |
| C-008 | Variant 1 and Variant 3 on grade, Variant 2 on wording | 70% | commands.py:431-451 publishes reports; plan:132-136 allows them. Medium by 2 of 3 (Variant 2: Blocking). All agree the plan must state its reading. |
| C-009 | split 2 of 3 Blocking | 65% | classify.py:361-365 finishes on a guard-refused body without reading the contract; plan:124 names that exception. Variant 1 Medium, Variants 2 and 3 Blocking. See merged-output.md for the orchestrator's grade. |
| C-010 | Variant 3 | 72% | WORKER-CONTRACT.md:292 vs the unconditional check at plan:145. Medium by 2 of 3 (Variant 2: Note). |
| C-011 | Variant 3 | 90% | WORKER-CONTRACT.md:93, :367 already contain "bound to". Medium by all three. |
| C-012 | Variant 3 on the finding, Note on grade | 90% | plan:160 states the order; only the field at :158 is incomplete. Note by all three. |
| C-013 | Variant 2 | 90% | source.md:7 vs issue-body.md:119. Note by all three. |
| C-014 | Variant 1 | 90% | report.py:177-187 uses `contract.mtime`. Medium by all three. |
| C-015 | Variant 1 and Variant 3 | 90% | .gitignore:83-85. Note by all three. |
| X-001 | Variant 3 | 95% | Pinned phrase confirmed by three advocates; Variant 1's "no existing test" was wrong. |
| X-002 | Variant 1 on mechanism | 85% | The "stop blocked" branch is not guaranteed; the evidence rule itself is wrong. Blocking by all three. |
| X-003 | Variant 2 | 88% | issue-body.md:46 skips only on absent end time; plan:104 skips on either. Blocking by all three after Round 2. |
| X-004 | Variant 3 | 90% | Same defect as C-007; Variants 1 and 2 conceded. |
| A-001 | QUALIFY | 70% | Numeric order is a default, not a stated contract (Variant 2: REJECT). |
| A-002 | QUALIFY | 70% | The sweep's own report is a designed exception; the plan wording must say so (Variant 2: REJECT). |
| A-003 | ACCEPT | 75% | Plan line numbers checked by two advocates; Variant 2 qualified (no file history). |

## Convergence Assessment

- Points resolved: 26 of 26 by the at-least-2-of-3 rule; 6 of them (C-008, C-009, C-010, A-001, A-002, A-003) carry a dissent
- Alignment: 100 percent by the rule; 77 percent unanimous
- Threshold: 80 percent
- Status: BLOCKED_BY_INVARIANTS (agreement meets the threshold, taxonomy levels are covered, but INV-001, INV-002 and INV-004 are HIGH and UNADDRESSED)
- Unresolved points: none by the majority rule; dissent on C-008, C-009, C-010
- Position check against sycophancy: the Round 2 concessions were each backed by a Read of a named line (for example the pinned test phrase, the fixture timestamps); no advocate conceded a point without evidence, and Variant 2 kept its disagreement on C-008 after reading the same lines as the others.
