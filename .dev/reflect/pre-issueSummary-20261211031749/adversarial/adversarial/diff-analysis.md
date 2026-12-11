# Diff Analysis: reviewer-card comparison (UC-1 review of the plan for issue 1088)

## Metadata

- Generated: 2026-12-11T03:25Z
- Variants compared: 2 (Variant 1 = reviewer 1, persona analyzer, requested class opus; Variant 2 = reviewer 2, persona qa, requested class haiku)
- Total differences found: 15
- Categories: structural (2), content (9), contradictions (1), unique (6), shared assumptions (3)
- Source of truth for every factual dispute: the files named in the cards, read by the orchestrator (see "Resolution by evidence" below).

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|---|---|---|---|
| S-001 | Grade ladder | Uses Blocking, Medium and Note; 8 findings; one grade carries an orchestrator annotation ("Medium (orchestrator grading; the reviewer called it a Note)") | Uses only Blocking; 3 findings | Low |
| S-002 | Extra keys | No `identity_note` | Adds `identity_note` (self-report does not name the requested class) | Low |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity |
|---|---|---|---|---|
| C-001 | Task 4 acceptance check vs refs/result.md | Blocking; cites result.md:29 and mentions :27 | Blocking; cites :27 and :29 | Low |
| C-002 | Task 6 acceptance check vs PROVENANCE.md:84 | Blocking; "never-as-worker entry" stays | Blocking; same, and says the plugin twin has it too | Low |
| C-003 | Task 15 acceptance check, unrelated hits | Lists lines 293-308, 2223, 4096-4102; says line 1611 is NOT a hit (name uses `issue_open`) | Lists 293-308, 1611, 4096-4102 | Medium |
| C-004 | Item-count leftovers outside the plan's searches | Medium: SKILL.md:72 "three item fields", SKILL.md:91 "other two items", design doc lines 182, 237-238, 500 | Not raised | Medium |
| C-005 | Task 14 pointer for the 18-to-16 token count | Finds the second `== 18` at test line 3835; `_settle_why_tokens` has no count | Not raised | Medium |
| C-006 | Gap between Task 2 and Task 3 (pattern reads `both`, table still says `all three`) | Note | Not raised | Low |
| C-007 | SKILL.md step (d) wording (audit "never changes ... the entry") | Note: no wording prescribed | Not raised | Low |
| C-008 | T1 candidate F5 (make sync-dev before verify-sync) | Rejected with evidence (Makefile:109-121) | Not addressed | Low |
| C-009 | Coverage of the spec | Not stated separately | States all five REQ ids on Covers lines and no omitted requirement | Medium |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|---|---|---|---|
| X-001 | Is tests/skills/test_closeout_protocol.py:1611 an unrelated "entry" hit that Task 15's search would find? | No: the line is `test_issue_open_with_a_done_verdict_comments_then_closes`, which holds `issue_open` with an underscore and no `entry` | Yes: lists 1611 among the unrelated hits | Medium (a wrong citation inside a Blocking finding) |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | 1 | Item-count leftovers (C-004) | High |
| U-002 | 1 | Correct location of the second 18 (C-005) | Medium |
| U-003 | 1 | Interim mismatch and step (d) notes (C-006, C-007) | Low |
| U-004 | 1 | Evidence-based rejection of T1 candidate F5 (C-008) | Low |
| U-005 | 2 | Identity note on the reviewer self-report (S-002) | Medium |
| U-006 | 2 | Explicit coverage confirmation of the REQ ids (C-009) | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | An acceptance check whose literal search would fail on a correct edit is a Blocking (Decision: acceptance check) defect, not a Medium one. Both cards grade F1 to F3 Blocking on this basis; the validation rule behind it is never stated. | C-001, C-002, C-003 | High: decides whether the plan is repaired | UNSTATED, promoted |
| A-002 | The line numbers and hit sets cited are valid for this checkout (HEAD 8ba750f63). The branch is behind origin/integration, so the state of the files after a rebase can differ. | C-001 to C-005 | Medium | UNSTATED, promoted |
| A-003 | Both reviewers read the plan statically; nothing was run, and "a search finds nothing" was judged by reading, not by running a search. | all | Medium | STATED (both cards say read-only) |

## Summary

- Total structural differences: 2
- Total content differences: 9
- Total contradictions: 1
- Total unique contributions: 6
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: none High-severity except unique U-001 (High value); X-001 and C-003 are Medium
- Total diff points for convergence: S 2 + C 9 + X 1 + A 3 = 15
