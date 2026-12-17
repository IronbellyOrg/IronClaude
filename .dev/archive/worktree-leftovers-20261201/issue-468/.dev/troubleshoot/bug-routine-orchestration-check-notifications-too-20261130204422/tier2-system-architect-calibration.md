# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130204422/tier2-system-architect-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-11-30T21:01:49Z (now_iso supplied by the orchestrator; persisted by the orchestrator on receipt)

Declared on the card: `claim_class: mixed`, `evidence_class: source_static`, `verdict_direction: AFFIRM`. No misdeclaration to flag.

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 0.5 | Cited lines read and matching: pragmatic.md:22, :25, :26; the six "Except for the sweep chat-summary exception above" sites at :62, :67, :69, :78, :89, :106; WORKER-CONTRACT.md:106, :107, :111, :115, :307. Held below 1.0 because the test pins were only grep-observed by the worker and not re-read by the calibrator, and the causal link from rule :22 to tables after heartbeat-only batches is inferred, not shown. |
| Runtime check | 0.0 | Cross-tab for `mixed`: doc_contract/source_static 0.5, runtime_behavior/source_static 0.0; the min is 0.0. No executed reproducer, no test run, no runnable command inside the card; the post-change jq probe is described, not given. The card says "Runtime check performed?: no". Its self-score of 0.5 is not supported. |
| Symptom coverage | 0.5 | Explains the main symptom (every reply must carry a table under :22). Pointer prompts are excluded by the card itself, and the link to heartbeat-only wakes is unsupported: O7 is withdrawn as confounded by owner turns and O8 found 0 of 10 readable prompts heartbeat-only. |
| Reproducibility fit | 0.5 | Whether the model follows the style rule is deterministic in principle; no reproducer attempted; the only observation (O7) is time-matched and confounded; M3 reads INCONCLUSIVE. |
| Fix directness | 0.5 | Right place (pragmatic.md, WORKER-CONTRACT.md, sweep tests) but touches several pinned lines and tests; the card calls the "six sites can stay" inference unchecked; whether a text-less turn is honoured is UNVERIFIED. |
| Domain coherence | 0.5 | Output style, worker contract and tests, plus two runs-in values (coordinator session and Orca main process): two related domains. |

## Stage-2 trace

| Step | Value | Notes |
|---|---|---|
| arithmetic_mean(all_six) | 0.42 | (0.5+0.0+0.5+0.5+0.5+0.5)/6 = 0.4167 |
| gate_M1: evidence_grounding + 0.30 | 0.80 | |
| gate_M2: runtime_check + 0.30 | 0.30 | binding gate |
| gated_min | 0.30 | min(0.42, 0.80, 0.30) |
| verdict_cap | 0.84 (not binding) | `mixed` with runtime_check < 1.0 and AFFIRM; already below it |
| **calibrated** | **0.30** | after structural caps: none lower than 0.30; C3 changes no score |
| spot_check_unverifiable | none | no remote-URL citations |
| structural_flags | `control_unproven`, `timestamp_invalid` | C3 fired with no numeric effect; C5 dropped the Timestamp line |

## Confidence

- **Self-reported (in card)**: 0.55 (not used)
- **Calibrated (this report)**: 0.30
- **Formula applied**: min(0.42, 0.80, 0.30) = 0.30. The 0.84 AFFIRM cap does not bind; C-rule caps not triggered; C3 (Symptom coverage at most 0.5) matched the existing 0.5.
- **Delta**: -0.25. The card gave itself Runtime check 0.5 and Domain coherence 1.0; the rubric gives 0.0 and 0.5. The card's runtime evidence (O7) was later withdrawn as confounded.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence` (rule 3, confidence < 0.85). `multi_domain` (Domain coherence 0.5) and `source_only_dynamic_claim` (Runtime check 0.0 on a claim with a runtime part) also hold but are not first in rule order.
- **Execution restriction**: none (`no_escalate=false`, `depth=standard`).

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | the headline names a cause (a style rule at pragmatic.md:22), not an enum token; if read as definite the verdict would still be ESCALATE at calibrated 0.30 |
| C2 | no | none | none | no enum excluded; F2 to F5 are fix options |
| C3 | yes | `control_unproven` | Symptom coverage at most 0.5 (already 0.5, no change) | the card cites a Reference-context value from O7 with no `CONTROL-PROOF: yes: <file:line>`; that O7 value was later withdrawn as confounded |
| C3b | no | none | none | both runs-in values declared and match execution-locus.md |
| C4 | no | none | none | the probe has predictions and an outcome table for both hypotheses; no enabling task proposed |
| C5 | yes | `timestamp_invalid` | the Timestamp line is dropped from accepted evidence and is not load-bearing; the card file is not edited | card line 5 reads 2026-11-30T21:10:00Z; card_mtime is 20:56:37Z (+5 min = 21:01:37Z) and the value is later than now_iso 21:01:49Z |
| C6 | no | none | none | no numeric threshold or bracket in the headline |
| C7 | no | none | none | the text-less-turn behaviour is listed as UNVERIFIED, not asserted |
| C8 | skipped | none | none | input absent: behaviour_definitions_path (null) |

## Notes

- **Evidence withdrawn after the card was written.** The card's evidence bullet (O7: 10 of 10 followed by a table, 5 unshared) and its Reference-context value rest on O7, which now carries a correction: heartbeat-only deliveries did not wake the model, and each "unshared" reply sits 4 to 18 s from an owner chat turn. The card's Grounding gaps admit the time match may be confounded, but the evidence bullet and the reference value are not downgraded.
- **O8 is not used by the card** (0 of 10 readable pointer prompts heartbeat-only; 6 of 16 unreadable); it weakens the premise that heartbeat-only batches drive the noise.
- Not spot-checked: test-file citations (test_sweep_command.py:38, :562, :579, :584, :592, :598, :610, :622; test_worker_contract.py:918-933) and doc-context.md claims.
- Defaults: input_absent behaviour_definitions_path, C8 skipped; claim_class, evidence_class and verdict_direction were declared; producers.md empty so the producer-citation check does not apply.
- Strongest part: the style reading (:22 and :25 bind every reply, no coordinator carve-out), the rejections of F2, F4 and F5, and a well-formed falsification standard. Weakness: the runtime link.
