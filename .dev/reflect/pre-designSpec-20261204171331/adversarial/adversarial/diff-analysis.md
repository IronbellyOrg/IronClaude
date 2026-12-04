# Diff Analysis: reflect pre-mode reviewer-card comparison

## Metadata
- Generated: 2026-12-04T17:36:00Z
- Variants compared: 2 (variant-1 = reviewer 1, analyzer, haiku class; variant-2 = reviewer 2, qa, opus class). Both review `TASK-WF-designSpec-20261204-170618.md` against `source.md`.
- Total differences found: 16
- Categories: structural (2), content (6), contradictions (3), unique (5), shared assumptions (3)
- Debate focus: correctness, coverage, deviation-classification

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|---|---|---|---|
| S-001 | Sections present | Verdict, Findings (2), Coverage adjudication (5 rows), Self-reported confidence | Same four, plus a "what I checked and found correct" list and a closing DONE/NEXT table | Low |
| S-002 | Depth of coverage adjudication | Adjudicates only 5 unmapped rows (its slice) | Adjudicates all 18 unmapped rows with a plan citation each | Medium |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity |
|---|---|---|---|---|
| C-001 | Task 7 empty-object-set read (plan:100, script 533-549, 603-606) | Finding F2 graded Blocking (Missing), label HIGH | Finding F1 graded Medium, label MEDIUM ("the plan's own gate catches this") | High |
| C-002 | Task 5 exemption bound vs DNS limit (plan:79) | Finding F1: the 126-label probe name is 256 characters, but the plan says names beyond the 253-character DNS limit are not exempt; graded Blocking (Decision) | Not raised; states the regex timing claim was not checked | High |
| C-003 | Task 2 packed-store fixture has no skip-with-reason clause (source.md:338, plan:47, plan:138) | Not raised | Finding F2, Medium | Medium |
| C-004 | Nested tests assert the secret absent from notes and output (source.md:270, plan:23) | Not raised | Finding F3, Note (no fixture holds secret-shaped content, so no test outcome changes) | Low |
| C-005 | Tasks cite "MR section N", never requirement ids (source.md:73, plan:20) | Not raised | Finding F4, Note | Low |
| C-006 | Positive verification of the plan's anchors | None listed | Lists the script, docs and test anchors it re-read and found correct | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|---|---|---|---|
| X-001 | Overall verdict | "FAIL" (two Blocking findings) | "PASS" (no Blocking finding) | High |
| X-002 | Grade of the same fact: Task 7 has no "no ids, no read" step | "Blocking (Missing)": following the text literally breaks ordinary text-only saves | "Medium": nothing named rests on it; the plan's own unchanged-test gate catches it on the first run | High |
| X-003 | Variant 1 internal: F1 is graded "Blocking (Decision)" but labelled MEDIUM, F2 is graded Blocking and labelled HIGH | Grade and label do not move together for F1 | n/a (variant 2 labels LOW for a Medium and a Note) | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | 1 | The Task 5 arithmetic error: 126 one-character labels plus dots plus `.test` is 256 characters, beyond 253 | High |
| U-002 | 2 | Task 2 packed-store fixture lacks the skip-with-recorded-reason clause that Task 10 has | Medium |
| U-003 | 2 | Complete adjudication of all 18 unmapped coverage rows, each with a plan citation | Medium |
| U-004 | 2 | List of anchors verified correct (scripts, docs rows 661 and 664, test anchors) | Low |
| U-005 | 2 | Nested-test notes-and-output rule and requirement-id traceability, both as Notes | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | Task 7 will be implemented literally, as an unconditional call of the new helper (an implementer will not mirror the existing `if binary_s:` guard of the staged check at script line 3042 on their own) | Both treat the missing empty-set step as a real defect | Decides whether the Task 7 gap is a defect at all or a self-correcting omission | UNSTATED (promoted) |
| A-002 | `merged-requirements.md` is authoritative for what the tasks must carry, although neither reviewer re-read it in full | Both cite MR sections as the normative source | Findings on Task 5, Task 2 and the notes-and-output rule rest on MR text | UNSTATED (promoted) |
| A-003 | A finding is Blocking only when something named rests on it (Decision), a named step is absent (Missing) or a safety boundary breaks (Safety) | Both use the same grading rule | Both agree on the rule; they differ on how it applies to Task 7 | STATED |

## Summary
- Total structural differences: 2
- Total content differences: 6
- Total contradictions: 3
- Total unique contributions: 5
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, X-001, X-002
- total_diff_points for convergence = S (2) + C (6) + X (3) + A (3) = 14
