# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1078/.dev/troubleshoot/bug-coordinator-relay-owner-own-words-20261212012541/tier2-root-cause-analyst-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-12T01:36:31Z

## Per-dimension scores

The card has no YAML frontmatter, so the calibrator read `claim_class: doc_contract`, `evidence_class: source_static` and `verdict_direction: AFFIRM` from its bold header lines.

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | The `WORKER-CONTRACT.md` quotes at lines 59, 64, 66, 68, 343-344, 349-351 and 354-356 match the file. So do `ledger.md:68`, `qa.md:254,256`, `retry.md:504,506` and `SKILL.md:42,75`. Some citations could not be checked (see Notes). The card's reading of two verified lines goes beyond what they say (see Notes); that affects other dimensions, not citation accuracy. |
| Runtime check | 0.5 | Cross-tab cell `doc_contract` x `source_static` is 0.5. No runnable command, no captured output, no worker or coordinator run observed. The central sentence, that a relay "can still not complete a Ruling halt through the live workflow", is a behaviour claim that source reading cannot settle. |
| Symptom coverage | 0.5 | The reported symptom is a worker refusing the owner's relayed approval. The card finds that wording gone, then claims a different, residual route gap. The card itself says it does not explain the exact refusal wording. |
| Reproducibility fit | 0.5 | The text contradiction is deterministic, but no reproducer was attempted; the 2026-12-02 run cannot be replayed (`tier1-observation.md`). |
| Fix directness | 0.5 | One file and line ranges (`WORKER-CONTRACT.md` 59 and 343-362), but it also needs a pin-test change and a design choice about who records the Ruling, and would loosen the freeze (flagged as a risk). |
| Domain coherence | 0.5 | Rule text plus a pin test: two related domains. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.58 | (1.0 + 0.5 x 5) / 6 = 0.583 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | always applies |
| gate_M2: runtime_check + 0.30 | 0.80 | always applies |
| gated_min | 0.58 | min(0.58, 1.30, 0.80) |
| verdict_cap | none | M3a is binding only for `runtime_behavior`; the card is `doc_contract` |
| **calibrated** | 0.58 | no structural cap fired |
| spot_check_unverifiable | none | no remote URLs cited |
| structural_flags | none | C6 and C8 skipped for absent inputs; no other rule fired |

## Confidence

- **Self-reported (in card)**: 0.60 (read, not used)
- **Calibrated (this report)**: 0.58
- **Formula applied**: `min(mean(all_six), EG + 0.30, RC + 0.30)` = min(0.58, 1.30, 0.80) = 0.58. No verdict-direction cap applies because the claim class is not `runtime_behavior`. No structural cap fired.
- **Delta**: -0.02 (rounding of 0.583 to 0.6).

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: Escalation decision, rule 3: `confidence < 0.85` -> ESCALATE. Domain coherence 0.5 would also match `multi_domain`; the first listed match wins.
- **Execution restriction**: none (`no_escalate` false, depth `standard`).

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | - | - | The headline has no enum token, and calibrated 0.58 is not below 0.50. |
| C2 | no | - | - | The "Alternatives considered" rejections are not enum exclusions needing an exit-statement citation. |
| C3 | no | - | - | `locus_path` supplied; the card cites no control arm. |
| C3b | no | - | - | The card declares `runs-in=worker Claude session`. `execution-locus.md:4` reads "RUN-SITE: unknown @ the worker's Claude session" and `:5` "SAME-ENV: unknown". If read as unknown the cap is Runtime check <= 0.5, which changes nothing because it is already 0.5. |
| C4 | no | - | - | No measurement row or enabling task; the fix is a text edit. `tasklist_path` is null, so checked against the card text only. |
| C5 | no | - | - | Timestamp 2026-12-12T01:34:00Z is earlier than `card_mtime` 01:35:40Z + 5 min and not `T00:00:00Z`. |
| C6 | skipped | - | - | input absent: `tasklist_path` null. |
| C7 | no | - | - | Borderline. The card's one host-state remark (the `~/.claude` copies are identical) is attributed to `tier1-observation.md` item 3 and is not a basis for the headline. If C7 fired, the cap would make the final value 0.50, which is not below 0.50, so C1 would stay unfired and the verdict would stay ESCALATE. |
| C8 | skipped | - | - | input absent: `behaviour_definitions_path` is null; the card asserts no primitive behaviour. |

## Notes

- **Spot-check results.** Verified: `WORKER-CONTRACT.md` lines 59, 64, 66, 68 (WC-5), 343-344, 349-351, 354-356, 362; `ledger.md:68`; `qa.md:254,256`; `retry.md:504,506`; `sc-implement-protocol/SKILL.md:42,75`. The parent's statement that it re-read lines 334-362 is correct.
- **Unverified (the calibrator has only Read).** The `src/superclaude` grep results; `architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:720`; `qa.md:217,248`; `ledger.md:205-208`; the `classify.py` and `archive_workspace.py` citations; `commands/implement.md:108`; the claim that `WORKER-CONTRACT.md` has no plugin mirror. Not read: `producers.md`, `doc-context.md` (so "Consistency with docs: conflicts" is unchecked) and the test files.
- **Interpretation gaps that held Symptom coverage and Fix directness at 0.5.**
  - `WORKER-CONTRACT.md:66` ("An answer that arrives after the worker has settled is carried by a new Task") sits in the bullet about an `ask` timeout. Line 59 says a Ruling halt "is never asked". The card applies line 66 to a Ruling relay by inference, not by what the text says.
  - Item 2 (`:349`) lifts the freeze on "the person's explicit hand-back (a confirmation as WC-3 defines it)". WC-3 includes clause (c), the relay. So a relay already counts as a hand-back; the card's "No third route exists for a relay" misses this. The open gap is narrower: who writes the Ruling line before the item 3 check runs. The card does show that line 59 does not name that agent.
  - `:64` says the agent in the session holding the confirmation records the Ruling. Item 3's "never edits" (`:354`) is written inside the pre-resume check; the card reads it as a general bar on the coordinator editing the ledger. A reading where the coordinator records the Ruling, the check passes and the resume Task is dispatched is not ruled out. The card only half-admits this in "If I'm wrong". (Parent note, not the calibrator's: `WORKER-CONTRACT.md:469`, the "Publish order (issue 1147)" duty, says the coordinator "records the Ruling line" after the owner's own chat order to publish a failed-review plan package. That is a different flow (the plan gate's `publish-ok`), but it shows the contract already lets the coordinator write a Ruling line in one case; the parent read that line at 2026-12-12T01:38Z.)
  - The failure text at `:354` fires only when a condition fails. The card's statement that this "is the 2026-12-02 outcome" goes further than the text supports.
  - "Through the live workflow" is a runtime claim backed only by source reading. The declared `doc_contract` class was kept; the Runtime check score reflects the gap.
- **Defaulted or absent inputs.** `input_absent: behaviour_definitions_path`, `input_absent: tasklist_path`; C6 and C8 skipped.
- **Not checked.** The pin tests and any live worker or coordinator session were not run.
