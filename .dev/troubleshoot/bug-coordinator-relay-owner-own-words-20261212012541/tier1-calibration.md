# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1078/.dev/troubleshoot/bug-coordinator-relay-owner-own-words-20261212012541/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-12-12T01:31:05Z

## Per-dimension scores

Declared: `claim_class: doc_contract`, `evidence_class: source_static`, `verdict_direction: AFFIRM`. All three were declared. No dynamic-control-flow wording that would make the calibrator reclassify the claim.

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | The core citations match on Read. `WORKER-CONTRACT.md:60` is clause (c) with "the time" and no owning-coordinator limit. `:64` is the relay case with "and the date" after the dashboard alternative. `ledger.md:68` and `:208` have no date. `qa.md:254` and `:256` have no date or owner limit. The test `CHANNELS` (lines 22-32) and `test_no_rule_text_lets_a_coordinator_relay_count` (line 240) are as described. One cell is wrong: the card says `ledger.md:68` has "no scope requirement", but the same line says a relay "that does not quote the person's words and name the exact scope, is never the provenance". The gaps about the date and the owner limit are not affected. See Notes. |
| Runtime check | 0.5 | The cross-tab gives `doc_contract` x `source_static` = 0.5. The card cites no executed reproducer. Observation 1 (the pin test passed) does not exercise the claimed gaps. |
| Symptom coverage | 0.5 | The card says outright that the reported refusal "cannot recur from today's text". It explains the residual unwritten decision parts (date, owner limit), not the original refusal. |
| Reproducibility fit | 0.5 | The residual claim is deterministic static text, and the card gives a grep falsifier that was not run. The original 2026-12-02 refusal cannot be reproduced at all (tier1-observation.md, Reproduction). The card scored itself 0.0. The calibrator scored the claim it actually makes. |
| Fix directness | 0.5 | The fix is in the right place, but it reaches `WORKER-CONTRACT.md`, `ledger.md`, `qa.md`, two plugin mirrors and the pin test. The card's Risks also say clause (c) changes break three pinned tests and that the "owning coordinator" wording needs care around rebinds. The card scored this 1.0. |
| Domain coherence | 0.5 | Rule text plus its pin test is the rubric's "two related domains" case. The card also scored 0.5. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.58 | (1.0+0.5+0.5+0.5+0.5+0.5)/6 = 0.5833 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 0.80 | not binding |
| gated_min | 0.58 | the mean is the minimum |
| verdict_cap | none | `claim_class` is `doc_contract`, not `runtime_behavior` |
| **calibrated** | 0.58 | no structural cap fired below this value |
| spot_check_unverifiable | none | the card cites no remote URLs |
| structural_flags | `locus_unknown` (C3b) | Runtime check was already 0.5, so no change. C6 and C8 skipped. No other rule fired. |

## Confidence

- **Self-reported (in card)**: 0.70 (read, not used)
- **Calibrated (this report)**: 0.58
- **Formula applied**: `min(mean(all_six), evidence_grounding + 0.30, runtime_check + 0.30)` = min(0.58, 1.30, 0.80) = 0.58. C3b is the only rule that fired; it caps Runtime check at 0.5 and it was already 0.5. The verdict-direction cap does not apply. No structural calibrated cap fired. Final value: 0.58.
- **Delta**: -0.12. The card's own six dimension scores average 0.58, not the 0.70 it reports; Reproducibility (0.5 vs 0.0) and Fix directness (0.5 vs 1.0) changes cancel.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: Escalation decision, rule 3, signal-driven: "`confidence < 0.85` -> ESCALATE (`escalation_reason: low_confidence`)". 0.58 is below 0.85. Domain coherence at 0.5 also meets the `multi_domain` signal; `low_confidence` is listed first. C1 did not fire.
- **Execution restriction**: none. `no_escalate` is false and depth is `standard`.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | — | — | The headline has no definite enum token, and calibrated 0.58 is not below 0.50. tier1-hypothesis.md:1 |
| C2 | no | — | — | The card rejects alternatives (a) and (c) but excludes no enum. tier1-hypothesis.md:78-82 |
| C3 | no | — | — | The card cites no control arm, and execution-locus.md has no CONTROL-PROOF. execution-locus.md:3-6 |
| C3b | yes | `locus_unknown` | Runtime check capped at 0.5. It was already 0.5, so there is no score change. | tier1-hypothesis.md:11 (`runs-in=unknown`); execution-locus.md:4 (RUN-SITE unknown) |
| C4 | no | — | — | The card has no measurement row and no enabling task. Its falsification standard is a grep with a stated outcome. tier1-hypothesis.md:67-69 |
| C5 | no | — | — | The Timestamp is 01:30:43Z against card_mtime 01:31:00Z, inside the +5 min window and not T00:00:00Z. The 01:40:00Z value in the parenthetical was already dropped by the parent. tier1-hypothesis.md:5 |
| C6 | skipped | — | — | input absent: tasklist_path. The headline asserts no numeric threshold anyway. |
| C7 | no | — | — | Evaluated on card text only (tasklist_path absent). The card asserts no environment property as fact. See Notes for the borderline reading. tier1-hypothesis.md:11, :81 |
| C8 | skipped | — | — | input absent: behaviour_definitions_path is null; the claim asserts no primitive behaviour. |

## Notes

- **Spot-check mismatch (ledger.md:68)**: the card's table and Evidence section say `ledger.md:68` has no scope requirement; the same line says "a relay that does not quote the person's words and name the exact scope, is never the provenance", and `qa.md:254` likewise requires a relay that "names the exact scope". What is true is narrower: the `<what>` field is not required to carry the scope, and the date and owner limit are still absent. This weakens the card's Scope column and story decision (2), not gaps (1) and (3).
- **Unverified citation labels**: `WORKER-CONTRACT.md:393` and `:410` text confirmed; the "WC-18" heading label was not read. The architecture reference lines 719 and 888, the plugin mirrors and the issue summary "story decisions" were not read by the calibrator. No Bash: tier1-observation.md obs. 1 to 4 were not re-run.
- **Practical weight of gap (1)**: `WORKER-CONTRACT.md:67` (WC-17) says a bound worker's `ask` and `send` carry no `--to` and that the launch-level guard blocks any `--to`; a peer coordinator therefore has no route to a bound worker. The text gap is real, but the card does not address that route.
- **Dimension-score choices**: Reproducibility 0.5 (not 0.0) because the claim made is deterministic static text; if the original refusal were the scored symptom it would be 0.0 and trigger `not_reproducible`. Fix directness 0.5 because the change spans more than 3 files plus mirrors and a test and the card's own Risks name pinned-test breakage and a rebind edge case.
- **Not a defect in the card**: Alternatives keeps (a) as the live "if I'm wrong" case; no live worker run was observed (listed under Grounding gaps).
- **Borderline C7 reading**: if "`~/.claude` copies are `cmp`-identical to `src/`" (obs. 3) were read as an environment property needing a 2x2 row, C7 would cap calibrated at 0.5; the verdict would still be ESCALATE, `low_confidence`.
- **Skipped assertions**: `assertion_skipped: C6 (tasklist_path)`, `assertion_skipped: C8 (behaviour_definitions_path)`. **Defaulted inputs**: none. `input_absent: tasklist_path`, `input_absent: behaviour_definitions_path`.
