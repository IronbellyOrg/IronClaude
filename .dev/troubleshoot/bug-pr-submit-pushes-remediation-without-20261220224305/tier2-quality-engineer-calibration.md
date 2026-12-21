# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/tier2-quality-engineer-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-20T23:08:07Z
**Calibration source**: confidence-calibrator agent (restricted profile), persisted by the parent on receipt.

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Every cited location re-read and matching: `PREPUSH_SENTENCE` at `test_merge_guard_protocol.py:682-687` and the exactly-once pin at 849-857; the `merge-guard` line ban at 652-666; the whole-line `WRITE_VERB_CLASSIFICATION` keys at `test_worker_contract.py:3472-3475`, 3536-3543, 3464-3467; `SKILL.md:338` (head guard without state) and `:339` (OPEN read only for `--merge-guard draft`); `merge-guard.md:157`; `conflict-mechanical.md:156/161/284/304`; `fsm.py:634-689`; `conflicts.py:151-178`. Small imprecisions are in Notes and do not change the score. |
| Runtime check | 0.5 | The card is `mixed`. The static part inherits Evidence grounding (1.0). The `ls-remote` tail match was measured by the parent (row 4, repro file in the same output dir), so that sub-claim is 1.0. The headline mechanism, that GitHub still returns head fields for a merged PR whose branch is gone, rests on a doc snippet (row 1). The proposed fix is backed only by tests that are not written yet, plus a runnable falsification command. No reproducer runs the symptom (a push to a merged PR). |
| Symptom coverage | 1.0 | REQ-1153001 (OPEN state and existing head branch before each remediation push, whatever the guard mode, stop with a clear code, push nothing) and REQ-1153002 (merged PR plus deleted branch test halts before the push) are both covered: Wave 6 push, Branch B re-drive, Wave 8 CI push, conflict-sync pushes; reuses `pr_not_open`; stops on an unreadable state. The card's own 0.5 reflects that no live PR was read, which belongs under Runtime check. |
| Reproducibility fit | 0.5 | Deterministic from the source (the check is missing). The only reproducer covers the `ls-remote` sub-claim, not the push-to-merged-PR symptom. |
| Fix directness | 0.5 | Goes to the identified places and avoids every pinned sentence, but it is not small: six parts (helper, halt reason, SKILL bullet, ref step plus table row, `merge-guard.md` sentence, `make sync-dev`), two classification keys, a new test file with static pins, and a scenario-driver change. |
| Domain coherence | 1.0 | One cause domain: a missing precondition in the pr-submit protocol, split between prose and its pure helper. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.75 | (1.0 + 0.5 + 1.0 + 0.5 + 0.5 + 1.0) / 6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | applies, not binding |
| gate_M2: runtime_check + 0.30 | 0.80 | applies, not binding |
| gated_min | 0.75 | min of the three |
| verdict_cap | none | M3a applies only to `runtime_behavior`; the card is `mixed` (the 0.84 cap would not bind) |
| **calibrated** | 0.75 | final; no structural cap fired |
| spot_check_unverifiable | none cited by the card | rows 1-3 name remote pages the calibrator cannot fetch; it read only the pasted text |
| structural_flags | none | C1-C8 evaluated; none fired |

## Confidence

- **Self-reported (in card)**: 0.65 (not used as input)
- **Calibrated (this report)**: 0.75
- **Formula applied**: `min(0.75, 1.30, 0.80)` = 0.75; no verdict-direction cap; no structural cap.
- **Delta**: +0.10 (the card scored Symptom coverage 0.5 for lack of a live PR, which belongs under Runtime check, so 1.0; it scored Fix directness 1.0 for a six-part multi-file change, so 0.5; it then capped itself at 0.65 although its own six scores average 0.75).

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: signal-driven escalation, `confidence < 0.85`. Hard stops and forced escalation did not match. Domain coherence 1.0, not intermittent, Reproducibility 0.5, type `bug`, claim_class `mixed` (not in the `source_only_dynamic_claim` set).
- **Execution restriction**: none. This is a Tier 2 card; the orchestrator decides what an ESCALATE means beyond Tier 2.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | — | — | headline is a design statement, not an enum token; calibrated 0.75 is not below 0.50 |
| C2 | no | — | — | no enum excluded; the card adds a stop on "branch gone or read failed" |
| C3 | no | — | — | execution-locus.md:10: only one arm named |
| C3b | no | — | — | `runs-in=...SKILL.md:338 ...` matches execution-locus.md:6 |
| C4 | no | — | — | `total-rows=0`; Task 1 has Verification and Rollback; linked measurement "none" stated with a reason. If read strictly Fix directness is already 0.5 |
| C5 | no | — | — | Timestamp 23:06:36Z not later than card_mtime 23:08:02Z + 5 min; not T00:00:00Z |
| C6 | no | — | — | no numeric threshold or bracket |
| C7 | no | — | — | the environment property (git tail matching, git 2.47.3) cites `behaviour-definition: row 4` |
| C8 | no | — | — | rows 1, 3, 4 exist (and row 2) with non-empty Status |

## Notes

- Spot-check result: no citation failed. The calibrator also re-read `test_static_grep.py:136-147/636-750`, `test_conflict_sync_protocol.py:165-170/629-645/780`, `test_conflict_e2e.py:207/314`, `test_worktree_protocol.py:34/93`, `test_merge_guard_scenarios.py:290-298/2474-2477`, `test_post_release_resolve.py:117-126`, `test_conflicts_core.py:1304-1314`, `test_conflict_scripts.py:161-200`, `set-draft-state.sh:108/156` and `promote.sh:233`.
- Imprecisions that did not change the score: `test_set_draft_state.py:37-83` is a bash script string (`FAKE_GH`), not a class named `FakeGh`; the `fake_gh` fixture used by `test_merge_guard_scenarios.py` was not read, so `fake_gh.flag("fail_view")` and the `Guarded.__init__` change (`branch_present`) are unverified; `set-draft-state.sh:108/156` and `promote.sh:233` support the value `OPEN` read with `jq` but not the literal `-q .state` form; any extra new prose line containing `gh pr`, `git push` or `git merge` would need its own `WRITE_VERB_CLASSIFICATION` key (only a test run can confirm the planned wording avoids that).
- Row 4 measurement gap: the repro test printed the decoy result and asserted the other two claims; the raw output was not stored in a readable file, so the result rested on the parent's transcription. (The parent then saved the printed measurement to `repro/ls-remote-measure.txt`.) The repo test `test_post_release_resolve.py:117-126` independently asserts a tail match.
- The static-labelled root cause includes a runtime claim about GitHub (head fields come back for a merged PR with a deleted branch) supported only by doc text (row 1); this is why Runtime check stays at 0.5.
- Not verifiable with only Read: the card's statement that no tests in `tests/pr_submit` need updating and that Tier 1 missed `test_worker_contract.py`; the card lists the suite runs as pending.
- `producers.md` has no producer rows, so the producer-citation check was skipped. All other inputs were supplied.
- Not checked: other tests that might pin the Wave 6 bullet order or file size; the sha256 repo-format case; live `gh` and `git` behaviour. The 0.75 rests on the proposed tests passing; they are not yet written or run.
