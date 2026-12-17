# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130204422/tier2-quality-engineer-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-11-30T21:01:49Z (now_iso supplied by the orchestrator; persisted by the orchestrator on receipt)

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Load-bearing citations read and matching: pragmatic.md:22 with the four sweep sub-bullets at 23-26 and line 27 starting "- When no decision genuinely belongs"; test_sweep_command.py:552-556, :559-568, :577-619, :622-624, :627-632, :635-637; WORKER-CONTRACT.md:106-111 and :113; test_worker_contract.py:903-908 and :918-933. Citations not read are listed in Notes. |
| Runtime check | 0.0 | Declared `claim_class: mixed`, `evidence_class: source_static`. Cross-tab: min(doc_contract/source_static 0.5, runtime_behavior/source_static 0.0) = 0.0. The card's own text calls "a coordinator following the prose stays silent safely" a `runtime_behavior` claim. The jq probe is described but not given as a literal runnable command ("Not run by the worker"); it tests whether replies carry decision content, not whether the symptom reproduces, so the 0.5 override for a runnable command does not apply. The card self-scored 0.5. |
| Symptom coverage | 0.5 | Explains the doc gap that would require a table after a heartbeat-only batch. Does not show that heartbeat-only batches cause the reported over-printing: O7's match is confounded by owner turns (correction paragraph in tier1-observation.md); O8 found 0 of 10 readable prompts heartbeat-only; the card's own "If I'm wrong" section concedes the exemption may rarely fire. |
| Reproducibility fit | 0.5 | No reproducer attempted. The style rule is deterministic prose. Whether the model prints a table after a heartbeat-only wake is unobserved: M3 INCONCLUSIVE, M1 approximate and refuted for prompts. |
| Fix directness | 0.5 | Precise edit set, but it spans a new style subsection, a reworded line 22, a contract bullet, one changed pin, a new RULE_PHRASES entry and a new test file, then `make sync-dev`. Effect on the printed rate unobserved. The six qualifier sites stay sweep-only, so the new section's precedence sentence has to carry the override. |
| Domain coherence | 0.5 | Style doc, worker-contract doc and tests (related domains) plus two run sites (coordinator Claude session; Orca main process outside this repo). The card self-scored 1.0. |

## Stage-2 trace

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.50 | (1.0 + 0.0 + 0.5 + 0.5 + 0.5 + 0.5) / 6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | does not bind |
| gate_M2: runtime_check + 0.30 | 0.30 | binds |
| gated_min | 0.30 | |
| verdict_cap | none (0.84 not binding) | declared class `mixed`, so M3a not applied by name; if applied the 0.84 AFFIRM cap would not bind at 0.30 |
| **calibrated** | **0.30** | |
| spot_check_unverifiable | none | |
| structural_flags | none | C1-C8 evaluated, none fired; C8 skipped |

## Confidence

- **Self-reported (in card)**: 0.55 (not used as input)
- **Calibrated (this report)**: 0.30
- **Formula applied**: min(0.50, 1.30, 0.30) = 0.30; no structural cap fired and no verdict cap bound.
- **Delta**: -0.25. The card scored its Runtime check 0.5 where the cross-tab for `mixed` with `source_static` gives 0.0, and Domain coherence 1.0 where two related domains and two run sites give 0.5.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence` (rule 3, confidence < 0.85). `source_only_dynamic_claim` applies only to the runtime half of a `mixed` card, so it was not used as the primary reason; `multi_domain` arguably applies.
- **Execution restriction**: none; the card is already Tier 2, so further escalation is for the orchestrator to decide.

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | headline is a contract-gap statement with no enum token; calibrated 0.30 is below 0.50 but the rule needs a definite enum token; ESCALATE anyway via rule 3 |
| C2 | no | none | none | no enum excluded |
| C3 | no | none | none | no control arm cited; reference-context value "n/a (first instrumented run)" |
| C3b | no | none | none | both runs-in values declared and match execution-locus.md:3-4 |
| C4 | no | none | none | A/B pre-registered outcome table covers true and false; no enabling task in the card |
| C5 | no | none | none | card Timestamp is the date only, not later than card_mtime 2026-11-30T20:57:27Z + 5 min |
| C6 | no | none | none | no numeric threshold or bracket in the headline |
| C7 | no | none | none | environment claims stated as unobserved |
| C8 | skipped | none | none | input absent: behaviour_definitions_path (null) |

## Notes

- `assertion_skipped: C8`. `claim_class` is `mixed` (not `static_defect`), so no misdeclaration flag.
- Citations not read by the calibrator: test_worker_contract.py:1012 and :1241, src/superclaude/hooks/scripts/pragmatic-subagent.js:7, src/superclaude/skills/sc-sweep-protocol/SKILL.md:33-35, test_sweep_command.py:385, docs/user-guide/commands.md:616, docs/designs/orchestrator-mode.md:1056, the `_style_rule()` helper body, test_review_severity_* (the card marks these UNVERIFIED).
- Tension the card does not address: pragmatic.md:25 "There is no general exemption for coordinators ..." sits close to a new coordinator exemption; test_sweep_command.py:385 pins that sentence; the card does not say how the new section avoids contradicting it.
- Premise: tier1-observation.md O8 (0 of 10 readable pointer prompts heartbeat-only) and the O7 correction both weaken the case that this exemption would change the printed rate; the card cites O5 and O7's caveat but not O8. Its Risks section names silent decision loss, which the proposed fix leaves unresolved.
- No `claim_class` or `evidence_class` defaults applied; `verdict_direction` is AFFIRM.
