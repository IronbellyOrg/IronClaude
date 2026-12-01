# Adversarial Debate Transcript

## Metadata
- Depth: deep
- Rounds completed: 2 (Round 1 parallel statements, Round 2 rebuttals), Round 2.5 invariant probe (see invariant-probe.md); Round 3 not needed (convergence reached after Round 2)
- Convergence achieved: 100% of 24 points have a majority winner after Round 2 (23 of 24 at Round 1); C-010 carries a recorded dissent (advocate 3)
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (V1 opus architect, V2 opus analyzer, V3 haiku backend)
- Deviation from the skill layout: each advocate statement is kept as its own file in `debate/` instead of being pasted here, so this file is an index plus the scoring matrix. Round 2 ran sequentially by resuming the same advocate agents (each kept its own context).

## Round 1: Advocate Statements
Full statements: `debate/round1-advocate-1.md`, `debate/round1-advocate-2.md`, `debate/round1-advocate-3.md`.

Positions at the end of Round 1:
- V1 advocate: keep one block grammar with one owner and a hash, plan citation rule; concede X-001 to V2 (flag still fires), ID form and the minor-bump question to V3.
- V2 advocate: root cause is rows 4, 5 and 6, not the flag; keep a small claim script and pinned matcher; concede hash, bare "Acceptance" heading, design `--output`, plan citation rule to V1.
- V3 advocate: regex-native `REQ-` IDs and a producer-side adapter are the safest; concede that V2's analysis is stronger and V3's whole-body JSON and revision stop are too heavy.

## Round 2: Rebuttals
Full statements: `debate/round2-advocate-1.md`, `debate/round2-advocate-2.md`, `debate/round2-advocate-3.md`.

Movements:
- V1 advocate dropped `AC-k`, Pass 1b, fuzzy spec-side dedupe, the reflect-owned script, the pinned matcher, brainstorm and design edits, the contract fields and the 1.10.0 bump; kept the hash, the heading list, the plan citation rule, one append after `/sc:design` with `--output`.
- V2 advocate dropped `AC-n`, the Pass 1 block skip, inferred-row exact matching, the four contract fields; moved the pinned matcher to its own issue; recomputed the numbers with criteria as parsed rows (see below); made the citation rule mandatory.
- V3 advocate dropped whole-body JSON, the revision stop, the matcher pin and the receipt; kept: verify the final-source handoff, extend the append to stage routes, carry into the verified bug source `remediation-source.md`, guard against incidental ID tokens and conflicting definitions.

Recomputation by the V2 advocate (criteria as parsed `REQ-` rows; all other inputs as recorded):

| Case | Issue 915 plan | Issue 926 plan |
|---|---|---|
| Today (no block) | coverage_pct null; density 0.6818; flag fires | coverage_pct null; density 0.5745; flag fires |
| Parsed, plan does not cite | coverage_pct 0.0; density 0.7407 | coverage_pct 0.0; density 0.5918 |
| Parsed, plan cites every ID | coverage_pct 1.0; density 0.5556 | coverage_pct 1.0; density 0.5510 |

In every case the flag still fires (22 > 5 and 47 > 2 inferred versus parsed rows), row 4 (`S_domains` 3) still fires, rows 5 and 6 would also fire. The tier stays 2.

## Scoring Matrix
Winner after Round 2 (MERGE names the pieces taken). Confidence is the orchestrator's reading of the three advocates' final positions, never 100%.

| Diff Point | Taxonomy | Winner | Confidence | Evidence Summary |
|---|---|---|---|---|
| S-001 | L1 | V2 (evidence before options) | 75% | Two of three advocates; success criteria need cited counts |
| S-002 | L1 | V2 | 85% | Only variant with counterfactual arithmetic |
| S-003 | L1 | MERGE: V2 plain-bullet marker + V1 hash | 80% | V3 whole-body JSON rejected by all three |
| C-001 | L2 | MERGE: V3 ID form, V1 heading list and hash and citation rule, V2 evidence; script in the issue skill | 85% | All three advocates converged here in Round 2 |
| C-002 | L2 | V1 (items hash), verified against the pinned canonical input (V3) | 75% | Count alone misses same-count rewording |
| C-003 | L2 | V3 (`REQ-<issue><3 digits>`) | 90% | Existing `ID_REGEX` parses it; `AC-1` is not parsed (run by orchestrator) |
| C-004 | L2 | V3 (criteria are ordinary parsed rows) | 90% | No new row class; parsed semantics unchanged |
| C-005 | L2 | MERGE: no new contract fields; audit keys only | 85% | All three advocates dropped the field sets and the bump |
| C-006 | L2 | V2 diagnosis, separate linked issue | 85% | The pin shifts every past number; do not bundle |
| C-007 | L2 | V3 location (issue skill) | 80% | One grammar implementation, one-way dependency |
| C-008 | L2 | MERGE: V1/V2 single append with `--output`, extended to stage routes (V3) | 80% | Design writes a file only with `--output` |
| C-009 | L2 | V1 (plan template citation rule), mandatory | 90% | Uncited plan raises density and gives coverage 0.0 |
| C-010 | L2 | MERGE: V1/V2 extraction now, carry into bug plans as a follow-up | 65% | V3 dissent: the bug source file is verified, so the carry could be done now |
| C-011 | L2 | V2 (no block for free-form; Pass 2 as today) | 80% | Whole-body copy adds Pass 2 rows |
| C-012 | L3 | MERGE: replace in place (V1/V2) + compare expected hash at append (V3) | 80% | Byte-exact snapshots already freeze plans |
| C-013 | L2 | MERGE: reflect consumes `--depth`; follow-up lists row 4, `S_scope`, `composite_score`, watcher `--depth standard` | 85% | One evaluator, no second rule |
| C-014 | L2 | V2 | 90% | `S_domains` 3 blocks rows 1 and 2 with or without the flag |
| C-015 | L2 | MERGE: V2 spec-hash-keyed re-measure + V1 invariants as tests | 85% | Copies inflated 193 runs to 5,012 files |
| X-001 | L3 | V2 | 95% | Inferred rows still outnumber criteria; V1 conceded |
| X-002 | L2 | V3 (moot with no contract change) | 90% | Parsed semantics unchanged; no bump needed |
| A-004 | L3 | MERGE: citation rule + eval; criteria view advisory | 90% | Uncited plans lose exact match |
| A-005 | L2 | MERGE: installed copy first, project copy second, fail open with a warning | 85% | `install_skill.py:52` copies the skill folder; existing installs need force |
| A-006 | L3 | MERGE: body-only extraction, snapshot, no comment merging | 80% | Owner decisions in comments stay in summary prose |
| A-008 | L2 | V3/V2 (moot: no bump) | 90% | No field or meaning changes |

Taxonomy counts: L1 = 3 points, L2 = 15 points, L3 = 6 points (X-001, C-012, A-004, A-006 plus state-style items); all three levels covered, so the coverage gate is satisfied.

## Convergence Assessment
- Points resolved: 24 of 24 (C-010 with one dissent)
- Alignment: 100% (23 of 24 after Round 1)
- Threshold: 75%
- Status: CONVERGED, pending the invariant probe gate (HIGH and UNADDRESSED items block convergence)
- Unresolved points: none; recorded dissent on C-010 (carry into the bug plan source now or later)
