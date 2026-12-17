# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-12-15T15:07:47Z

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 0.5 | The script half checks out against the source. The calibrator read /usr/local/bin/coordinator-ensure at :16-20, :65, :73-74, :123-126, :140-142 and :155, ccsession-orca:164-190, ccsession:813-839, net.py:44, relay.py:254, WORKER-CONTRACT.md:99-108 and :442, and log line 369 ("starting one", 2026-12-13T20:40:02Z). The other half does not: the card says late Orca restores pile up, and that is inferred (the card itself says "inferred, not observed"). One citation fails: WORKER-CONTRACT.md:326 is the merge-order rule, not a limit on the coordinator closing terminals. |
| Runtime check | 0.5 | The card is `mixed`. The runtime part rests on `log_evidence`, which the cross-tab scores 0.5, and the minimum of the two parts is 0.5. The card says "Runtime check performed?: no", and the P1-exact, P1-ref and P3-exact probes are pending. No executed reproducer and no named test run. |
| Symptom coverage | 0.5 | It explains the missing resume and the fresh launch at 20:40:02Z. It does not explain the other terminals behind the count of 22, nor session ebb78f4f, which the card says has no producer. Part (3), ownership of all worktrees under one Run, has "no mechanism" in the card's own words. |
| Reproducibility fit | 0.5 | The trigger is deterministic: the log shows the same pattern after restarts on 2026-12-09, 2026-12-10 and 2026-12-13. No reproducer was run, the failing workspace (ironflow-gd) is unreachable, and the restore timing is Orca's and unobserved. Kept at 0.5, not 0.0, because the script's own behaviour is deterministic. |
| Fix directness | 0.5 | The fix is in the right area: a new read-only verb plus a paired change outside this repo (in the Coder repo). The card's own "Open gap" says the way to resume by session id is unverified, and the fix needs a second repo. |
| Domain coherence | 0.5 | It spans script logic, Orca runtime behaviour (restore timing), the ask-net automation config and Run ownership. The card splits two of these into separate cards. That is two or more related domains. The card's own 1.0 mixes up "the sources agree" with "single domain". |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.42 | (0.5 + 0.0 + 0.5 + 0.5 + 0.5 + 0.5) / 6 = 0.4167. Runtime check is 0.0 because C2 fired; the unadjusted mean is 0.50. |
| gate_M1: evidence_grounding + 0.30 | 0.80 | 0.5 + 0.30 |
| gate_M2: runtime_check + 0.30 | 0.30 | 0.0 (after C2) + 0.30 |
| gated_min | 0.30 | M2 is binding |
| verdict_cap | 0.84 (not binding) | Applied conservatively for the runtime part of the `mixed` claim (AFFIRM). Calibrated is below it either way. |
| **calibrated** | 0.30 | No fired cap is lower than 0.30; C6, C7 and C8 did not fire |
| spot_check_unverifiable | none | No remote URLs cited |
| structural_flags | `unproven_exclusion:P2`, `unproven_exclusion:P1`, `headline_definite_low_confidence` | C2 sets Runtime check to 0.0 before the formula. C1 forces ESCALATE. |

## Confidence

- **Self-reported (in card)**: 0.55 (read, not used as an input).
- **Calibrated (this report)**: 0.30
- **Formula applied**: `min(mean, EG + 0.30, RC + 0.30)` on the adjusted dimensions, with Runtime check set to 0.0 by C2: min(0.42, 0.80, 0.30) = 0.30. The 0.84 verdict cap does not bind, and no structural cap is lower than 0.30.
- **Delta**: -0.25. Without C2 the figure would be 0.50 (delta -0.05). The extra drop comes from the card excluding producers P1 (for later runs) and P2 without citing an exit-statement line.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: C1 in /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/agent-assertions.md forces ESCALATE at final calibrated 0.30. The rubric's own first matching rule is also ESCALATE: "`--depth deep` set -> ESCALATE (`escalation_reason: forced_by_depth_deep`)". Rubric rule 3 would also fire, since confidence is below 0.85 and Domain coherence is 0.5.
- **Execution restriction**: none (`no_escalate=false`, depth `deep`).

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | yes | `headline_definite_low_confidence` | Recommendation forced to ESCALATE (reason `low_confidence`). | tier1-hypothesis.md:1 (headline), calibrated 0.30 < 0.50. The headline names no P-id, only the mechanism in words, so this is a judgement call; the outcome is the same as the forced depth-deep escalation. |
| C2 | yes | `unproven_exclusion:P2`, `unproven_exclusion:P1` | Runtime check := 0.0. | tier1-hypothesis.md:27 excludes P2 ("did not fire: no 'creating' line") and tier1-hypothesis.md:20 excludes P1 for later sessions ("no 'starting one' after 20:40:02Z"). The card cites no exit-statement file:line for either; the exit statements are only in producers.md (:12, :13 of that file). For P2 those lines (:77/:84) are not the real reason it is skipped, which is the `[ -z "${row}" ]` test at coordinator-ensure:81. |
| C3 | no | none | none | The card cites no control arm; execution-locus.md:8 says "CONTROL-PROOF: no". |
| C3b | no | none | none | tier1-hypothesis.md:11 `runs-in=/usr/local/bin/coordinator-ensure:155 @ cron of the IronClaude workspace` |
| C4 | no | none | none | diagnosability-tasklist.md rows carry predictions and outcome mappings; Task 1 and Task 2 have verification and rollback. The M1 row is optional and informational and has no outcome mapping, a small gap that does not block status. |
| C5 | no | none | none | Card Timestamp 2026-12-15T15:07:20Z against card_mtime 2026-12-15T15:07:41Z: not later than mtime + 5 min, and not T00:00:00Z. |
| C6 | no | none | none | bracket.md does not exist; the tasklist says "Bracket: Not triggered". The "600 s" in the headline is a configured constant verified at coordinator-ensure:140-142, not a failure threshold. |
| C7 | no | none | none | The environment properties the card names point to rows M1, P1-exact, P1-ref and P3-exact. The rule's "2x2 row" is not defined in the inputs; a cap of 0.5 would not change the 0.30 result. |
| C8 | no | none | none | behaviour-definitions.md rows 1, 2 and 3 each have a non-empty Status and match the card's citations. |

## Notes

- Citation that does not verify: src/superclaude/core/WORKER-CONTRACT.md:326 is not about the coordinator's use of terminal close; it is the 2026-12-02 merge-order rule. The card needs to correct it or drop the claim.
- Minor citation looseness: docs/user-guide/ccsession.md:108 says a relaunched tab reopens its own session; the "within the wait" assumption is in the script header (coordinator-ensure:16-20), not in that docs line. The card's "conflicts" statement is still fair.
- Not re-verified: the O5 session counts, the O10 session-file timestamps and the "starting one" tally are parent-captured. Only log lines 362-373 were checked, and they confirm line 369 ("starting one" at 20:40:02Z).
- Card strengths: it states its own grounding gaps, lists a falsification standard, and says "inferred, not observed" for the Orca restore claim.
- Not checked: Orca internals, the automation run records and ironflow-gd.

<!-- persisted by the parent from the confidence-calibrator return; full-schema report (six dimensions, Stage-2 trace, C1-C8 + C3b table) -->
