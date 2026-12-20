# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Fault-finder: independent sonnet-class agent, read-only (it also ran read-only git commands), no advocate role. Input: the emerging consensus of both advocates (14 of 14 points agreed), the round 1 and round 2 transcripts and the diff analysis. `plan` = TASK-WF-remediationSourc-20261218-202752.md, `spec` = source.md, `MW` = ~/.claude/skills/sc-implement-protocol/refs/managed-workspace.md. The assumption texts are shortened; every file:line is the agent's.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | The plan can still be edited before the split text is added. | ADDRESSED | LOW | no progress.md in the package, so no start line; the plan freezes only at the first start line (MW:44) |
| INV-002 | state_variables | The plan's line cites are still current. | ADDRESSED | LOW | all re-read and match (sweep/asks.py 679, 723-725, 728, 627, 270, 254, 606; decision_ingest.py 749, 766, 1055, 1061) |
| INV-003 | state_variables | The step "restore the two Task 5 files on the first branch and rerun the checks" can sit in Task 5's closing acceptance. | UNADDRESSED | HIGH | Task 5's acceptance needs the guard in those two files (plan:130); the final review checks every task's acceptance against the real files (MW:55); restoring inside Task 5 makes it fail that review and the archive stops (MW:48, MW:70); the restore and rerun need their own handoff after the archive |
| INV-004 | state_variables | Two branches can be cut from the executor's output. | UNADDRESSED | MEDIUM | the executor commits nothing unless run with `--commit-tasks` (refs/commit-step.md:3), so all five tasks end in one uncommitted tree; the plan does not say how to build two branches from it |
| INV-005 | count_divergence | "Count the first pull request alone too" is a sufficient remedy. | UNADDRESSED | HIGH | no step for when the first pull request alone reaches 400; spec:41 offers only the Task 5 split; plan:23 estimates 460-530 and spec:9 says 410-470; Task 5 is about 100-150 lines, so the first pull request is about 330-430 |
| INV-006 | count_divergence | "The integration branch" (plan:112) names an unambiguous base. | UNADDRESSED | HIGH | a local `integration` exists at f718c22, 245 commits behind `origin/integration` (611bec5, equal to HEAD); `git diff --numstat integration` gives 5,753,060 lines, `origin/integration` gives 0 now; the plan must name `origin/integration` and exclude `.dev/tasks` with a pathspec |
| INV-007 | count_divergence | "Every file outside .dev/tasks" is the set the pull request will hold. | UNADDRESSED | HIGH if committed, else LOW | `.dev/issues/1452/` is untracked, about 4,425 lines, outside `.dev/tasks`; `.dev/issues/*` is tracked elsewhere; `git diff --numstat` hides untracked files; spec:41 exempts only `.dev/tasks`; if committed the count is always over 400 |
| INV-008 | count_divergence | "Under 400" (spec:41) and "reaches 400" (plan:112) agree and deleted lines count. | ADDRESSED | LOW | 399 stays whole and 400 splits; `numstat` adds added and deleted lines |
| INV-009 | count_divergence | The 460-530 estimate predicts the total. | UNADDRESSED | MEDIUM | 31 tests planned (11, 6, 0, 10, 4 for Tasks 1 to 5); existing tests run 16-30 lines each, so 500-900 test lines before source; the agent's extrapolation, not a measurement |
| INV-010 | collection_boundaries | The split is "first pull request = everything except the two Task 5 files". | ADDRESSED (partly) | MEDIUM | Tasks 1-4 touch neither file; resolving the key helper mismatch might add sweep/asks.py to Task 5, harmless; the file-list check at plan:132 would catch an unnamed file |
| INV-011 | collection_boundaries | Edge cases of the split: under 400, over 400 with a small first pull request, an empty second one. | ADDRESSED | LOW | under 400 gives one pull request and no restore; an empty second pull request cannot occur, Task 5 always edits both files |
| INV-012 | interaction_effects | Moving the Task 4 sweep-payload test into tests/sweep/test_relay_contract.py is free. | UNADDRESSED | MEDIUM | plan:111 expects "each of the ten tests" in tests/asks/test_asks.py; after the move only nine live there; run command and count need an edit |
| INV-013 | interaction_effects | "Stacked on the first" works with the mandatory pull request path. | UNADDRESSED | MEDIUM | `_marker_key` (Task 1) does not exist on integration, so a second pull request with `--base integration` fails with an ImportError; `/sc:pr-submit` accepts `--base` (~/.claude/skills/sc-pr-submit-protocol/SKILL.md:234); the repository fallback hard-codes `--base integration` |
| INV-014 | interaction_effects | Placing `_first_copies` before `_dedupe_announcements` could hide a whole group of copies. | ADDRESSED | LOW | traced: all copies of a group get the same outcome (sweep/asks.py:108, :719, :564) |
| INV-015 | interaction_effects | `_marker_key(ask)` works on both sides of the Task 5 comparison. | ADDRESSED (partly) | LOW | views are plain dicts (decision_ingest.py:818-820); Task 5's first test would catch an AttributeError; plan:121 tells the implementer to read `_block_text` |
| INV-016 | sufficiency_challenge | Applying the consensus corrections alone makes the plan satisfy the spec. | UNADDRESSED | HIGH | falsifiers: (a) the first pull request alone reaches 400 and no remedy exists (INV-005); (b) the restore step contradicts Task 5's acceptance and the final review (INV-003); (c) the count reads the stale local `integration` or includes `.dev/issues/1452` (INV-006, INV-007) |
| INV-017 | state_variables | The Task 5 guard needs a surviving pending view. | ADDRESSED | LOW | views persist only while waiting (decision_ingest.py:1104-1112); the plan lists the limits (plan:26, plan:121) |
| INV-018 | guard_conditions | The forward reader also needs the 72-hour expiry. | ADDRESSED | LOW | spec:36 scopes expiry to `record_scan` |

## Summary

- **Total findings**: 18
- **ADDRESSED**: 9 (INV-001, 002, 008, 011, 014, 017, 018, and INV-010 and INV-015 partly)
- **UNADDRESSED**: 9
  - HIGH: 4 (INV-003, INV-005, INV-006, INV-016)
  - MEDIUM: 4 (INV-004, INV-009, INV-012, INV-013)
  - conditional: 1 (INV-007: HIGH if `.dev/issues/1452` is committed, else LOW)

Fault-finder's limits: no test run; the diff size is an estimate; whether `.dev/issues/1452` will be committed was not checked.

## Orchestrator verification and disposition

- INV-006 confirmed in the checkout earlier in this run: HEAD and `origin/integration` are both 611bec5ba (`git rev-parse HEAD` printed it); the local `integration` branch was not re-read by the orchestrator, so its staleness is the agent's reading.
- INV-007: the launch rules of this run forbid staging `.dev/issues/`, so the pull request will not hold it; the plan must still name the pathspec (exclude `.dev`).
- INV-003 and INV-013: the executor behavior cited (the plan frozen after the start line, every task complete before archive) was also read by the Variant 2 advocate (MW:44-48); accepted.
- Disposition: the four HIGH items are folded into the refactoring plan as part of findings M1 and M2 (their remedy) and as Medium findings M3 to M6; INV-016 is recorded as folded, not debated: no advocate saw INV-003, INV-005, INV-006 and INV-007. INV-016 is therefore not marked ADDRESSED.

## Convergence gate

Diff-point agreement: 14 of 14 (100%); taxonomy levels L1, L2, L3 all covered; invariant gate: HIGH UNADDRESSED items present (INV-003, INV-005, INV-006, INV-016). Status: **BLOCKED_BY_INVARIANTS**; lifted only by the fold-in above, so the return contract reports `status: partial` and lists INV-016 under `unaddressed_invariants`.
