# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/tier2-root-cause-analyst-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-15T15:22:15Z

Declared by the card: `claim_class: mixed`, `evidence_class: log_evidence` plus `source_static`, `verdict_direction: AFFIRM`. All three are explicit; `mixed` is not `static_defect`.

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | The calibrator re-read the cited sources and every citation checked matched. In `daemon.log:10618-10662` there are exactly 17 Coordinator creations: 8 with commandLength 70 (the 8 ids in E1) and 9 with 105 (the 9 ids in E1). The five earlier tabs (`c4bce4dd`, `serve-43ef958f`, `2f54139c`, `88162dbb`, `LqcTHgFM`) are at `:10577`, `:10588`, `:10596`, `:10601` and `:10604`, and 5 + 17 = 22. The closure sequence at `:10670-10713` reproduces the O5 steps of 18 at 21:20 and 1 at 21:25. `coordinator-ensure.log` lines 369-373 match. The `ebb78f4f` transcript lines 1-14 match. Script `:65`, `:123-126` and `:151-155` match, and so does `ccsession:734-772`. Limits: the E2 earlier `session-created` lines have no line numbers and could not be located, and the Orca restore mechanism itself is unreadable. |
| Runtime check | 0.5 | Cross-tab for `mixed` is the minimum of its two parts. The runtime part (why Orca restores when it does) with `log_evidence` gives 0.5. The card states "no executed reproducer"; `M1-TRIGGER` and `T-LIST-DISCONNECTED` are pending. |
| Symptom coverage | 0.5 | It explains why there are 22 sessions and why "the previous session" has no single answer. It leaves open the Run ownership part, 14 of the 22 terminals with no session file, and the owner's workspace. `serve-43ef958f` is not tied to a tab, so "21 old tabs" is verified for 20 tab ids. |
| Reproducibility fit | 0.5 | The growth is deterministic across restarts (O5 and earlier hourly samples), but no reproducer was attempted. Restore delay varies from 2 to 20 hours and its trigger is unobserved. Borderline 0.0; kept at 0.5 because the pattern recurs in this host's logs. |
| Fix directness | 0.5 | The fix is a new standing-coordinator record, a new `superclaude` verb and module, edits to a script in the Coder repo (outside this repo), and new tests. The card says "resuming by id ... is not attempted", and a stock of old tabs "still replays until closed". Its own falsifier says the real defect may be missing tab cleanup. |
| Domain coherence | 0.5 | The cause spans Orca's runtime tab persistence and restore, the cron launch script (with a grace-timer race), and ccsession tab records; the fix spans two repos. The card self-scored 1.0 because "log, source and producer menu agree", which measures agreement, not number of domains. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.58 | (1.0 + 0.5 + 0.5 + 0.5 + 0.5 + 0.5) / 6 = 0.5833 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 0.80 | not binding |
| gated_min | 0.58 | min of the three above |
| verdict_cap | none | claim_class is `mixed`, not `runtime_behavior`; if read as runtime_behavior AFFIRM the 0.84 cap would not bind either |
| **calibrated** | 0.50 | gated_min 0.58, then the C7 cap of 0.50 binds |
| spot_check_unverifiable | none | the card cites no remote URLs |
| structural_flags | C4 `no_prereg_falsifier`, C7 `uncited` | C4: Fix directness at most 0.5 (already 0.5). C7: calibrated at most 0.5 (binding). C1, C2, C3, C3b, C5, C6 and C8 did not fire. |

## Confidence

- **Self-reported (in card)**: 0.60 (read, not used as an input).
- **Calibrated (this report)**: 0.50
- **Formula applied**: `min(mean(all_six), evidence_grounding + 0.30, runtime_check + 0.30)` = min(0.58, 1.30, 0.80) = 0.58, then the minimum with the fired C7 cap (0.50) gives 0.50.
- **Delta**: -0.10. The card over-scored Domain coherence at 1.0, and the C7 cap pulls the final number from 0.58 to 0.50.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `forced_by_depth_deep`
- **Rubric rule fired**: "Forced escalation: `--depth deep` set -> ESCALATE (`escalation_reason: forced_by_depth_deep`)". No hard stop applies. Rule 3 would also fire on `confidence < 0.85` and on Domain coherence at 0.5 (`multi_domain`).
- **Execution restriction**: none.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | none | none | Calibrated 0.50 is not below 0.50; the headline carries counts, not an enum token. |
| C2 | no | none | none | The P2 exclusion cites `/usr/local/bin/coordinator-ensure:81` (`if [ -z "${row}" ]; then` guards the `:102` create); the P1 exclusion for `ebb78f4f` cites the log (`coordinator-ensure.log:369-373`) and script `:123-126`. producers.md lists `:77`/`:84` as P2's exit; under the stricter reading C2 would set Runtime check to 0.0 and cap at 0.30; the verdict stays ESCALATE either way. |
| C3 | no | none | none | The card cites no control arm; execution-locus.md has `CONTROL-PROOF: no: none`. |
| C3b | no | none | none | The card names a `runs-in` for both the Orca restore and the cron launch. |
| C4 | yes | `no_prereg_falsifier` | Fix directness at most 0.5 (already 0.5, not binding) | The card names probe rows `T-LIST-DISCONNECTED`, `M1-TRIGGER` and `CMD-LEN` with no true/false prediction or outcome mapping. None of these three ids appears in diagnosability-tasklist.md at the time of calibration (it has P1/P2/P3 exact and ref rows plus CONTROL; M1 is informational with a justified unknown). |
| C5 | no | none | none | Card Timestamp 15:21:38Z is earlier than card_mtime 15:22:08Z plus 5 minutes, and not T00:00:00Z. |
| C6 | no | none | none | The headline carries counts, not a threshold; the tasklist says "Bracket: Not triggered". |
| C7 | yes | `uncited` | Calibrated at most 0.5 (binding: 0.58 becomes 0.50) | The card names environment properties (Orca restores with no client attach, saved tabs persist and replay in bulk, restores "not timer-driven") and cites only the three ids above, which were not rows of diagnosability-tasklist.md at calibration time. |
| C8 | no | none | none | The card cites rows 3, 4 and 5; all exist in behaviour-definitions.md with a non-empty Status. |

## Notes

- Spot-checks made (five citation groups): `daemon.log:10565-10714`, `coordinator-ensure.log:365-376`, `/usr/local/bin/coordinator-ensure` (whole file), `ebb78f4f-...jsonl:1-14`, and `ccsession:730-774`. All matched. Small wording points: E4 says the session "ended at daemon `:10712`"; `:10712` is `session-killed` at 21:21:06.517 and the `operator_close` exit record is `:10713`. The range `10587-10662` in E1 also contains non-Coordinator sessions; only the Coordinator ids were counted.
- Count contradiction resolved in the card's favour: 17 creations in the 16:39 burst were confirmed. producers.md mechanism row M1 and wave1_6-branch-B.md still say "13 terminals"; that figure is stale.
- Arithmetic cross-check by the calibrator: 22:45 gives 2, 00:35 gives 3, 01:55 gives 5, 16:40 gives 22, 21:20 gives 18, 21:25 gives 1. That fits only if `serve-43ef958f` is counted as a Coordinator terminal and `serve-d1171983` (no command) is not. The kills at `:10670-10712` are 22 sessions, 21 counted plus `serve-d1171983`, leaving `c4bce4dd`. This supports the card but is a fit, not proof of which tab `serve-43ef958f` belongs to.
- commandLength 70 does not tell P1 from a restore: P1's own launch of `c4bce4dd` (`:10577`) has commandLength 70, the same as the 8 restored plain-start tabs. The card leans on tab-id age (E2), whose earlier-creation facts could not be re-verified (no line numbers).
- Headline overreach, mild: "21 old Orca tabs restored in bulk" is verified for 20 tab ids; only 17 of the 21 came in one burst. `2f54139c` produced a new empty session (`ebb78f4f`), which the card admits means restore and new session are not exclusive.
- Probe-row ids: three row ids the card relies on were absent from the tasklist at calibration time (`T-LIST-DISCONNECTED`, `M1-TRIGGER`, `CMD-LEN`). The parent adds them as rows with predictions after this report (see diagnosability-tasklist.md); this report is not edited afterwards.
- Fix scope: the proposed fix does not remove the saved-tab stock. The card's falsifier ("missing cleanup of saved tabs") names a competing root cause; the adversarial pass should test that.
- Not checked: `docs/user-guide/ccsession.md:108`, `WORKER-CONTRACT.md:442` and `:463`, `net.py:44`, `wave1_6-branch-B.md`, `main.trace.ndjson`, other session files; the E2 earlier creations could not be searched.

<!-- persisted by the parent from the confidence-calibrator return -->
