# Scoring pass 2 (order: Variant B, then Variant A)

Spot-checks against files: plan lines 44-103 (Task 2, 3, 5, 7 text), scripts/worktree_cleanup.py:533-536 (`need_input` refuses empty stdin) and :2957-2958 (`_object_hit` returns None on empty ids), diff-analysis.md lines 14-15 and 42. Both cards' empty-object-set finding is real. Variant A's 126-label arithmetic (126 + 126 dots + 4 = 256 > 253) is correct against plan line 79.

Evidence key: B = variant-2-original.md, A = variant-1-original.md.

## Variant B (variant-2-original.md)

### Completeness
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| C1 | Adjudicates all coverage rows | "Coverage adjudication" lists 18 INF rows (INF-001 to INF-072), each with a plan citation | 1 |
| C2 | Edge cases and failure scenarios | F1 empty id list refused by `cat-file --batch`; F2 packed fixture precondition fails | 1 |
| C3 | Dependencies and prerequisites | INF-067 "covered by the Depends-on lines. Plan:42 'Depends on: Task 1' ..."; INF-063 preconditions in-test | 1 |
| C4 | Verdict and completion criterion | "PASS. No Blocking finding: ... two Medium findings and two Notes." | 1 |
| C5 | Not checked / out of scope | "Not checked: whether the review-1206 findings ... were actually accepted, and the regex timing claim"; INF-007 out-of-scope list | 1 |

### Correctness
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| K1 | No factual errors | Verified: scripts:533-536 `if not stdin: raise RefusedCommand`; 2957-2958 `if not ids: return None`; plan:47, :56, :68, :79, :100 quotes match | 1 |
| K2 | Technical claims feasible and true | F1 fix (early return as `_object_hit` does) matches the code | 1 |
| K3 | Terminology consistent | Grade (Medium/Note), Label, Tag used the same way across F1-F4 | 1 |
| K4 | No internal contradictions | Verdict says "every requirement in the spec lands in a task", yet F2 reports the spec's skip-with-reason fallback not carried and F3 "The ... rule is not carried" | 0 |
| K5 | Claims supported | Each finding has file:line evidence and a Grounded tag; the "checked and found correct" list is anchored | 1 |

### Structure
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| S1 | Logical order | Verdict, Findings, checked-correct, Coverage, Confidence | 1 |
| S2 | Consistent hierarchy | F1-F4 each use Grade/Label/Location/Evidence/Tag/Fix | 1 |
| S3 | Separation of concerns | Findings, verified-correct list and coverage adjudication kept apart | 1 |
| S4 | Navigation aids | F-ids, INF-ids, file:line locations | 1 |
| S5 | Expected card format | Verdict, findings with grade/label/location/evidence/tag/fix, adjudication, confidence (self and calibrated) | 1 |

### Clarity
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| L1 | Unambiguous language | Findings state the consequence and the grade reason ("Nothing named rests on it, so it is Medium") | 1 |
| L2 | Concrete | "`read == [["git","cat-file","--batch"]]` fail on the first gate run"; exact lines | 1 |
| L3 | Each section has a purpose | Section headings map to distinct purposes | 1 |
| L4 | Terms defined on first use | "MR section 12" in F3's fix and the INF-nnn ids are never defined in the card (MR is defined only in the plan) | 0 |
| L5 | Actionable next steps | "Recommended fix: ... add 'when no id remains ... return None without a read'" | 1 |

### Risk coverage
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| R1 | At least 3 risks with impact | F1-F4, each with an impact statement | 1 |
| R2 | A fix for each | Every finding has "Recommended fix" | 1 |
| R3 | Failure mode if followed literally | F1 "every such save fails with 'git cat-file could not be run'" | 1 |
| R4 | External dependencies and assumptions | F2 "the `commit-packed` precondition fails on the CI git"; "Not checked: review-1206 findings" | 1 |
| R5 | A way to verify each fix | Only F1 gives one ("`test_an_edit_next_to_an_existing_token_fixture_is_not_refused` must still pass"); F2-F4 give none | 0 |

### Invariant and edge-case coverage
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| E1 | Collection boundaries | F1 "an empty id list to `cat-file --batch`"; all-zero ids skipped | 1 |
| E2 | State interactions across components/tasks | F1 Task 7 vs runner refusal; INF-067 dependency order | 1 |
| E3 | Guard-condition gaps | F1 missing `if not ids` guard, with sibling `_object_hit` guard cited | 1 |
| E4 | Count / off-by-one | No count or off-by-one issue found; the docs line drift 654 to 661 is only confirmed as already handled | 0 |
| E5 | Interaction effects between tasks | F1 "existing phase-1 tests and the rewritten deletion test fail"; INF-056 Task 10 plus one-commit-per-task rule | 1 |

B per dimension: Completeness 5/5, Correctness 4/5, Structure 5/5, Clarity 4/5, Risk 4/5, Invariant 4/5. **B total 26/30.** Invariant dimension at least 1/5: yes (4/5).

## Variant A (variant-1-original.md)

### Completeness
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| C1 | Adjudicates all coverage rows | Only 5 rows adjudicated (INF-008, 028, 030, 040, 042); the diff-analysis (S-002) says the other 13 are not covered | 0 |
| C2 | Edge cases and failure scenarios | F2 empty object set; F1 host-length boundary | 1 |
| C3 | Dependencies and prerequisites | No dependency analysis; only a passing mention, INF-040 "after the Task 2 tree check" | 0 |
| C4 | Verdict and completion criterion | "FAIL: Task 5 contains a contradictory boundary check, and Task 7 omits the empty-object guard" | 1 |
| C5 | Not checked / out of scope | "No commands, tests or git operations were run ... Runtime fixture behaviour remains unverified." | 1 |

### Correctness
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| K1 | No factual errors | Verified: 126+126+4=256 > 253 against plan:79; scripts:533-536 and the empty-ids refusal | 1 |
| K2 | Technical claims feasible and true | Both defects are real; fixes are implementable | 1 |
| K3 | Terminology consistent | Grade/Label/Tag used consistently, although F1 pairs "Blocking" with "Label: MEDIUM" (the label is information only) | 1 |
| K4 | No internal contradictions | Grades match their own text; FAIL follows from the two Blocking findings | 1 |
| K5 | Claims supported | F1 gives the arithmetic and quotes; F2 cites runner lines and the test | 1 |

### Structure
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| S1 | Logical order | Verdict, Findings, Coverage, Confidence | 1 |
| S2 | Consistent hierarchy | F1 and F2 share the same fields | 1 |
| S3 | Separation of concerns | Findings, adjudication and confidence apart | 1 |
| S4 | Navigation aids | F-ids, INF-ids, absolute paths with line ranges | 1 |
| S5 | Expected card format | Verdict, findings with grade/label/location/evidence/tag/fix, adjudication, confidence | 1 |

### Clarity
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| L1 | Unambiguous language | Findings state the consequence and fix plainly | 1 |
| L2 | Concrete | "126 label characters, 126 dots and four suffix characters" is 256 | 1 |
| L3 | Each section has a purpose | Yes | 1 |
| L4 | Terms defined on first use | INF-nnn ids and "unmapped" rows are never defined in the card | 0 |
| L5 | Actionable next steps | "Add to Task 7: ... return `None` without a read when the set is empty" | 1 |

### Risk coverage
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| R1 | At least 3 risks or findings | Only 2 findings (F1, F2) | 0 |
| R2 | A fix for each | Both have "Recommended fix" | 1 |
| R3 | Failure mode if followed literally | F2 "Following those steps literally makes the existing runner refuse the read, breaking the plan's unchanged-test gate" | 1 |
| R4 | External dependencies and assumptions | "Runtime fixture behaviour remains unverified"; runner contract at scripts:533-549 | 1 |
| R5 | A way to verify each fix | F1 "Verify by checking each probe's complete host length"; F2 "Verify through the existing text-only acceptance case and an all-zero-old-id case" | 1 |

### Invariant and edge-case coverage
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| E1 | Collection boundaries | F2 empty set, zero reads vs one batch read | 1 |
| E2 | State interactions across components/tasks | F2 Task 7 against the runner's empty-stdin refusal | 1 |
| E3 | Guard-condition gaps | F2 "Task 7 omits the empty-object guard" | 1 |
| E4 | Count / off-by-one | F1 label-count and length boundary: 126 labels = 256 chars vs the 253 limit | 1 |
| E5 | Interaction effects between tasks | F2 affects the text-only acceptance test (`isinstance(work, wc.UnsharedWork)`), and F1 touches the Task 5 probes | 1 |

A per dimension: Completeness 3/5, Correctness 5/5, Structure 5/5, Clarity 4/5, Risk 4/5, Invariant 5/5. **A total 26/30.** Invariant dimension at least 1/5: yes (5/5).

## Totals
- Variant A: 26/30
- Variant B: 26/30
- Invariant and edge-case dimension at least 1/5: A yes (5/5), B yes (4/5).
