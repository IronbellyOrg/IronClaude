# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/tier2-quality-engineer-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-11-30T13:13:52Z
(Persisted by the parent on receipt from the confidence-calibrator agent; justification wording condensed, all numbers and the structural table as returned.)

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 0.5 | Contract and test citations verified by Read; the gap (no line defines "empty") is real; the link to the reported symptom is inferred (incident screen text never captured; `draft` vs `tail` for a suggestion is "recalled", behaviour-definitions.md row 2). The grep-negative claim (no pin for "Input veto", "A3" and similar) was not independently confirmed. |
| Runtime check | 0.0 | claim_class `mixed` + doc_static/source_static: environment_dependent component scores 0.0 and mixed takes the minimum. Runtime check performed: no; D1-D6 pending. |
| Symptom coverage | 0.5 | Explains why a coordinator holds back; card admits it cannot show which gate fired; incident transcript never captured (execution-locus.md:3). |
| Reproducibility fit | 0.0 | No reproducer; environment-dependent model judgement; SAME-ENV unknown, re-run permitted unknown. |
| Fix directness | 0.5 | Bounded edit (one bullet + a new RULE_PHRASES key + pins); clause (b) depends on D5 and may reduce to (c)-(f). |
| Domain coherence | 0.5 | Contract wording plus pin tests (logic plus tests scores 0.5) and a screen-behaviour component. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|---|---|---|
| arithmetic_mean(all_six) | 0.33 | (0.5+0.0+0.5+0.0+0.5+0.5)/6 = 0.333; no C-rule adjusted a dimension |
| gate_M1: evidence_grounding + 0.30 | 0.80 | |
| gate_M2: runtime_check + 0.30 | 0.30 | binding |
| gated_min | 0.30 | min(0.33, 0.80, 0.30) |
| verdict_cap | none | M3a needs claim_class runtime_behavior; card is `mixed` |
| **calibrated** | 0.30 | C3b cap (<= 0.5 on Runtime) does not lower it further |
| spot_check_unverifiable | none | no remote URLs cited by the card |
| structural_flags | locus_unknown (C3b) | no effect: Runtime already 0.0 |

## Confidence

- **Self-reported (in card)**: 0.50 (not used)
- **Calibrated (this report)**: 0.30
- **Formula applied**: min(0.33, 0.80, 0.30) = 0.30; no verdict cap; fired structural caps leave 0.30
- **Delta**: -0.20

## Escalation recommendation

- **Verdict**: ESCALATE
- **Reason**: `low_confidence`
- **Rubric rule fired**: Rule 3 (confidence < 0.85); `not_reproducible` and `source_only_dynamic_claim` also match; low_confidence listed first.
- **Execution restriction**: none (no_escalate false, depth standard)

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | headline names no enum token (producers.md:4: the datum is a decision, not a token) |
| C2 | no | none | none | no enum excluded |
| C3 | no | none | none | no control arm cited (D1 is a control row in the tasklist but the card does not cite it) |
| C3b | yes | locus_unknown | Runtime check <= 0.5 (already 0.0, no change) | card `runs-in=unknown`; execution-locus.md:5 |
| C4 | no | none | none | D1-D6 each carry value-if-true/false and an outcome mapping; D1 unknown justified; Task 1 links D1-D6 |
| C5 | no | none | none | card Timestamp 13:13:08Z, card_mtime 13:13:47Z, not T00:00:00Z |
| C6 | no | none | none | no numeric threshold; Bracket "Not triggered" |
| C7 | no | none | none | card's `environment-property:` line cites D2, D4, D5 (they exist in the tasklist) |
| C8 | no | none | none | rows 1 and 2 exist with non-empty Status |

## Notes

- Verified by Read in WORKER-CONTRACT.md: :124, :132, :139, :141, :174, :323-324. The card's claim that no line defines "empty" holds.
- Citation mismatch (minor): the card lists `:321` among lines stating "empty prompt"; :321 holds only "the idle-prompt probe", and "idle, empty prompt" is at :323-324. No score change.
- Verified in tests/skills/test_worker_contract.py: :220, :230-233, :241, :245, :247, :311, :345, `_check_rule` :856-863 (single-heading assertion :859), :1208, :1241-1248, `_bullet` :3787-3790, pins :4007 and :4011, ordering :3916.
- Not verified: the card's claim that a grep of the test file finds no pin for "Input veto", "never type into", "positively shows" or "A3" (the calibrator read only the cited ranges). If wrong, "`:139` and `:141` are unguarded" weakens.
- Consistency: the card's correction of the "`draft` absent or empty" candidate matches diagnosability-tasklist.md (D1 leaves the unknown open).
- All inputs supplied; no input_absent or assertion_skipped entries.
- Dominant limit: Runtime check 0.0 holds the composite at 0.30 until D1-D6 captures exist; re-calibrate after D2, D4, D5 are observed.
