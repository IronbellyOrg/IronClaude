# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/tier2-root-cause-analyst-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-11-30T20:01:14Z

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | I re-read the primary citations and they match. WORKER-CONTRACT.md :124 (S3 "empty prompt"), :132 (S11 "no typed input"), :139 (A3), :141 ("Without a positive idle identification, skip to A4"), :173 ("Empty input ... alone is never permission to type"), :174 (S12 "an empty prompt"), :200 ("screen text alone"), :321 and :323-324 ("idle-prompt probe shows an idle, empty prompt") all say what the card quotes. The captures match too. D4 line 19 is `❯ MARKER-942-DRAFT`. D2real-766 line 89 is `❯ Refresh result.md now`. D1 line 16 is `❯ Try "refactor ccsession"`. D8 lines 11 and 25 are history `❯` rows, line 29 is `❯ 1.`, and line 36 is the dialog hint. D4's footer (line 21) lacks `· ← 1 agent`, and D8 ends on a rule line (line 37). The card's self-score of 0.5 is too low. I did not open its secondary citations (the docs lines, D7, D2real-891, the test at :4007). |
| Runtime check | 0.5 | The cross-tab for `mixed` with `runtime_trace` nominally gives min(1.0, 1.0) = 1.0. The anchor for 1.0 is a reproducer with captured output that reproduces the symptom, and that is not met. The captures show only that a suggestion and a draft read alike. The coordinator hold-back was never reproduced. The card says "Runtime check performed?: no". The incident environment is unknown (locus SAME-ENV: unknown), which is the `environment_dependent` half. I therefore used 0.5, because the traces are real but from other sessions. This departs from the nominal cross-tab value. |
| Symptom coverage | 0.5 | The card explains the hold-back through the undefined term and the identical read shape. It admits the incident text was never captured and that "mistook it for unsent user text" is only inference. It also does not say which gate fired. |
| Reproducibility fit | 0.5 | The read shape is deterministic across the 7 captures (draft absent, same row shape). No reproducer of the incident exists, and D6 was not tested. The captures stand in for the incident. |
| Fix directness | 0.5 | The fix is a definition of "empty prompt" in WORKER-CONTRACT.md plus a test pin. That is the right file, but it only makes the hold-back deterministic and does not restore prompting. The card itself names the better root remedy (turn suggestions off at launch) as outside this repo and unverified. |
| Domain coherence | 0.5 | The card spans a contract-text gap and a tool-read property (Claude Code and Orca versions). Its own claim class is `mixed`, and its alternative remedy sits in a third place (worker launch settings). That is two related domains, so 0.5, not the card's 1.0. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.58 | (1.0+0.5+0.5+0.5+0.5+0.5)/6 = 0.583 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | does not bind |
| gate_M2: runtime_check + 0.30 | 0.80 | does not bind |
| gated_min | 0.58 | the mean binds |
| verdict_cap | none | M3a needs `claim_class: runtime_behavior`. The card is `mixed` and AFFIRM, so the 0.84 cap does not apply. It would not bind at 0.58 anyway. |
| **calibrated** | 0.50 | 0.58 reduced to 0.50 by the C7 cap |
| spot_check_unverifiable | none | the card cites no remote URLs |
| structural_flags | C7 `uncited` | caps calibrated at 0.5. C1, C2, C3, C3b, C4, C5, C6 and C8 did not fire. |

## Confidence

- **Self-reported (in card)**: 0.60. Read but not used as an input.
- **Calibrated (this report)**: 0.50
- **Formula applied**: `min(0.58, 1.30, 0.80)` = 0.58 using the assertion-adjusted dimensions. These are unchanged from the raw scores, because no C-rule altered a dimension. The verdict cap does not apply. The C7 cap of 0.5 then gives min(0.58, 0.50) = **0.50**.
- **Delta**: -0.10. The card scored its evidence grounding too low (it is verified), but its runtime, symptom, reproducibility, fix and domain scores are 0.5 each. The mean and C7 pull the result below 0.60.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: § Escalation decision, rule 3, "`confidence < 0.85` → ESCALATE (`escalation_reason: low_confidence`)". Rule 3's `multi_domain` (Domain coherence ≤ 0.5) also matches, but `low_confidence` is listed first. Rule 3's `source_only_dynamic_claim` does not fire, since `runtime_check` is not below 0.5.
- **Execution restriction**: none. `--no-escalate` is false and depth is standard. This is a Tier 2 card, so the orchestrator decides what a further escalation means. The card itself says to treat it as a Tier 2 agreement, not independent confirmation, because it shares Tier 1's captures.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | — | — | the calibrated score is 0.50, not below 0.50, and the headline has no definite enum token |
| C2 | no | — | — | the card rejects the footer marker (card line 96) on grounds of one capture, and excludes no cause enum |
| C3 | no | — | — | the card cites no control arm. It says the D4-versus-D2real comparison is not a same-session control (card line 66). Locus file line 8 names no control arm. |
| C3b | no | — | — | `runs-in=` is declared on card line 11 and in /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/execution-locus.md:8 |
| C4 | no | — | — | the card adds no instrumentation. Tasklist rows D1-D8 carry value-if-true and value-if-false (diagnosability-tasklist.md:21-28). Task 1 names D6 and gives verification and rollback (:51-55). |
| C5 | no | — | — | card timestamp 2026-11-30T20:00:39Z equals `card_mtime` and is not T00:00:00Z |
| C6 | no | — | — | the headline asserts no numeric threshold, and the tasklist says the bracket is "Not triggered" (:34). I did not open `bracket.md`. |
| C7 | yes | `uncited` | calibrated capped at 0.5 | The card names environment properties (Claude Code 2.1.332 and Orca 1.4.245 read shape, card lines 7 and 11) and cites no 2x2 row. This is a mechanical reading: no 2x2 row exists in the supplied inputs. It cites only capture files and behaviour rows. |
| C8 | no | — | — | the card cites behaviour rows 1 and 2, and both exist with a non-empty Status (behaviour-definitions.md:5-6) |

## Notes

- **Claim class**: the card declares `mixed` and `runtime_trace`, and I did not redetermine them. Nothing needs the static-defect misdeclaration flag. Defaults used: none. `claim_class`, `evidence_class` and `verdict_direction` are all declared.
- **Inputs**: all optional inputs were supplied, so no `input_absent` entries. The `bracket.md` beside the tasklist was not read.
- **Citation spot-check**: all primary citations verified, as listed above. Not verified by me: `docs/designs/issue-watcher-status-pipelines.md:178,193`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:842,864`, the D7 and D2real-891 captures, `tests/skills/test_worker_contract.py:4007`, and the absence of a `draft` or style key across every `tailRows` entry. I read the first part of each capture only. The card flags the test line and the D7 and D2real-891 captures as unopened. The `orca_worktree.py` claim is second-hand from Tier 1.
- **Minor inaccuracy**: the card lists :132 and :141 as gates that "need an idle, empty prompt". They are the vetoes (no typed input), not prompt-empty requirements. This does not change the conclusion.
- **Independence**: the card shares Tier 1's capture set, so agreement with Tier 1 adds little independent weight.
- **Decisive missing evidence**: the incident's own screen text, and the D6 same-session suggestion-then-typing capture. The tasklist reports D6 as not tested.
- **Nominal runtime cross-tab value**: 1.0. I lowered it to 0.5 for the reasons above. Even at 1.0 the mean (0.67) and the C7 cap (0.50) would still give ESCALATE.

<!-- persisted by the orchestrator on receipt, 2026-11-30T20:03Z; returned by confidence-calibrator -->
