# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-12-20T22:56:19Z
**Calibration source**: confidence-calibrator agent (restricted profile), persisted by the parent on receipt.

## Per-dimension scores

Declared: claim_class `static_defect`, evidence_class `source_static`, verdict_direction `AFFIRM`. Scored as `runtime_behavior` (see Notes, "Claim-class flag").

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Every source citation the calibrator could reach was re-Read and matched: SKILL.md:338, :339, :342, merge-guard.md:153-159, conflict-mechanical.md:156-164, fsm.py:638-689, merge_guard.py:488-495 and :507-516, test_merge_guard_scenarios.py:290-298, test_merge_guard_protocol.py:684-685, test_conflict_sync_protocol.py:780, test_static_grep.py:107-147, flags.md:228-235. The off-mode path has no `state` field and no remote-branch read. |
| Runtime check | 0.5 | Scored as `runtime_behavior` + `source_static` (0.0 on the cross-tab); the card has a runnable command with captured output (`3 passed in 0.65s`), so the override gives 0.5, not 1.0. The driver is a hand-written model of the SKILL prose, so it shows the written protocol has no check; it does not show a push reaching a merged PR. The live `gh pr view ... state` probe is proposed text only. |
| Symptom coverage | 0.5 | The mechanism fits "remediation reaches a merged PR's obsolete branch". The PR 368 incident was not checked and no live PR was read. |
| Reproducibility fit | 0.5 | Deterministic gap, reproduced by a model driver; no failing run exists and the driver mirrors the prose it tests. |
| Fix directness | 0.5 | Right place, but not small: `fsm.py`, SKILL.md at three push sites, `conflict-mechanical.md`, `merge-guard.md`, possibly `state-machine.md`, one pin test to rewrite (`test_merge_guard_protocol.py:684-685`, confirmed to break) and new tests. The card's own risk list names copy drift. |
| Domain coherence | 1.0 | One domain: the pr-submit protocol and its pure helpers ("prose reads, pure function decides"). |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.67 | (1.0 + 0.5 + 0.5 + 0.5 + 0.5 + 1.0) / 6 = 4.0 / 6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | does not bind |
| gate_M2: runtime_check + 0.30 | 0.80 | does not bind |
| gated_min | 0.67 | the mean is the minimum |
| verdict_cap | 0.84 | M3a applies (`runtime_behavior`, runtime_check < 1.0, AFFIRM); not binding, 0.67 < 0.84 |
| **calibrated** | 0.67 | final; no structural cap fired |
| spot_check_unverifiable | The behaviour-definition rows rest on remote pages the calibrator cannot open (rows 1, 2, 3). | The calibrator has no WebFetch tool. |
| structural_flags | none | C1 to C8 evaluated; none fired. |

## Confidence

- **Self-reported (in card)**: 0.78 (not used as an input)
- **Calibrated (this report)**: 0.67
- **Formula applied**: `min(0.67, 1.30, 0.80)` = 0.67; the M3a cap of 0.84 does not bind; no structural caps fired.
- **Delta**: -0.11.
- **If the card's `static_defect` declaration is kept**: Runtime check inherits Evidence grounding (1.0), the mean is 0.75, no cap applies, final 0.75. The recommendation is the same.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: Rule 3, signal-driven escalation: `confidence < 0.85` → ESCALATE (`escalation_reason: low_confidence`). Calibrated 0.67. Other rule 3 signals did not fire (domain coherence 1.0, nothing intermittent, Reproducibility not 0.0, type `bug`, runtime_check 0.5 not below 0.5).
- **Execution restriction**: none (`no_escalate=false`, `depth=standard`).

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | — | — | Calibrated 0.67 is not below 0.50, and the headline has no enum token. |
| C2 | no | — | — | The card excludes no enum token. |
| C3 | no | — | — | execution-locus.md:10: only one arm named, no control arm claimed. |
| C3b | no | — | — | execution-locus.md:7: SAME-ENV yes. |
| C4 | no | — | — | diagnosability-tasklist.md has no measurement rows (total-rows=0); Task 1 states "Linked measurement: none" and has verification and rollback lines. Borderline; Fix directness is already 0.5, so no score change if read strictly. |
| C5 | no | — | — | Card Timestamp 2026-12-20T22:55:53Z is before card_mtime 2026-12-20T22:56:16Z and not T00:00:00Z. |
| C6 | no | — | — | No numeric threshold or bracket asserted. |
| C7 | no | — | — | No environment property named as differing between arms; the GitHub and ls-remote behaviours cite rows 1 and 3. |
| C8 | no | — | — | behaviour-definitions.md rows 1, 2, 3 exist with non-empty Status. |

## Notes

- **Claim-class flag**: the card says `static_defect` and live GitHub behaviour is "not part of this claim", but its Claim paragraph asserts that GitHub still returns the head fields for a merged PR and so the push reaches an obsolete branch, a runtime outcome through an external service. The narrower static claim (no OPEN or branch check on the off-mode path) is fully verified. The orchestrator may split the claim in two.
- **Citation check**: not re-read by the calibrator: test_static_grep.py:641 and :674-681, `merge_guard.py:578-579`, `refs/state-machine.md`, and SKILL.md outside lines 325-345.
- **Doc conflict and a narrowing**: merge-guard.md:155-158 promises the OPEN read "whatever the guard phase is, including `disabled`, and at every ordinal that reaches the push"; SKILL.md:339 limits it to `--merge-guard draft`. The SKILL.md Wave 0 merge-guard hook (line 329) loads `merge-guard.md` on `--resume`, or when the run log holds guard events, in any mode. So "loaded only in draft mode" is slightly too strong: a resumed off-mode run reads that ref and may follow section 3. This narrows the gap; it does not close it for a fresh off-mode run, which holds no guard events.
- **Falsification probe 1**: the calibrator read SKILL.md lines 325-345 and found no PR-state read on the off-mode path; it did not scan the rest of SKILL.md or the other refs for `pr_not_open`.
- **Circular repro**: `test_repro_unchecked_state.py` asserts `run.pre_push() is True` for off mode, which follows from `Guarded.pre_push` returning True when not active (test_merge_guard_scenarios.py:292-293); it confirms the model matches the prose and says nothing about a live agent.
- **Weak spot**: behaviour row 1 came from a search snippet; that `gh pr view --json headRefName` is the GraphQL field of the same name is an inference.
- **Risk check**: the pin warning holds for test_merge_guard_protocol.py:684-685; the fragment at test_conflict_sync_protocol.py:780 (`pr_head_ok(<local branch>, pre_push_sha,`) survives appending `,state` to the read.
- **Not done**: no live `gh` or `git ls-remote` check; `.dev/issues/1153/` and the PR 368 incident were not read, so Symptom coverage rests on the card's own admission.
