# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130204422/tier2-root-cause-analyst-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-11-30T21:01:49Z (now_iso supplied by the orchestrator; persisted by the orchestrator on receipt)

Declared frontmatter: `claim_class: mixed`, `evidence_class: log_evidence` plus `source_static`, `verdict_direction: REFUTE`. The card declares `mixed`, not `static_defect`, so there is no misdeclaration to flag.

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Cited source and doc lines read and matching: pragmatic.md:22 verbatim; WORKER-CONTRACT.md:107, :108-109, :111, :113 match E8; Orca mailbox-pointer-delivery.ts matches E7 at :42, :71, :82, :87, :93-95; mailbox-notification-coordinator.ts:64-69 matches. The calibrator did not open the transcript, wait-log or peek-log; the card's E2 owner-turn times were re-checked by the orchestrator with `jq`. |
| Runtime check | 0.5 | Cross-tab for `mixed` is the minimum of its two parts: runtime_behavior with `log_evidence` 0.5; doc_contract with `source_static` 0.5. Saved logs and a runnable probe, but no executed reproducer and no captured probe output. |
| Symptom coverage | 0.5 | Explains the capture-window tables (E4: 20 tables covered without heartbeats). Leaves the owner's live path open (pointer prompt or foreground wait); 6 of 16 prompts unreadable (O8). |
| Reproducibility fit | 0.5 | Deterministic saved logs from one session, no reproducer attempted; the card says the capture design bypasses the real wake path. Not 0.0: the symptom is not described as intermittent. |
| Fix directness | 0.5 | Right place (pragmatic.md plus a WORKER-CONTRACT.md bullet) but touches six qualifier sites and test pins, and step 1 is gated on the unrun M1 probe. |
| Domain coherence | 0.5 | Spans the coordinator-model output style, the worker contract and tests, and the Orca delivery path; execution-locus.md shows SAME-ENV no with two runs-in sites. The card's self-score of 1.0 is not inherited. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.58 | (1.0+0.5+0.5+0.5+0.5+0.5)/6 = 0.583 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 0.80 | not binding |
| gated_min | 0.58 | the mean is the minimum |
| verdict_cap | none binding | M3a (0.70 for REFUTE) would apply for a `runtime_behavior` card with runtime_check < 1.0; 0.58 is below 0.70 either way |
| **calibrated** | 0.58 | unchanged by structural caps |
| spot_check_unverifiable | none | no remote URLs cited |
| structural_flags | `control_unproven`, `no_prereg_falsifier` | both no-ops: Symptom coverage and Fix directness were already 0.5 |

## Confidence

- **Self-reported (in card)**: 0.50 (read, not used as input)
- **Calibrated (this report)**: 0.58
- **Formula applied**: min(mean 0.58, 1.0+0.30, 0.5+0.30) = 0.58; no verdict-direction cap bound; no structural cap lowered it (C7 and C8 caps not applied).
- **Delta**: +0.08. The card lowered its own 0.67 average to 0.5 for the missing behaviour citation; the calibrator scored Domain coherence 0.5 not 1.0 and did not apply C8 because it is skipped when behaviour_definitions_path is absent.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence` (rule 3: confidence < 0.85). The `multi_domain` signal also fires but low_confidence matches first. `source_only_dynamic_claim` does not fire (Runtime check 0.5, not below 0.5).
- **Execution restriction**: none (`no_escalate=false`, `depth=standard`). This is a Tier 2 card, so the orchestrator decides what further action "escalate" means (for example the M1 probe the card proposes).

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | headline is not an enum token; calibrated 0.58 not below 0.50 |
| C2 | no | none | none | the card excludes no enum; it refutes an evidential mapping |
| C3 | yes | `control_unproven` | Symptom coverage at most 0.5 (already 0.5, no change) | the card cites window 2 as the reference arm and has no `CONTROL-PROOF: yes: <file:line>` |
| C3b | no | none | none | runs-in declared on card lines 11-12 and matches execution-locus.md |
| C4 | yes | `no_prereg_falsifier` | Fix directness at most 0.5 (already 0.5, no change) | M1 and M3 have predictions and outcome mappings; enabling Task 1 has verification and rollback but no linked measurement IDs |
| C5 | no | none | none | card Timestamp is a bare date; card_mtime 2026-11-30T21:01:23Z |
| C6 | no | none | none | no numeric threshold or bracket asserted; "12 of 16" is evidence |
| C7 | no | none | none | environment uncertainty is listed as a grounding gap only |
| C8 | skipped | none | none | input absent: behaviour_definitions_path (file does not exist) |

## Notes

- `assertion_skipped: C8`. The card itself records `behaviour-cite: missing` and caps B at 0.5; had C8 run it would have capped calibrated at 0.5. The orchestrator may treat 0.50 as the conservative value, which is also the card's own figure.
- Not spot-checked by the calibrator: transcript lines (2021, 2424, 2758, 2762, 2797-3615, and the 16 prompt lines), wait-log and peek-log contents, WORKER-CONTRACT.md:307, the test pins, Orca pointer-delivery :215-273.
- The card is honest about its limits: M3 inconclusive, M1 approximate, the real wake path untested. The 0.58 reflects that the central question (does a heartbeat-only wake print a table?) is unobserved. The probe is pre-registered but was not executed on the card's own evidence.
- The REFUTE targets the evidential mapping (O7), not the style rule. The M3a cap is not binding at 0.58.
- Domain coherence differs from the card's self-score (0.5 vs 1.0), based on SAME-ENV no in execution-locus.md and a fix spanning two docs plus tests.
- Defaults recorded: none.
