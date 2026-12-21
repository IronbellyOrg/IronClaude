# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/tier2-system-architect-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-20T23:08:07Z
**Calibration source**: confidence-calibrator agent (restricted profile), persisted by the parent on receipt.

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Cited lines re-read and matching: `SKILL.md:338` reads only `headRefName,headRefOid,isCrossRepository`; `:339` is gated to `--merge-guard draft`; `refs/merge-guard.md:157` promises the check "whatever the guard phase is"; the push-site map holds (`SKILL.md:264-265,327,342`, `recovery.py:163-173,180`, `conflict-mechanical.md:156-179`). |
| Runtime check | 1.0 | `static_defect` + `source_static`: inherits Evidence grounding. No reproducer was run; the falsification standard is marked "Proposed, not run". The helper's runtime assumption is contradicted by row 4 (see Notes). |
| Symptom coverage | 1.0 | Covers no state or branch read before an off-mode push, mapped to the Wave 6, CI, Branch B, `--worktree` and sync pushes; the acceptance case `pr_open_ok("MERGED", 2)` matches REQ-1153002. The decoy gap goes to Fix directness. |
| Reproducibility fit | 0.5 | Deterministic defect, but no reproducer attempted; no live PR read; Tasklist Task 1 pending. |
| Fix directness | 0.5 | Spans 8 files and five parts; the helper `pr_open_ok(state, branch_exit_status: int)` is contradicted by row 4: an int carries no ref name, so `("OPEN", 0)` is True when the branch is gone and a decoy satisfies the pattern; the static pin `ls-remote --exit-code` would lock in the exit-status form. |
| Domain coherence | 0.5 | Pure Python helper, agent-instruction prose in four files, developer docs and pinned tests: more than one related domain. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.75 | (1.0+1.0+1.0+0.5+0.5+0.5)/6 = 4.5/6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 1.30 | not binding |
| gated_min | 0.75 | min of the three |
| verdict_cap | none | M3a applies only to `runtime_behavior` |
| **calibrated** | 0.75 | final |
| spot_check_unverifiable | none | no remote URL citations on the card |
| structural_flags | none | C1 to C8 evaluated; none fired |

## Confidence

- **Self-reported (in card)**: 0.80 (not used as input)
- **Calibrated (this report)**: 0.75
- **Formula applied**: `min(0.75, 1.30, 1.30)` = 0.75; no verdict-direction cap; no structural cap.
- **Delta**: -0.05 (under-scored Symptom coverage 0.5 vs 1.0; over-scored Fix directness 1.0 vs 0.5 and Domain coherence 1.0 vs 0.5).

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: Rule 3 (`confidence < 0.85`); it also matches `multi_domain` (Domain coherence 0.5); the first match wins, so `low_confidence`.
- **Execution restriction**: none.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | none | none | calibrated 0.75 is not below 0.50 |
| C2 | no | none | none | no enum excluded |
| C3 | no | none | none | no control arm (`execution-locus.md:10`) |
| C3b | no | none | none | `runs-in=SKILL.md:338 ...`, `execution-locus.md:6` |
| C4 | no | none | none | `core-rows=0`; Task 1 "Linked measurement: none"; Verification and Rollback present (`diagnosability-tasklist.md:42-45`) |
| C5 | no | none | none | Timestamp 23:05:02Z within 5 minutes of card_mtime 23:05:32Z, not T00:00:00Z |
| C6 | no | none | none | no numeric threshold; "Bracket (not triggered)" |
| C7 | no | none | none | asserts no environment property as fact; untested git and GitHub behaviours listed under Grounding gaps |
| C8 | no | none | none | rows 1, 2, 3 exist with non-empty Status |

## Notes

- **Row 4 against the helper**: `behaviour-definitions.md` row 4 (git 2.47.3): with the branch deleted and the decoy `refs/heads/refs/heads/fix/x` present, `ls-remote --exit-code` exits 0. The card's helper treats int `0` as "the exact branch exists", so `pr_open_ok("OPEN", 0)` would be True for a deleted branch. This contradicts the card's "fails closed" wording for the branch half. The step from "exit 0" to "the exact branch exists" is the card's own inference and it did not cite row 4 (it flagged tail matching as untested under Grounding gaps; it is now measured).
- **Scope of the contradiction**: only the branch-existence half of REQ-1153001. The merged-PR half is unaffected (`state` would be `MERGED`). The decoy needs a pathological branch name, so real-world risk is low. The card's tests and its static pin on `ls-remote --exit-code` would pass while encoding the weaker check.
- **Claim class**: `static_defect` stands (the missing state read is a source fact); the fix's correctness rests on external tool behaviour (git, gh), which is why row 4 matters.
- **Spot checks** (all matched, wording nits only): `test_worker_contract.py:3242-3245` is the write-verb regex with exact-text keys at `:3475` and `:3539`; `HALT_REASONS` (`conflicts.py:151-178`) and `REPORT_REASONS` (`:121-149`) overlap in exactly the eight reasons pinned at `test_conflicts_core.py:1304-1314`, neither holds `pr_not_open`; the scenario driver `pre_push()` returns True when off (`test_merge_guard_scenarios.py:292-293`, asserts at `:884,:892,:2474`); `_guard_bullet` and `PREPUSH_SENTENCE` at `test_merge_guard_protocol.py:682-694`, "new physical line" comment at `:748`; `state-machine.md:8-12` and `test_static_grep.py:136-147` confirm the core-pure rule.
- **Not verified**: whether `HALT_REASONS` has a reader other than `test_conflicts_core.py`; whether another test pins the whole `SKILL.md` text. Nothing was executed.
- **Risks the card admits**: the new bullet relies on the agent reading it before the push (it sits on its own line after the pinned Wave 6 line); no live read of `state` on a merged PR.
