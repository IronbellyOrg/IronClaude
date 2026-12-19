---
status: partial
tier_reached: 1
confidence: 0.0
depth: quick
type: untyped
scope: docs/designs/sc-issue-launch-level-hook.md
context: .dev/issues/829/issue-summary.md
generated: 2026-11-25T14:10:10Z
---

# Troubleshoot report: issue 829 (disposable launch-level observation test issue)

## Summary

Nothing is broken. Issue 829 is a disposable test issue that exists only so the coordinator can watch one real governed claim at the Worktree level (OB-H3 run W). The code the issue points at behaves as designed. No code change is wanted, so there is no defect to diagnose and no fix to propose.

## Documentation Context

Skipped as a separate wave (see Grounding Gaps). The design doc named by `--scope` is `docs/designs/sc-issue-launch-level-hook.md`; its section 11 (test plan, line 298) and section 14 (order of work, line 359) define the live observations and gates.

## Diagnosability Context

Not audited (see Grounding Gaps). There is no failing component, so there is nothing to instrument.

## Diagnosis

UNDETERMINED as a defect, because there is no symptom: the issue reports no failure. The one thing that looks like a "block" is intended behavior:

- The watcher ship gate is `GOVERNED_LEVELS_ALLOWED = False` at `src/superclaude/cli/issue_watch/launch.py:48`. While it is False, only Pipeline None launches and every other level ends `level_gated` (`launch.py:49-50`).
- The watcher applies the gate at `src/superclaude/cli/issue_watch/cycle.py:1032-1036`, raising `_Skip("level_gated")` for any other pipeline.
- `launch.py:51-53` says the gate is flipped only by a reviewed commit that also un-skips the launch-level observation tests. This issue does not ask for that.

So a watcher-driven governed launch of this issue being gated is the documented contract, not a bug. The issue is claimed by hand with `/sc:issue --claim`, which is how this session started.

`behavior_is_documented`: true for the gate. `test_is_wrong`: false. `root_cause_summary`: empty (no defect).

## Evidence

- /home/coder/workspaces/worktrees/IronClaude/issue-829/src/superclaude/cli/issue_watch/launch.py:48 `GOVERNED_LEVELS_ALLOWED = False`
- /home/coder/workspaces/worktrees/IronClaude/issue-829/src/superclaude/cli/issue_watch/cycle.py:1032 gate check before launch
- /home/coder/workspaces/worktrees/IronClaude/issue-829/docs/designs/sc-issue-launch-level-hook.md:298 section 11, test plan
- /home/coder/workspaces/worktrees/IronClaude/issue-829/docs/designs/sc-issue-launch-level-hook.md:359 section 14, order of work
- /home/coder/workspaces/worktrees/IronClaude/issue-829/.dev/issues/829/accuracy-check.md:3 verdict "current"; all 8 claims still true

## Proposed Fix

No causal fix established, and none is wanted. The issue says "Do not implement anything for this issue." Do not open the ship gate for this issue.

## Alternative Fixes Considered

None (Tier 1 only).

## Risk + Rollback

No change is proposed, so nothing to roll back. Risk of acting anyway: flipping `GOVERNED_LEVELS_ALLOWED` would open governed launches for every watched issue.

## Next Steps

1. The coordinator (COORD-IronClaude) takes the observation of this session, per the issue.
2. The coordinator closes issue 829 as not planned when the observation finishes (the issue says it is safe to close at any time).
3. Not known yet: whether issue 827's governed session has ended. Neither this report nor the accuracy check could confirm it.

## Grounding Gaps

- Run shortcuts, stated plainly: this was a quick-depth, Tier 1 run done inline. The restricted `troubleshoot-analyst` worker, the `confidence-calibrator` and the `evidence-validator` agents were not spawned, so confidence is the failure sentinel `0.0` (not an independently graded value) and the citations above were checked by the orchestrator re-reading the lines (the inline fallback), not by the validator agent.
- Wave 1.5 documentation grounding and Wave 1.6 diagnosability audit were not run as fan-outs: with no symptom there is nothing for them to ground. `doc_context_card_path` and `diagnosability_context_card_path` are therefore null in effect.
- Codegraph and Augment lookups were not used; Grep and Read only.
- No live observation or session-termination check was done.
