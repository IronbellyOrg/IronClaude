# Scoring pass 1 (order A, B): variant-1-original (A) and variant-2-original (B)

Evaluated in order: Variant A (`variant-1-original.md`, analyzer, haiku class), then Variant B (`variant-2-original.md`, qa, opus class).

Claims checked against files (read-only):
- Plan Task 5 (plan:79) does require "a name of 126 labels before `.test` is not refused" and a `shortcut:` comment saying names beyond the 253-character DNS limit are not exempt. 126 one-character labels, 126 dots and `test` is 256 characters, so A's F1 arithmetic is right.
- `scripts/worktree_cleanup.py:533-536` `need_input()` raises on empty stdin, `:549` calls `_check_object_ids(need_input())`, and `:603-606` rejects an empty id list. Plan:100 (Task 7) has no "no ids, no read" step. Both cards' Task 7 findings are right. `_object_hit` has `if not ids: return None` at 2957-2958, as B says.
- Plan:47, :56 and :79 quotes used by both cards match the plan. B's anchor list is corroborated by `invariant-probe.md` INV-014.

## Variant A (variant-1-original.md)

### Completeness
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| C1 | Covers all coverage rows of the review task | Adjudicates only 5 rows (INF-008, 028, 030, 040, 042). Diff-analysis S-002: 18 unmapped rows exist; the other 13 are not adjudicated in the card. | 0 |
| C2 | Edge cases and failure scenarios | F2: "text-only saves and saves containing only newly added binaries ... empty id list"; F1: names past the 253-character limit and no total-length check | 1 |
| C3 | Dependencies and prerequisites | Only "after the Task 2 tree check" inside an INF-040 row; no dependency or ordering analysis of the plan's tasks | 0 |
| C4 | Verdict and completion criterion | "FAIL. Task 5 contains a contradictory boundary check, and Task 7 omits the empty-object guard" with two Blocking grades | 1 |
| C5 | States what was not checked | "No commands, tests or git operations were run, and no files were changed. Runtime fixture behaviour remains unverified." | 1 |

### Correctness
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| K1 | No factual errors (3 claims checked) | "126 label characters, 126 dots and four suffix characters" = 256 (true); "`if not stdin: raise RefusedCommand(...)` ... lines 603-606 reject an empty id list" (true, read at 533-549 and 598-606); plan:79 quotes (true) | 1 |
| K2 | Technical claims feasible and true | Empty set sends an empty `cat-file --batch` that the runner refuses; the fix "return `None` without a read when the set is empty" is feasible | 1 |
| K3 | Terminology consistent | Blocking (Decision/Missing), Tag Grounded and INF ids used the same way throughout | 1 |
| K4 | No internal contradictions (grade vs own text) | Each grade matches its reasoning. F1 carries the label MEDIUM beside the Blocking grade, but the label is the reviewer's own scale and the body supports the grade. Noted, not penalized. | 1 |
| K5 | Claims supported by evidence in the card | Every finding has quotes and file:line; the coverage rows quote plan lines | 1 |

### Structure
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| S1 | Logical section order | Verdict, Findings, Coverage adjudication, Confidence | 1 |
| S2 | Consistent hierarchy | `##` sections, `###` per finding, same fields in the same order | 1 |
| S3 | Separation of concerns | Findings and coverage rows are separate sections | 1 |
| S4 | Navigation aids | F1/F2 ids, absolute file:line locations, INF-0xx ids | 1 |
| S5 | Expected card format | Verdict; findings with Grade/Label/Location/Evidence/Tag/Recommended fix; coverage adjudication; confidence | 1 |

### Clarity
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| L1 | Unambiguous language | "return `None` without a read when the set is empty. Specify zero reads for an empty set and one batch read otherwise" | 1 |
| L2 | Concrete, not abstract | Exact quotes, the 256-character computation, named test at test_archive.py:1841-1849 | 1 |
| L3 | Each section has a clear purpose | Verdict, Findings, Coverage are each single-purpose | 1 |
| L4 | Terms defined on first use | Locations are labelled "(spec)" and "(plan)", and the full merged-requirements path is given; no undefined abbreviation like "MR". "the new helper" in F2 is slightly loose; borderline. | 1 |
| L5 | Actionable next steps | "Recommended fix" on both findings, naming the task and the change | 1 |

### Risk coverage
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| R1 | At least 3 risks or findings with impact | Only two findings (F1, F2). Coverage rows are confirmations, not risks. | 0 |
| R2 | Fix or mitigation for each | F1 and F2 each end with "Recommended fix" | 1 |
| R3 | Failure mode and consequence if followed literally | F2: "Following those steps literally makes the existing runner refuse the read, breaking the plan's unchanged-test gate" | 1 |
| R4 | External dependencies and assumptions named | Only "Runtime fixture behaviour remains unverified"; no external dependency (CI git, upstream findings) is named | 0 |
| R5 | A way to verify each fix | F1: "Verify by checking each probe's complete host length against its expected exemption result"; F2: "Verify through the existing text-only acceptance case and an all-zero-old-id case" | 1 |

### Invariant and edge-case coverage
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| E1 | Collection boundaries (empty, single, max) | F2 empty id set and "every old id was skipped"; F1 the 253-character maximum | 1 |
| E2 | State interactions across components or tasks | F2: Task 7's call interacts with the runner's `need_input` and `_check_object_ids` | 1 |
| E3 | Guard-condition gaps | F2: missing early return before the read ("Task 7 needs an explicit return before reading an empty object set") | 1 |
| E4 | Count and off-by-one issues | F1: 126 labels before `.test` is 256 characters, over the stated 253 | 1 |
| E5 | Interaction effects between tasks or changes | F2: the Task 7 change breaks the unchanged text-only test; F1: the raised repeat bound permits long labels | 1 |

Variant A per dimension: Completeness 3/5, Correctness 5/5, Structure 5/5, Clarity 5/5, Risk 3/5, Invariant and edge-case 5/5. **Total 26/30.** Invariant and edge-case dimension at least 1/5: yes (5/5).

## Variant B (variant-2-original.md)

### Completeness
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| C1 | Covers all coverage rows of the review task | Adjudicates INF-001, 004, 006, 007, 008, 028, 030, 040, 042, 056, 059, 061, 063, 065, 066, 067, 071, 072 (18 rows), each with a plan citation | 1 |
| C2 | Edge cases and failure scenarios | F1: "a save with tracked edits but no changed binary still sends an empty id list"; F2: packed fixture cannot run | 1 |
| C3 | Dependencies and prerequisites | INF-067: "covered by the Depends-on lines. Plan:42 'Depends on: Task 1', :54 ... :98 'Depends on: Task 1, Task 5, Task 6'" | 1 |
| C4 | Verdict and completion criterion | "PASS. No Blocking finding: every requirement in the spec lands in a task, the order and dependencies match spec section 10 ..." | 1 |
| C5 | States what was not checked | "Not checked: whether the review-1206 findings the plan says override MR were actually accepted, and the regex timing claim" | 1 |

### Correctness
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| K1 | No factual errors (3 claims checked) | `_object_hit` "`if not ids: return None`" at 2957-2958 (true); `533-536 if not stdin: raise` and 603-606 (true); plan:47 and plan:100 quotes (true); anchors corroborated by invariant-probe INV-014 | 1 |
| K2 | Technical claims feasible and true | The empty-id refusal chain (533-536, 603-606, 2897-2898) is correct; the fix "return None without a read (as `_object_hit` does)" is feasible | 1 |
| K3 | Terminology consistent | Grade (Medium, Note) and Label (MEDIUM, LOW) are used consistently as two scales | 1 |
| K4 | No internal contradictions | The verdict says "every requirement in the spec lands in a task", yet F3 says a spec test rule "is not carried" and F2 says the packed fixture has "no path the plan permits". F1 says "every such save fails" and the gate "fail[s] on the first gate run", yet grades it "Nothing named rests on it". | 0 |
| K5 | Claims supported by evidence in the card | Each finding has spec, plan, script and MR citations with line numbers | 1 |

### Structure
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| S1 | Logical section order | Verdict, Findings, "What I checked", Coverage, confidence. The DONE/NEXT table and "Not checked" come after the confidence and before the calibration block, which is slightly odd but the main flow holds. | 1 |
| S2 | Consistent hierarchy | `###` per finding with identical fields; the "checked correct" list is a bold block | 1 |
| S3 | Separation of concerns | Findings, verified-correct list and coverage are separated; DONE/NEXT and "Not checked" are trailing notes | 1 |
| S4 | Navigation aids | F1-F4 ids, relative file:line locations, INF ids with plan citations | 1 |
| S5 | Expected card format | Verdict, findings with Grade/Label/Location/Evidence/Tag/fix, coverage adjudication, confidence | 1 |

### Clarity
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| L1 | Unambiguous language | "If an implementer follows the text literally ... fails with 'git cat-file could not be run'" | 1 |
| L2 | Concrete, not abstract | Quoted spec, plan and script lines, the exact error text, named tests | 1 |
| L3 | Each section has a clear purpose | Yes; the verified-correct list has a labelled purpose | 1 |
| L4 | Terms defined on first use | "MR" is used in F2 evidence ("merged-requirements.md") and F3 fix ("MR section 12") and only defined in F4 evidence ("MR in the tasks below means ..."). "phase-1 tests" is undefined. | 0 |
| L5 | Actionable next steps | "Recommended fix" per finding, naming the plan line and the change | 1 |

### Risk coverage
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| R1 | At least 3 risks or findings with impact | F1 (every such save fails), F2 (no path for a failing packed fixture), F3 and F4 (traceability gaps, impact stated) | 1 |
| R2 | Fix or mitigation for each | F1 to F4 each have "Recommended fix" | 1 |
| R3 | Failure mode and consequence if followed literally | F1: "every such save fails with 'git cat-file could not be run'"; F2: "an implementer whose packed case fails its precondition has no path the plan permits" | 1 |
| R4 | External dependencies and assumptions named | "on the CI git" (F2 fix); "Not checked: whether the review-1206 findings the plan says override MR were actually accepted" | 1 |
| R5 | A way to verify each fix | Only F1: "`test_an_edit_next_to_an_existing_token_fixture_is_not_refused` must still pass after Task 7". F2, F3 and F4 give no verification step. | 0 |

### Invariant and edge-case coverage
| ID | CLAIM | EVIDENCE | VERDICT |
|---|---|---|---|
| E1 | Collection boundaries | F1: empty id list after skipping all-zero ids; "a save with tracked edits but no changed binary" | 1 |
| E2 | State interactions across components or tasks | INF-059 spans Tasks 5, 7, 9 and 10; F1 ties Task 7 to the runner refusal and the rewritten deletion test | 1 |
| E3 | Guard-condition gaps | F1: "does not say to skip the batch read when no old ids remain" and the sibling guard at 2957-2958 | 1 |
| E4 | Count and off-by-one issues | No count or boundary arithmetic is raised; it states the regex timing claim was not checked and misses the 126-label/256-character error | 0 |
| E5 | Interaction effects between tasks or changes | F1: "The existing phase-1 tests and the rewritten deletion test (`read == [["git","cat-file","--batch"]]`) fail on the first gate run"; INF-056 with the one-commit-per-task rule | 1 |

Variant B per dimension: Completeness 5/5, Correctness 4/5, Structure 5/5, Clarity 4/5, Risk 4/5, Invariant and edge-case 4/5. **Total 26/30.** Invariant and edge-case dimension at least 1/5: yes (4/5).

## Summary
| Variant | Completeness | Correctness | Structure | Clarity | Risk | Invariant and edge-case | Total |
|---|---|---|---|---|---|---|---|
| A (variant-1-original) | 3 | 5 | 5 | 5 | 3 | 5 | 26/30 |
| B (variant-2-original) | 5 | 4 | 5 | 4 | 4 | 4 | 26/30 |

Both variants score at least 1/5 on Invariant and edge-case coverage (A 5/5, B 4/5).

Scoring notes:
- A's Task 7 finding is graded Blocking (Missing). B grades the same fact Medium, while its own text says every save without a changed binary fails the existing gate. Under the frozen rubric that is a named acceptance check, so B's grade is the weaker call. This is reflected in B's K4 only, not by a grade-correctness criterion, because the rubric has none.
- A alone found the Task 5 count error (126 labels before `.test` is 256 characters, past the 253 limit). B alone found the Task 2 packed-fixture gap and adjudicated all 18 rows.
- Borderline calls: A's K4 (the Blocking grade beside a MEDIUM label was not penalized) and A's L4 (the "new helper" wording).
