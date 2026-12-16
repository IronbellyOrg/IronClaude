# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/tier2-system-architect-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-15T15:22:15Z

## Per-dimension scores

Declared on the card: `claim_class: mixed`, `evidence_class: source_static + log_evidence`, `verdict_direction: AFFIRM`. No static_defect misdeclaration found.

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Every code citation was read and each snippet matches: coordinator-ensure `:65` counts by worktree only, `:125` only logs WARN, `:140-142` is the 600 s grace and `:155` is the `agent launch --prompt`; also `net.py:44` and `:87-88`, `relay.py:231-241` and `:254`, `ccsession:734` and `:813-839`, `ledger.py:75-83`, `WORKER-CONTRACT.md:99-103, 442, 447, 453, 463, 464`, and `sweep-engine.md:125,149`. The launch at 20:40:02Z is confirmed by the parent-captured log (O4 and O10). Weak spots, none decisive: Orca's restore mechanism (M1) is inferred, `run_194a4f5c4a71` is "not re-checked" on the card, and the `ccsession.md:108` cite is overstated (see Notes). |
| Runtime check | 0.0 (cross-tab value 0.5, set to 0.0 by C2) | Cross-tab for `mixed` is the lowest of the component cells. The runtime component (Orca restore timing, the P1 launch) rests on parent-captured logs, which is `log_evidence`, so 0.5. The card says "Runtime check performed?: no", and there is no executed reproducer or named test. The tasklist rows (P1-exact, P1-ref, P3-ref) are all pending. C2 fired, so the final value is 0.0. |
| Symptom coverage | 0.5 | The card explains no resume (P1) and the pile-up (count only warns, late restores). It admits that about 13 of the 22 terminals are unidentified, that `wait-restore` does not itself resume, and that P3 is undetermined. The screenshot sessions were created on Dec 11, 12 and 13, which one restart race does not obviously explain. |
| Reproducibility fit | 0.5 | No reproducer was attempted. The launch-after-grace trigger is repeatable and shows in this host's log three or more times (Dec 9, Dec 13). The restore timing is not deterministic (2 to 20 hours late). The failing workspace (ironflow-gd) is unreachable. |
| Fix directness | 0.5 | The fix is a new verb module plus tests, a contract edit and a paired change in the Coder repo. Part of it (the L3 attach, a true resume) depends on Orca verbs that are not confirmed. In the right area but broader than one localised change. |
| Domain coherence | 0.5 | The cause and fix span the Coder cron script, the superclaude CLI, the Orca automation and runtime, and the WORKER-CONTRACT ownership rule, across two repos. The card's self-score of 1.0 measures agreement of the evidence, not the number of domains. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.50 | Uses the adjusted dimensions (1.0, 0.0, 0.5, 0.5, 0.5, 0.5). Before the C2 adjustment the mean is 0.58. |
| gate_M1: evidence_grounding + 0.30 | 1.30 | Not binding |
| gate_M2: runtime_check + 0.30 | 0.30 | Binding, after C2 sets Runtime check to 0.0 |
| gated_min | 0.30 | min(0.50, 1.30, 0.30) |
| verdict_cap | none | `claim_class` is `mixed`; treated as runtime_behavior AFFIRM, the 0.84 cap would not bind. |
| **calibrated** | 0.30 | After structural caps: none lower than 0.30 (C6 and C7 not fired; they would be at most 0.3 and 0.5 anyway) |
| spot_check_unverifiable | none | No remote-URL citations. |
| structural_flags | `unproven_exclusion:P2`, `headline_definite_low_confidence` | C2 and C1 fired. |

## Confidence

- **Self-reported (in card)**: 0.50 (read, not used as an input).
- **Calibrated (this report)**: 0.30
- **Formula applied**: `min(mean(all_six), evidence_grounding + 0.30, runtime_check + 0.30)` with Runtime check = 0.0 after C2 gives min(0.50, 1.30, 0.30) = 0.30.
- **Delta**: -0.20. The only cause is C2. Without it, the cross-tab Runtime check of 0.5 would give min(0.58, 1.30, 0.80) = 0.58.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: `refs/agent-assertions.md` C1 (`headline_definite_low_confidence`) forces ESCALATE at final confidence 0.30. Independently, the rubric also gives ESCALATE: "`--depth deep` set" (`forced_by_depth_deep`) and "`confidence < 0.85`" (`low_confidence`).
- **Execution restriction**: none.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | yes | `headline_definite_low_confidence` | Recommendation forced to ESCALATE (reason `low_confidence`); final calibrated is 0.30, below 0.50 | The card headline states P1, P3 and M1 as definite causes. The body says P3 is "undetermined" and M1 is "recalled, not load-bearing". |
| C2 | yes | `unproven_exclusion:P2` | Runtime check := 0.0 | The card ("P2 (`:102`) did not fire (no "creating" line)") gives no file:line for P2's exit statement. producers.md puts that at `coordinator-ensure:77`/`:84`. The P2 rows of diagnosability-tasklist.md are still pending. |
| C3 | no | none | none | The card cites no control arm. execution-locus.md has `CONTROL-PROOF: no: none` for arm 1, which the card does not use. |
| C3b | no | none | none | `runs-in=/usr/local/bin/coordinator-ensure:155 @ cron ...` is stated, so the locus is known. |
| C4 | no | none | none | The rows of diagnosability-tasklist.md have value-if-true, value-if-false and an outcome mapping. P2-exact is explicitly justified as unknown. Tasks 1 and 2 link rows and carry verification and rollback. |
| C5 | no | none | none | Card Timestamp is 2026-12-15T15:10:56Z, before card_mtime 15:11:19Z. The comment in the card records that the worker's later 15:20:00Z line was already replaced. |
| C6 | no (borderline) | none | none | bracket.md does not exist. The headline's "600 s" is a configured default read from `coordinator-ensure:140`, not a bracketed threshold. If the cap applied it would be 0.3, the same as the current score. |
| C7 | no (borderline) | none | none | Orca environment claims cite behaviour-definitions rows 2 and 3 and M1. Two environment statements have no row: "301 session files" and "version skew". If the cap applied it would be 0.5, above the current 0.30. |
| C8 | no | none | none | The card cites rows 1, 2 and 3; behaviour-definitions.md has all three with non-empty Status. |

## Notes

- Spot-check result: every code citation read matched its snippet. Overstated or unverified: `docs/user-guide/ccsession.md:108` says the tab reopens its session after a workspace restart, and says nothing about reopening "within the wait" (only the script comment `coordinator-ensure:16-20` assumes that); the precedent Run `run_194a4f5c4a71`, the "grep for `wake-check` found none" claim, the Coder issues 516, 531 and 552, the Coder "test-82", and the "301 session files" count (it appears in wave1_6-branch-B.md, not in the artifacts supplied to the calibrator) were not verified. The absence claim "only Orca-side link ... `resource.worktreeId`" rests on `ledger.py:75-83` plus the card's own search.
- Headline and body disagree: the headline asserts P3 ("the ask-net job opens its own session") as a definite cause. The body and the evidence say P3 is undetermined (job disabled, run record not read, producers.md P3, O11).
- P2 exclusion rests on pending evidence: the card excludes P2 from a log absence, and the tasklist's P2 check rows are still pending. This is why C2 fired.
- Behaviours without definition rows: "`worker-start` allows one agent per worktree" and "no verb attaches a worktree to a Run" come from contract text and an `--help` read (O11). Only the Orca restore and launch behaviours have rows (2 and 3, both "recalled, not load-bearing"). C8's trigger did not fire.
- Defaulted inputs: none. bracket.md is absent.
- Not checked: Orca internals, the automation run record, ironflow-gd, the Coder repo.

<!-- persisted by the parent from the confidence-calibrator return -->
