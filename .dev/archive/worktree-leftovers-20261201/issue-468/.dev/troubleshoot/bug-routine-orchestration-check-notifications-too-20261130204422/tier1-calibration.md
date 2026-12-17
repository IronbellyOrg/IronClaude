# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130204422/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-11-30T20:52:39Z (now_iso supplied by the orchestrator; persisted by the orchestrator on receipt from the confidence-calibrator agent)

Declared frontmatter: `claim_class: mixed` (claim A `doc_contract`, claim B `runtime_behavior`), `evidence_class: log_evidence` plus `source_static`, `verdict_direction: AFFIRM`. Not `static_defect`, so the misdeclaration exception does not apply.

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Every reachable source citation read and matched: pragmatic.md:22 and :25 verbatim, :24 in substance; WORKER-CONTRACT.md:104, :106-107, :111 match and lines 98-117 hold no heartbeat-only-batch rule and no re-arm rule; Orca mailbox-notification-coordinator.ts matches at :56-63, :64, :65-67, :69, :72-73. Caveats (older Orca checkout, running build unverified, time-matched log pairing) are priced into Runtime check and Reproducibility, not here. The six qualifier sites and test pins were not re-read by the calibrator. |
| Runtime check | 0.5 | Cross-tab for `mixed` is the minimum of the two claims. Claim A (`doc_contract` with `log_evidence`) 1.0. Claim B (`runtime_behavior` with log correlation only, O4: 16 prompts versus 0) 0.5; its mechanism is source-only and would be 0.0 alone. No executed reproducer, no captured output of the card's own, no named test run; the card says "Runtime check performed?: no". |
| Symptom coverage | 0.5 | The fix targets the printed tables (claim A); claim B (prompts) is explicitly left unfixed. The link from heartbeat-only delivery to a table is time-matched only (O7 caveat); one status delivery (77d887) followed by a reply with no table is unexplained. |
| Reproducibility fit | 0.5 | Deterministic by log count (10 of 10) but no reproducer; one session, two windows, an unexecuted falsification probe (`table-after-hb-only-no-owner-turn`); M1 unobserved. |
| Fix directness | 0.5 | Right place (pragmatic.md:22-26) but a coordinated edit: six qualifier sites, four test pins, a contract bullet, a second test file; the owner must settle scope against the 2026-11-09 decision-ledger memory; effect on the printed rate unobserved. C4 also fires (non-binding at 0.5). |
| Domain coherence | 0.5 | The card scored itself 1.0, but names two mechanisms in two runtimes (`runs-in=coordinator Claude session` and `runs-in=Orca main process`); fix spans style, worker contract and tests. Two-domain case at best. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.58 | (1.0 + 0.5 + 0.5 + 0.5 + 0.5 + 0.5) / 6 = 3.5 / 6 = 0.583 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | does not bind |
| gate_M2: runtime_check + 0.30 | 0.80 | does not bind |
| gated_min | 0.58 | the mean binds |
| verdict_cap | 0.84 | M3a applied conservatively (`mixed` has a `runtime_behavior` component and runtime_check < 1.0); not binding at 0.58 |
| structural caps | none binding | C4 caps Fix directness at 0.5 (already 0.5). C6, C7, C8 do not fire (C8 skipped) |
| **calibrated** | **0.58** | final |
| spot_check_unverifiable | none | no remote URL citations |
| structural_flags | `no_prereg_falsifier` (C4, non-binding) | C1, C2, C3, C3b, C5, C6, C7 did not fire; C8 skipped (no behaviour definitions) |

## Confidence

- **Self-reported (in card)**: 0.60 (not used as an input)
- **Calibrated (this report)**: 0.58
- **Formula applied**: `min(mean(all_six), evidence_grounding + 0.30, runtime_check + 0.30)` = min(0.58, 1.30, 0.80) = 0.58. Verdict-direction cap 0.84 and structural caps do not lower it.
- **Delta**: -0.02. The card scored Domain coherence 1.0 (here 0.5) and applied a "0.65 cap" that is not in this rubric (the rubric's cap is 0.84); the card's claim-A-only 0.72 figure was not used.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: Escalation decision rule 3: confidence < 0.85 gives ESCALATE (`escalation_reason: low_confidence`). The `multi_domain` signal (Domain coherence 0.5) also fires. `source_only_dynamic_claim` does not fire (class `mixed`, runtime_check 0.5). `split_pending` is not applicable to a single Tier 1 card.
- **Execution restriction**: none (`no_escalate=false`, `depth=standard`).

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | the headline names no enum token; calibrated 0.58 is at or above 0.50 |
| C2 | no | none | none | the card excludes no enum without a citation |
| C3 | no | none | none | the armed window is a comparison; no control arm designated, no CONTROL-PROOF; Symptom coverage already 0.5 |
| C3b | no | none | none | execution-locus.md:9 and the card's two `runs-in` lines name both loci |
| C4 | yes | `no_prereg_falsifier` | Fix directness at most 0.5 (already 0.5, non-binding) | diagnosability-tasklist.md Task 1 names verification and rollback but no linked measurement IDs; M2 records an outcome without a preregistered true/false prediction |
| C5 | no | none | none | card Timestamp is date-only, not T00:00:00Z, not later than card_mtime 20:52:35Z + 5 min |
| C6 | no | none | none | no numeric threshold or bracket asserted; bracket.md not supplied |
| C7 | no | none | none | no environment property needing a 2x2 row (Orca build uncertainty is a grounding gap only) |
| C8 | skipped | none | none | input absent: behaviour_definitions_path (null, file does not exist) |

## Notes

- Verified against source and matched: pragmatic.md:22, 24, 25; WORKER-CONTRACT.md:98-117; IronOrca mailbox-notification-coordinator.ts:54-73.
- Not re-read by the calibrator: the six pragmatic.md qualifier sites (62, 67, 69, 78, 89, 106) and test pins (test_sweep_command.py:552, 559, 622, 385; test_worker_contract.py:918-933), taken from doc-context.md; the saved logs behind O4 and O7.
- Timestamp anomaly: tier1-observation.md O7 header said "observed 2026-11-30T20:55Z" while the clock then read about 20:52Z (a model-written time, not a `date -u` capture). The orchestrator corrected it to the captured `date -u` value (see audit.log).
- Card inconsistencies named by the calibrator: Domain coherence scored 1.0 while describing two mechanisms in two runtimes; a "0.65 cap" not in the rubric; "C8 caps claim B at 0.5" although C8 is skipped here; M3 in the tasklist was headed "pending" but carried an observed outcome (the heading now reads observed).
- Claim A causal link is time-matched only; the probe `table-after-hb-only-no-owner-turn` has not run.
- Skipped assertions: C8 (behaviour_definitions_path null). Absent input: bracket.md.
