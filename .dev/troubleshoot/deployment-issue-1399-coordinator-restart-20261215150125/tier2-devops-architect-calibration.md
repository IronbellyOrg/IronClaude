# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/tier2-devops-architect-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-15T15:22:15Z

Fields read from the card: `claim_class: mixed`, `evidence_class: source_static plus log_evidence`, `verdict_direction: AFFIRM`. All three are declared, so no defaults were applied.

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 0.5 | The calibrator read and confirmed the script citations (coordinator-ensure :16-20, :24, :29, :51-56, :59, :65, :77, :84, :102, :113, :117-157, :121, :130-142, :155), the ccsession citations (`ccsession:411-413`, `:734-742`, `:744-773`, `:779-780`, `:791`, `:804-806`, `:824`, `:828`), `ccsession-orca:164-190`, `WORKER-CONTRACT.md:103`, `:330` and `:442`, `net.py:44`, `docs/user-guide/ccsession.md:108` and `sweep-engine.md:115`. Two attributions do not hold. The card says "O10 shows the Coordinator project folder holds 301 session files", but O10 in `tier1-observation.md` lists only 8 session files and gives no count of 301. It also says the lone connected terminal is "2471fb62 (O6)", but O6 shows only the title `Coordinator-1213-204041-06d1`; the link to 2471fb62 comes from O10. The premise the fix rests on, that a tab record for 2471fb62 exists with the live handle, is unobserved (TAB-REC is pending). |
| Runtime check | 0.5 | `claim_class: mixed` with `source_static` plus `log_evidence`. By the cross-tab, the decision-logic part is `static_defect` (log_evidence gives 1.0) and the Orca restore and launch part is `runtime_behavior` (log_evidence gives 0.5); the minimum is 0.5. The card has runnable probe rows (TAB-REC, TL-all, AL-ARGS, SC-PATH, M1) but no captured output, and says "Runtime check performed?: no". |
| Symptom coverage | 0.5 | It explains why a fresh session is launched after the 600 s wait and adds a one-creation limit. By its own admission it does not stop the pile-up of old sessions from Orca's late restore (M1), and does not deliver a resume that launches, closing extras, or Run ownership. |
| Reproducibility fit | 0.5 | The script path is deterministic and visible in the log (O4). No reproducer was run. The failing Coder workspace is unreachable, and the late-restore timing depends on the environment. |
| Fix directness | 0.5 | The decision change targets the script lines :117-157, but the edit lives in the Coder repo and cannot be made from here. It needs a new CLI verb and a cron-PATH install (SC-PATH unverified). Resume-by-launch (AL-ARGS) is left open. |
| Domain coherence | 0.5 | The card self-scores 1.0, but the fix spans this repo's CLI verb, a shell script in a separate repo, cron deployment and Orca runtime behaviour. Two or more related domains scores 0.5 under the rubric. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.50 | (0.5 x 6) / 6 |
| gate_M1: evidence_grounding + 0.30 | 0.80 | always applies |
| gate_M2: runtime_check + 0.30 | 0.80 | always applies |
| gated_min | 0.50 | min(0.50, 0.80, 0.80) |
| verdict_cap | none | The card declares `mixed`, not `runtime_behavior`; a 0.84 AFFIRM cap would not bind. |
| **calibrated** | 0.50 | final, after structural caps (none lowers it) |
| spot_check_unverifiable | none | no remote-URL citations |
| structural_flags | `no_prereg_falsifier` (C4, no effect) | C7 non-binding in any reading; see Notes for the C2 borderline |

## Confidence

- **Self-reported (in card)**: 0.55 (read, not used as an input).
- **Calibrated (this report)**: 0.50
- **Formula applied**: `min(mean(all_six), evidence_grounding + 0.30, runtime_check + 0.30)` = min(0.50, 0.80, 0.80) = 0.50. No structural cap lowers it.
- **Delta**: -0.05. The gap comes from Domain coherence (1.0 on the card, 0.5 here) and from the two attributions that do not match the observation file.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `forced_by_depth_deep`
- **Rubric rule fired**: "Forced escalation: `--depth deep` set -> ESCALATE (`escalation_reason: forced_by_depth_deep`)." Rule 1 (hard stops) did not match. The signal rules would also fire: `confidence < 0.85` gives `low_confidence`, and Domain coherence at 0.5 gives `multi_domain`.
- **Execution restriction**: none.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | none | none | Calibrated is 0.50, which is not below 0.50. The card title names a mechanism, not an enum token. |
| C2 | no | none | none | The card excludes P2 and cites both exit lines (`coordinator-ensure:77`, `:84`). For P3 it says "not excluded". See the Notes borderline. |
| C3 | no | none | none | The card cites no passing control arm; execution-locus.md Arm 1 has `CONTROL-PROOF: no`. |
| C3b | no | none | none | `runs-in=/usr/local/bin/coordinator-ensure:155 @ cron of the IronClaude workspace` is stated. |
| C4 | yes | `no_prereg_falsifier` | Fix directness capped at 0.5 (already 0.5, so no change). | The card's pending rows AL-ARGS and SC-PATH have no true/false prediction or outcome mapping, and TL-all has no prediction. The 7 rows of diagnosability-tasklist.md and Tasks 1 and 2 pass. |
| C5 | no | none | none | Card Timestamp 2026-12-15T15:10:26Z is not later than card_mtime 2026-12-15T15:10:52Z plus 5 minutes and not `T00:00:00Z`. |
| C6 | no | none | none | bracket.md does not exist; the "600 s marker" is a configured value (`coordinator-ensure:140`), not a failing threshold. |
| C7 | no | none | none | Environment properties are tied to named rows (SC-PATH, M1, TL-all) and `sweep-engine.md:115`. A stricter reading would cap at 0.5, which equals the calibrated score. |
| C8 | no | none | none | The card cites behaviour-definition rows 1, 2 and 3; all exist with non-empty Status. |

## Notes

- Mismatched attributions: "301 session files" is not in `tier1-observation.md` O10 (O10 lists 8 files modified after 2026-12-13 20:00); "2471fb62 (O6)": O6 shows only the title, and the id-to-terminal link is inferred from O10 and the 20:40 label time. (The "301 session files" figure comes from wave1_6-branch-B.md, which says 301 transcript files in that folder; it is a fact of that branch file, not of O10.)
- Stale probe label: the falsification standard names `Coordinator-1213-204041-06d1`; O11 shows today's title is `COORD-Ironclaude-2`. The handle is the stable key.
- Not read by the calibrator: `tests/asks/test_sentinel_pins.py`, `tests/paid/test_harness.py`, `sweep-engine.md:134` and `:164`. They drive no score.
- Small line offset: the card cites `ccsession:733-735`; the comment reads at 731-733.
- Early-return limit: today the script exits at `coordinator-ensure:113` for this host (O11, branch renamed by Orca), so it never reaches the session section here. The card lists this as a risk.
- C2 borderline: the card says P3 "is not excluded" but also that, because the job is disabled (O11), it "explains none of the observed steps". That reasons from the job's state, not from the exit statement at `net.py:46-47`. If read as an exclusion, C2 fires, Runtime check becomes 0.0, and calibrated drops to about 0.30. The ESCALATE verdict stays the same.
- Claim-class declaration: `mixed` accepted. All optional inputs were present except bracket.md.

<!-- persisted by the parent from the confidence-calibrator return; the parenthetical in the first Notes bullet is the parent's clarification of where the 301 figure comes from. -->
