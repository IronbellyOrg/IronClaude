# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/tier2-root-cause-analyst-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-20T23:08:07Z
**Calibration source**: confidence-calibrator agent (restricted profile), persisted by the parent on receipt.

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Key citations re-read and matching: Wave 0 reads at `SKILL.md:325,327,328` have no `state`; Wave 6 head guard `:338` and Wave 8a `:343` have no `state`; `:339` is headed "L3 with `--merge-guard draft` only"; `:329` loads only "(Exit report and Resume)"; `merge_guard.py:488-490,515-516,578-579,683-685,827-834,856`; `fsm.py:665-689`; `set-draft-state.sh:108,156`; `merge-guard.md:155-158,167`; `conflict-mechanical.md:156-164`; the pin tests at `test_merge_guard_protocol.py:849-857`, `test_static_grep.py:670-683`, `test_conflict_sync_protocol.py:777-785`, `test_worker_contract.py:3475`. `probe-merge.sh:1-120` uses git only and reads no PR state. |
| Runtime check | 0.5 | Card is `mixed` with `source_static` evidence (cross-tab 0.0); override to 0.5 because the card carries a runnable but unexecuted command (the `gh pr view <merged N> ... state` probe). The `3 passed` driver run is parent-supplied and models the prose. |
| Symptom coverage | 0.5 | Matches the issue title; PR 368 and any live PR not read; the card leaves open that git or GitHub may already refuse the push downstream. |
| Reproducibility fit | 0.5 | Deterministic in the text; no failing live run or independent reproducer. |
| Fix directness | 0.5 | Additive and in the right place but spans three source files and four test files. Row 4 contradicts the proposed helper: `pr_open_ok(state, branch_exit_status)` with exit status 0 as proof is fooled by a decoy ref. The state half is sound. |
| Domain coherence | 1.0 | One subsystem. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.67 | (1.0 + 0.5 + 0.5 + 0.5 + 0.5 + 1.0) / 6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | does not bind |
| gate_M2: runtime_check + 0.30 | 0.80 | does not bind |
| gated_min | 0.67 | the mean |
| verdict_cap | none | M3a applies only to `runtime_behavior`; the card is `mixed` (it would be 0.84 and not bind) |
| **calibrated** | 0.67 | final |
| spot_check_unverifiable | none | row 1 came from a search snippet; the definition text is pasted in `behaviour-definitions.md`; not re-fetched |
| structural_flags | none | C1-C8 evaluated, none fired |

## Confidence

- **Self-reported (in card)**: 0.72 (not used as input)
- **Calibrated (this report)**: 0.67
- **Formula applied**: `min(0.67, 1.30, 0.80)` = 0.67; no verdict-direction cap, no structural cap.
- **Delta**: -0.05.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: Rule 3 (`confidence < 0.85`). Rules 1 and 2 did not match; Domain coherence 1.0; not intermittent; Reproducibility 0.5; `source_only_dynamic_claim` does not fire.
- **Execution restriction**: none (this is a Tier 2 card; any further escalation is the orchestrator's decision).

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | — | — | calibrated 0.67 is not below 0.50; the headline is not an enum token |
| C2 | no | — | — | no enum token excluded |
| C3 | no | — | — | one arm named (`execution-locus.md:10`) |
| C3b | no | — | — | runs-in stated (card line 11, `execution-locus.md:6`) |
| C4 | no | — | — | no measurement rows (`core-rows=0`); Task 1 states "Linked measurement: none" with verification and rollback |
| C5 | no | — | — | card Timestamp 23:04:33Z is before card_mtime + 5 min and not T00:00:00Z |
| C6 | no | — | — | no numeric threshold or bracket |
| C7 | no | — | — | environment behaviours cite rows 1, 2, 3 |
| C8 | no | — | — | rows 1-3 exist with non-empty Status; row 4 exists but the card does not cite it (the card predates it) |

## Notes

- **Row 4 against the proposed helper**: the card's `pr_open_ok(state, branch_exit_status)` treats `== 0` as "the head branch exists". Row 4 (measured, git 2.47.3) shows `ls-remote --exit-code refs/heads/fix/x` exits 0 when only a decoy `refs/heads/refs/heads/fix/x` exists. The state half still stops the merged-PR case; the branch half gives false assurance in the decoy case (contrived but measured). The helper signature, the test table (`("OPEN", 0)` True) and the bullet text rest on exit status alone.
- **Runtime check classification**: scored 0.5 on the override (a runnable probe is present but not executed).
- **Minor inconsistency**: the Falsification standard says a Grep of `pr_not_open`, `OPEN`, `merged` and `state` "found none"; those tokens exist in `set-draft-state.sh` and `merge_guard.py`, which the card cites. Read as "none on the off-mode path"; the wording should be narrower.
- **Row reachability**: in `resume_decision`, row 2 (`merge_guard.py:831-834`) already returns `REPORT_HELD` in off mode for an unsettled phase, so row 4 is not reached in off mode; the conclusion (no PR-state read before a re-driven push) still holds.
- **Draft-mode sync push**: the claim that step 10 has no OPEN read rests on `conflict-mechanical.md:156-164`; it is arguable because step 10 calls itself the Wave 6 head guard with three deltas and `merge-guard.md:155-158` says the OPEN read applies "at every ordinal that reaches the push". The card flags this docs conflict itself.
- **Not checked**: `test_worker_contract.py:3436-3462` and `:3539`, `merge-guard.md:323`, the `plugins/superclaude/` mirror layout, live `gh` and git behaviour.
