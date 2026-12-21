# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/tier2-quality-engineer-revised-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-20T23:31:49Z
**Calibration source**: confidence-calibrator agent (restricted profile), persisted by the parent on receipt (2026-12-20T23:34Z).

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Re-read and matching: SKILL.md:338 (head read has no `state`, no remote-branch check), SKILL.md:339 (the only OPEN read, draft mode), conflict-mechanical.md:156-164 and the "three deltas" wording at :156, fsm.py:665-689 and `_SHA40`/`_BAD_BRANCH_NAMES` at :634-635, `HALT_REASONS` at conflicts.py:151-178 (no `pr_not_open`), merge-guard.md:153-159, test_merge_guard_protocol.py:652-666, :682-687, :849-857, :172-177, test_worker_contract.py keys at :3464-3467, :3472-3475, :3536-3543, test_merge_guard_scenarios.py:58-70 and :2468-2478, test_post_release_resolve.py:117-126. The E2, E3 and E7 values match the raw captures. |
| Runtime check | 1.0 | Cross-tab for a `mixed` card: the absence of the check is `source_static` and inherits Evidence grounding (1.0). The runtime claims each have a captured run: E2 (live `gh pr view` and `ls-remote` on 1556 and 1559, 23:21:06Z), E3 (local git 2.47.3 measurement with the decoy case), E7 (bare state word `MERGED` and `OPEN`, ls-remote exit 0 and exit 2, 23:30:53Z and 23:30:58Z), E4 (driver run, 3 passed, quoted from tier1-observation.md). Not charged here: the fix is unwritten and unrun, and no push to a merged PR was made. |
| Symptom coverage | 1.0 | The cause explains the issue's case on real data (1556: MERGED, head fields returned, branch gone, so `pr_head_ok` sees nothing) and the second shape (1559: MERGED, branch present, only the state read catches it). The design covers SKILL.md:327, :338, :342 and conflict step 10, and the `--merge-guard off` path. CLOSED and the PR 368 incident are not observed, and the card says so. |
| Reproducibility fit | 0.5 | The precondition is reproduced live and read-only, and the written protocol was run in a driver model; the push to an obsolete branch itself was never observed, and the resume path reaching the new bullet is unobserved. Deterministic mechanism with a reproducer for its precondition only. |
| Fix directness | 0.5 | Targets the exact lines and edits no pinned sentence, but it is six parts (helper, one halt reason, one bullet, one conflict step, a doc sentence, the sync step), two new classification keys, a new test file and a driver change, nothing written or run. The new bullet sits after the Wave 6 line that holds the push, so an agent can skip it (the card admits this). |
| Domain coherence | 1.0 | One cause in one domain: a missing precondition in the pr-submit protocol, split between its prose and its pure helper. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.83 | (1.0 + 1.0 + 1.0 + 0.5 + 0.5 + 1.0) / 6 = 0.8333 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 1.30 | not binding |
| gated_min | 0.83 | the mean |
| verdict_cap | none | M3a applies only to `runtime_behavior`; the card declares `mixed` and Runtime check is 1.0 anyway |
| **calibrated** | 0.83 | final |
| spot_check_unverifiable | none | the card cites no remote URLs |
| structural_flags | none | C1 to C8 and C3b evaluated; none fired |

## Confidence

- **Self-reported (in card)**: 0.80 (read, not used as input)
- **Calibrated (this report)**: 0.83
- **Formula applied**: `min(0.83, 1.30, 1.30)` = 0.83; no verdict-direction cap and no structural cap.
- **Delta**: +0.03 (the card discounted itself for the unwritten fix; the rubric formula gives no such discount).

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: rule 3, `confidence < 0.85`. No earlier rule matched (`depth=standard`, `no_escalate=false`, card tier 2). Domain coherence 1.0, Reproducibility 0.5, no intermittent signal, no security type.
- **Execution restriction**: none.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | — | — | headline is a fix design, not an enum diagnosis; calibrated 0.83 is not under 0.50 |
| C2 | no | — | — | the card excludes no enum token; "Alternatives considered" rejects fix options only |
| C3 | no | — | — | execution-locus.md:10: only one arm named; pull request 1559 is a second positive case, not a control arm |
| C3b | no | — | — | `runs-in=` line present, agrees with execution-locus.md:6 |
| C4 | no | — | — | no measurement rows; the falsification standard names a command and an expected outcome; Task 1 has Verification and Rollback |
| C5 | no | — | — | Timestamp 23:30:46Z not later than card_mtime 23:31:44Z + 5 min; not T00:00:00Z |
| C6 | no | — | — | no numeric threshold or bracket asserted |
| C7 | no | — | — | environment properties (head fields kept, tail match, bare state word) cite behaviour rows 1 to 4 and live captures; the unmeasured ones are labelled unmeasured |
| C8 | no | — | — | rows 1 to 4 exist in behaviour-definitions.md:7-10 with non-empty Status |

## Notes

- E2, E3 and E7 were verified against the raw capture files (`repro/live-merged-pr-observation.txt`, `repro/ls-remote-measure.txt`, `repro/live-state-word-observation.txt`); the card's statement that the ls-remote exit status was not captured at the first live run is true (the file says so).
- One imprecision in E7 (not material): the card says the "same read" on 1563 printed `OPEN`; the raw file shows that read used `--json state,isDraft,headRefName -q '.state'`, not `--json state -q .state`. The bare word is the same either way, but it is not exactly the command the fix would run.
- Header time (not material): the header Timestamp (23:30:46Z) is earlier than the E7 observations it cites (23:30:53Z and 23:30:58Z); the card says E7 was added by the parent after the worker returned. C5 does not fire.
- E4 numbers match `tier1-observation.md` lines 27-35; `pr_head_ok` was run on synthetic values and for the live 1556 values True follows from reading `fsm.py:674-689` (confirmed).
- Design weak spot (feeds Fix directness): the new bullet goes on its own line after the Wave 6 line (SKILL.md:338), which already holds the parent check, the push decision and the push words; in reading order the OPEN check comes after the push text. In draft mode it overlaps the existing OPEN read at SKILL.md:339 and the card does not say how the two are ordered or deduplicated. The card names the skip risk.
- Unobserved, as the card states: a push to a merged or closed PR; a live CLOSED (not merged) PR; the PR 368 incident; the `--resume` path reaching the new bullet; whether an OPEN PR can have a deleted branch; ls-remote against an unreachable origin; SHA-256 repositories.
- All optional inputs supplied; producers.md holds no rows (producer-citation skipped). Not re-read: `test_static_grep.py`, `test_conflict_sync_protocol.py`, `test_conflicts_core.py`, the `FakeGh` lines in `test_set_draft_state.py`, `conflict-mechanical.md` lines 284 and 304, the two `repro/*.py` files.
