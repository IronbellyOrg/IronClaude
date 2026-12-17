# Diff Analysis: reviewer-card comparison (reflect UC-1, Tier 2)

## Metadata
- Generated: 2026-11-30T21:06:00Z
- Variants compared: 2 (variant-1 = reviewer-1 analyzer, opus slot; variant-2 = reviewer-2 qa, haiku slot)
- Focus: correctness, coverage, deviation-classification
- Orchestration note: the diff, debate and scoring below were run inline by the orchestrator, not by spawned advocate agents (see return-contract fallback_mode: true). The two reviewer cards and their three blind calibrations (disjoint sonnet slot) are the independent evidence.
- Categories: structural (0), content (10), contradictions (3), unique (3), shared assumptions (2)

## Structural Differences
None. Both cards use the same required sections (Verdict, Deviations table, Tier 1 rebuttal, What I checked, Recommendations, Self-report). No S-NNN rows.

## Content Differences
| # | Topic | Variant 1 (analyzer) | Variant 2 (qa) | Severity |
|---|---|---|---|---|
| C-001 | Task 7 first capture state | not analysed (no Task 7 finding) | Blocking: capture comes after one `ready` turn, so it cannot show the D1 startup text (F2) | High |
| C-002 | Task 2 "no file outside the repository" check | confirms Tier 1 D5 only | Blocking: `git diff --name-only` cannot see `~/.claude` (F3) | High |
| C-003 | Existing-file rewrite mode | Blocking (Safety): `atomic_write_text` forces 0644 (F1) | silent | High |
| C-004 | Atomic-write test strength | silent | Blocking (Missing): test checks cleanup and refusal, not atomic replace (F1) | Medium |
| C-005 | Contract wording in Task 4 | Medium: paraphrase narrows the veto; also unverified "normally shows" (F7, F8, F12) | Blocking (Decision): asserts unverified outcome (F5) | Medium |
| C-006 | Issue 949 overlap | R1 unverified only | Blocking (Decision): "continue" rests on admitted-unverified premise (F6) | Medium |
| C-007 | Test run list | R2 imports unverified | Medium: add consumer tests (F4) | Medium |
| C-008 | "Never raises" and non-UTF-8 | Medium (F2); confirms G4 | refutes G4 as a defect | Medium |
| C-009 | Other-repo untracked guarantee, main-checkout scope leak | Medium (F3, F4) | silent | Medium |
| C-010 | Placement of the writer call and both-warnings test path | Medium (F5, F6, F11) | notes non-fatal copy path in checks only | Medium |

## Contradictions
| # | Point of conflict | Variant 1 | Variant 2 | Impact |
|---|---|---|---|---|
| X-001 | G4 (Tier 1 gap: error escape) | CONFIRMED, extended to F2 | REFUTED as a required uncaught exception | Medium |
| X-002 | Grade of the contract-wording finding | Medium | Blocking (Decision) | Medium |
| X-003 | Grade of the 0644 finding | Blocking (Safety), self-doubt noted | no view | Medium |

## Unique Contributions
| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | 1 | 0644 mode rewrite (F1), main-checkout leak (F4), `0 == False` (F9), BOM and empty-file analysis | High |
| U-002 | 2 | Task 7 capture-order defect (F2), vacuous outside-repo check (F3), atomic test weakness (F1) | High |
| U-003 | 2 | Per-row INF coverage judgements INF-001 to INF-015 | Medium |

## Shared Assumptions
| A-NNN | Assumption | Source agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | `orca agent launch` can be used without `--prompt`, so a pre-prompt capture is possible | Both recommend capturing before any prompt | Task 7 fix may be unimplementable as stated | UNSTATED (promoted) |
| A-002 | Issue 949's edited line ranges can be established before this plan is approved | Both note 949 is unreadable here | Decides whether "continue" is supported | UNSTATED (promoted) |

## Summary
- Content differences 10, contradictions 3, unique 3, shared assumptions 2 (UNSTATED 2).
- Highest severity: C-001, C-002, C-003.
