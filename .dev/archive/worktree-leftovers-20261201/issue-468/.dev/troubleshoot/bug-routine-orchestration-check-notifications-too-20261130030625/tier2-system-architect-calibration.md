# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130030625/tier2-system-architect-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-11-30T03:15:42Z
(Persisted by the parent from the confidence-calibrator's returned report.)

Card frontmatter: claim_class mixed, evidence_class source_static, verdict_direction AFFIRM; all declared, no defaults applied.

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 0.5 | Every cited line verified (see Notes). They show the contract wording, the style rule and the Orca setting defaults, not the code path that produces the noisy pointers. The card says so: halving unmeasured, Orca build UNVERIFIED, issue comment and web-03 context not read. |
| Runtime check | 0.0 | `mixed` takes the min: doc_contract x source_static = 0.5, runtime_behavior x source_static = 0.0. No runnable command; card line 54 "runtime check performed: no". |
| Symptom coverage | 0.5 | Explains where the frequency levers and the noise rule live; a 6 to 7 minute interval gives only a 20 to 40 percent cut, below the 50 percent target; the actual cause of the noise is unmeasured. |
| Reproducibility fit | 0.0 | No reproducer, no transcript; environment-dependent (running Orca build UNVERIFIED); locus SAME-ENV no; M1 pending. |
| Fix directness | 0.5 | In-repo edits are exact (WORKER-CONTRACT.md after line 111, pragmatic.md near line 23, tests/skills/test_worker_contract.py) but the card says "Measure first", the real fix for noise and interval lives in Orca or a separate dashboard issue, and the pragmatic.md edit runs against line 25 of that file (see Notes). |
| Domain coherence | 0.5 | Card self-scored 1.0 but classifies its cause as cross-component (Orca producer, in-repo contract, in-repo output style), with a separate ledger feature: at least two related domains. |

## Stage-2 trace

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.33 | (0.5+0.0+0.5+0.0+0.5+0.5)/6 = 2.0/6 |
| gate_M1: evidence_grounding + 0.30 | 0.80 | not binding |
| gate_M2: runtime_check + 0.30 | 0.30 | binding |
| gated_min | 0.30 | min(0.33, 0.80, 0.30) |
| verdict_cap | none (0.84 would not bind) | `mixed` with a dynamic component; not binding either way |
| **calibrated** | 0.30 | final |
| spot_check_unverifiable | none | local files only |
| structural_flags | none | C1-C8 and C3b evaluated; C6 and C7 borderline but non-binding |

## Confidence

- Self-reported (in card): 0.45 (not used as input)
- **Calibrated (this report)**: 0.30
- Formula applied: min(0.33, 0.80, 0.30) = 0.30; no C-rule adjusted a dimension; no verdict or structural cap was below 0.30.
- Delta: -0.15. The card's own dimension scores nearly match; Domain coherence is lower (0.5 against 1.0). The card's headline 0.45 is above what its Runtime check of 0.0 allows.

## Escalation recommendation

- **Verdict**: ESCALATE
- **Reason**: low_confidence
- **Rubric rule fired**: confidence < 0.85. Also matching: multi_domain (Domain coherence 0.5), not_reproducible (Reproducibility 0.0). `source_only_dynamic_claim` does not match literally (the rule names runtime_behavior and environment_dependent, not mixed). C1 did not fire.
- **Execution restriction**: none.

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | headline states a layered fix; no definite enum token |
| C2 | no | none | none | card excludes no enum; "Alternatives considered" rejects two approaches |
| C3 | no | none | none | no control arm cited; execution-locus.md names none |
| C3b | no | none | none | card line 11 and execution-locus.md:8 give `runs-in=Orca runtime (producer) / coordinator session` |
| C4 | no | none | none | tasklist M1 and Task 1 carry predictions, verification, rollback; card's falsification standard matches M1 without citing the ID; cap non-binding |
| C5 | no | none | none | card Timestamp 2026-11-30T03:14:38Z vs card_mtime 03:14:55Z: not later than mtime + 5 min, not T00:00:00Z |
| C6 | no | none | none | headline asserts no numeric threshold; the "about 7 minutes" ceiling sits in Claim item 2 (cap would be 0.3, equal to the current score, non-binding); bracket not triggered |
| C7 | no | none | none | unknowns named as gaps (Orca build UNVERIFIED, coordinator style "not checked"), not asserted; borderline, non-binding |
| C8 | no | none | none | behaviour rows 1-6 exist with non-empty Status; card cites no row number |

## Notes

- Spot-check (all matched): WORKER-CONTRACT.md:104, 113, 115, 117; orchestration-heartbeat.ts:4-12 and :9; default-global-settings.ts:155-156; pragmatic.md:22 (quote exact) and 23-26.
- W versus L5, read by the calibrator at WORKER-CONTRACT.md:115-117: W = `max(10 min, 2 x median interval)` (or `expect_silence_min`, capped at 45); 5 minutes gives W = 10; 10 minutes gives W = 20, above the 15 minute mark of line 117. Orca accepts only integer intervals (`Number.isSafeInteger`, orchestration-heartbeat.ts:24), so 7 is the integer ceiling (W = 14) and 8 gives W = 16. "Contradicts itself" is stronger than the text supports: W is the no-token-change window for S1, S3, S6; the 15 minute mark runs from the last semantic change and can be met by a named state (for example S11, line 132) or an L5 report; `expect_silence_min` also exists. A tension the contract must resolve, not a strict contradiction. No score changed.
- Missed conflict: the card says `consistency_with_docs: aligned` and does not mention pragmatic.md:25, "There is no general exemption for coordinators, for other skills or for file output." The card's Proposed Fix item 2 adds exactly such an exemption; it would reverse a stated design decision or restate the exemption inside the same assignment and sweep conditions. Part of why Fix directness stays 0.5.
- Inference marked as fact: that the style forces a table on every routine check, and that the contract cannot override the style. No transcript supplied; the card does not show a tool-call-only turn counts as a "response" under line 22 and admits the coordinator's style was not checked.
- Not re-run by the calibrator: the card's negative searches (the `*dashboard*` glob, the ledger regex), the web-03 file, the 2026-11-24 issue comment. Unverified by it, as by the card.
- Inputs: none absent; `bracket.md` does not exist beside the tasklist; no assertion skipped. Not checked: running Orca build, live coordinator settings.
