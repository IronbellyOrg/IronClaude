# Diff Analysis: reflect reviewer-card Comparison

## Metadata
- Generated: 2026-12-03T12:24:00Z
- Variants compared: 3 (variant-1 analyzer/sonnet-class, variant-2 qa/haiku-requested, variant-3 refactorer/opus-class)
- Total differences found: 17
- Categories: structural (2), content (8), contradictions (4), unique (4), shared assumptions (3)

## Structural Differences
| # | Area | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|------|-----------|-----------|-----------|----------|
| S-001 | Finding grading | Medium/Note, no Blocking | "No findings" (prose checks only) | Blocking/Medium/Note, all graded | Medium |
| S-002 | Evidence form | file:line plus plan task names | file:line plus plan line numbers, 2 of 4 claims [INFERRED] | file:line plus plan line numbers | Low |

## Content Differences
| # | Topic | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|-------|-----------|-----------|-----------|----------|
| C-001 | Plan verdict | PASS | PASS | FAIL | High |
| C-002 | Task 2 scope vs WC-18 item 5 (decision questions) | not raised | not raised | Blocking F1 | High |
| C-003 | Task 3 peer question "part of the code and docs checks" | Medium F2 | not raised | Note F4 | Medium |
| C-004 | Task 1 "hold" clause beyond source.md | Medium F3 | not raised | Note F5 | Low |
| C-005 | Task 5 order test could scan the wrong span | Medium F1 | caveat in prose, [INFERRED], no finding | Note F6 | Medium |
| C-006 | `-k "escalate"` selection | Note F4 (holds) | [INFERRED] holds | Note F7 (holds) | Low |
| C-007 | Task 3 wording "person's own chat go" | not raised | not raised | Medium F2 (contract accepts non-chat approvals) | Medium |
| C-008 | WC-16 escalation list not updated | not raised | not raised | Medium F3 | Medium |

## Contradictions
| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Variant 3 Position | Impact |
|---|-------------------|--------------------|--------------------|--------------------|--------|
| X-001 | Does the plan pass? | PASS (3 Medium) | PASS (no findings) | FAIL (1 Blocking) | High |
| X-002 | Grade of the "hold" clause | Medium | silent | Note; "acceptable, spells out 'escalate before accepting'" | Low |
| X-003 | Grade of the peer-question placement | Medium | silent | Note | Medium |
| X-004 | Grade of the order-test span risk | Medium | no finding | Note | Medium |

## Unique Contributions
| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 3 | F1: Task 2 would send decision and approval questions through web search and let issue text or docs answer them, against WC-18 item 5 (WORKER-CONTRACT.md:369) and the "human-approval limits" of source.md:12 | High |
| U-002 | 3 | F2: "chat go" is narrower than the contract's approvals (WORKER-CONTRACT.md:300, :417) and than WC-18's "typed go" (:367) | Medium |
| U-003 | 3 | F3: name WC-16 (WORKER-CONTRACT.md:344) in WC-21's opening sentence | Medium |
| U-004 | 1 | F5: the WC-16 cap-sentence scan (test_worker_contract.py:1835-1846) now spans WC-21, which must not repeat the cap sentence | Low |

## Shared Assumptions
| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | Every worker question is a question of fact, so a lookup in four sources can answer it | V1 and V2 find Task 2 sound; V3 contradicts only on decision questions | Task 2 may route decisions to a web search | UNSTATED, promoted (CONTRADICTED by V3 evidence) |
| A-002 | The three other test files named in Task 5 do not read the WC-18-to-duties span, so WC-21 breaks nothing there | V1 and V3 both say they did not read them; V2 does not mention them | A break would only show when Task 5 runs | UNSTATED, promoted |
| A-003 | The plan's wording of the approval limit matches the contract's own wording | V1 and V2 accept Task 3's limit; V3 shows a mismatch | Coordinator may refuse approvals the contract accepts | UNSTATED, promoted |

## Summary
- Total structural differences: 2
- Total content differences: 8
- Total contradictions: 4
- Total unique contributions: 4
- Total shared assumptions surfaced: 3 (UNSTATED: 3, STATED: 0, CONTRADICTED: 1)
- Highest-severity items: C-001, C-002, X-001
