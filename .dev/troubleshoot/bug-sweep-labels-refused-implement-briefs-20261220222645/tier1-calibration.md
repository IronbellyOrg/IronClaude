# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-12-20T22:34:06Z
**Source**: confidence-calibrator agent, persisted by the parent on receipt (calibration: agent, not inline-fallback)

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Every checked citation matched: `_RESUME_CODE` at classify.py:104; `_freeze_codes` at :189-190 filters only `E-RESUME-NEEDED`; rule 4 at :304-311 builds the "frozen plan" evidence from `_freeze_codes`; `policy_of` at :528-540 has the failed branch (:534-535) and the blocked branch with the `sc:implement` fallback (:536-539); the frozen-worktree set at :1105-1113 and `policy=policy_of(row)` at :1140 match. WORKER-CONTRACT.md:355 names the four exempt codes, "failed or, for a panel FAIL, blocked"; line 362 says the sweep label "still reads the exempt rows above as frozen". tests/sweep/test_classify.py:450-462 match, including the code-less blocked `/sc:implement x` control at :455. |
| Runtime check | 1.0 | Cross-tab (`runtime_behavior`, `runtime_repro`) gives 1.0. `artifacts/probe_before.txt` and `probe_before_ref.txt` exist with captured output at pre-fix HEAD. Failed rows with each of the four codes print `policy=frozen rule=waiting_signal kind=b`; blocked `E-PLAN-NOT-REVIEWED` and `E-NO-SOURCE` rows print `policy=frozen`; the control `E-RESUME-NEEDED` prints `policy=None` with `freeze_codes=()`. The card declares the parent ran the probe and post-fix behaviour is unobserved: honest, no change to the pre-fix score. |
| Symptom coverage | 1.0 | The probe shows all reported symptoms: the "frozen plan" evidence via rule 4 for failed rows and the `frozen` label for failed and blocked rows. The second blocked-path mechanism (implement fallback) is explained. The control arm carries `CONTROL-PROOF: yes: src/superclaude/cli/sweep/classify.py:190`, so C3 does not cap. |
| Reproducibility fit | 1.0 | Pure function, deterministic symptom, reproducer executed (probe_before.txt, "1 passed") and it matches the cited cause. |
| Fix directness | 0.5 | The fix is in the exact code identified (one constant, one filter edit at :190, one guard at :537-538). Kept at 0.5 because the post-fix blocked-fallback behaviour is derived by reading, not observed, and the card admits it cannot honour the contract rule "an exempt record never replaces an earlier freezing record" at row level (sweep/contract.py not read by the analyst). |
| Domain coherence | 1.0 | One domain: pure logic in the sweep classifier; test additions verify the same change; doc follow-ups are out of scope. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.92 | (1.0 + 1.0 + 1.0 + 1.0 + 0.5 + 1.0) / 6 = 0.9167 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | does not bind |
| gate_M2: runtime_check + 0.30 | 1.30 | does not bind |
| gated_min | 0.92 | the mean is the minimum of the three |
| verdict_cap | none | claim_class is runtime_behavior but runtime_check = 1.0, so M3a is not binding |
| **calibrated** | 0.92 | no structural cap lowers it |
| spot_check_unverifiable | none | the card cites no remote URLs |
| structural_flags | timestamp_invalid (C5) | the card's Timestamp line is dropped and is not load-bearing; no cap on calibrated score |

## Confidence

- **Self-reported (in card)**: 0.93 (read, not used as an input)
- **Calibrated (this report)**: 0.92
- **Formula applied**: `min(mean(all_six), evidence_grounding + 0.30, runtime_check + 0.30)` = min(0.92, 1.30, 1.30) = 0.92. No dimension was adjusted by a C-rule; the M3a cap is not binding; no structural cap (C6, C7, C8) fired.
- **Delta**: -0.01 against the self-report (rounding of the mean).

## Escalation recommendation

- **Verdict**: `STOP`
- **Reason**: `none`
- **Rubric rule fired**: Default, "`confidence ≥ 0.85` AND single-domain AND reproducible → STOP at Tier 1". No signal-driven rule matched: confidence 0.92, Domain coherence 1.0, deterministic (not intermittent), `runtime_check` 1.0, `--type` bug (not security), a single Tier 1 card cannot trigger `split_pending`.
- **Execution restriction**: none (`no_escalate` false, depth unset)

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | — | — | calibrated 0.92 is not below 0.50 |
| C2 | no | — | — | the card excludes no enum value without a citation; its "stays frozen" statements restate WORKER-CONTRACT.md:355 |
| C3 | no | — | — | control arm cited with `CONTROL-PROOF: yes: src/superclaude/cli/sweep/classify.py:190`; line 190 verified |
| C3b | no | — | — | execution-locus.md gives SAME-ENV: yes, so runs-in is known |
| C4 | no | — | — | every tasklist row carries a true/false prediction and a mapping; "Implementation tasks: None required" |
| C5 | yes | `timestamp_invalid` | the card's `**Timestamp**: 2026-12-20T22:45:00Z` line is excluded from accepted evidence; not load-bearing; card not edited | card line 5 is later than card_mtime 2026-12-20T22:33:59Z plus 5 minutes, and later than now_iso 22:34:06Z |
| C6 | no | — | — | no numeric threshold or bracket in the headline; tasklist records "Bracket: Not triggered" |
| C7 | no | — | — | the card names no environment property |
| C8 | skipped | — | — | input absent: behaviour_definitions_path (null) |

## Notes

- Citation spot-check: no mismatches (classify.py 100-110, 184-195, 293-315, 528-541, 1103-1142; WORKER-CONTRACT.md:353-363; tests/sweep/test_classify.py:440-463; probe outputs; producers.md; observation file).
- Not verified by the calibrator: report.py:652 and sweep/contract.py (the card itself says it was not read); probe_policy.py itself (only its captured output). None is load-bearing for the claim.
- Claim-class check: `runtime_behavior` with `runtime_repro` evidence matches; no misdeclaration flag.
- The unobserved parts that keep Fix directness at 0.5: the post-fix blocked-fallback behaviour and the "earlier freezing record" rule. Neither blocks STOP, because the claim under test is the pre-fix cause and that is observed.
- Skipped assertions: C8 (behaviour_definitions_path).
