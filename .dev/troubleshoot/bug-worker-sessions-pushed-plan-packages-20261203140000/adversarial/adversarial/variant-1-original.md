# Fix proposal 1: a stated rule, no new script ("FAIL means stop")

## Problem statement

Worker sessions committed, pushed and opened pull requests 1129, 1132 and 1137 for plan packages whose `return-contract.yaml` says `review_verdict: FAIL`. The transcripts show both workers knew the verdict (881 wrote "review FAIL" before committing; 706 put "review verdict FAIL" in its PR title) and treated the `/sc:implement` refusal as the only consequence of FAIL. No instruction says what a worker does after an `escalate`, and the launch-prompt submit block and the Full Submit go order the publish with no condition on the plan review. When a relayed order said "if the re-review fails, stop and report", the worker stopped and pushed nothing.

## Proposed change

State one rule in three places and add no script: when the plan package's `return-contract.yaml` carries `review_verdict: FAIL` or a non-empty `open_blockers`, the worker does not commit, push or run `/sc:pr-submit`. It writes `.dev/issues/<N>/result.md` with outcome `partial` and the blocker ids, ends its message with a `DECISION NEEDED:` line and stops. The exception is an order that says in its own words to publish a failed plan.
- `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` (the `escalate` rule at line 84 and the mark rule at line 91): define what "stop and report to the user" means for a worker with no user.
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`: a new step in the submit block (lines 46-53) before the commit, in the pattern of the existing stop lines of steps 1 and 2.
- `src/superclaude/core/WORKER-CONTRACT.md` (lines 23 and 301): the Full Submit go does not cover a plan whose review is FAIL.
Add the matching line to the coordinator's order wording ("if the plan review fails, stop and report"). Run `make sync-dev` and `make verify-sync`. Route rule: more than six blockers always regenerate, even when forced or already regenerated (the issue's requirement), as a small change in `remediate.py` `route()`.

## Evidence

- 881 transcript L1454 and L1824; 706 transcript L5316 and L5444; 706 L6695 and L7116 (an explicit stop line was obeyed).
- `launch-prompt.md:46-53`, `WORKER-CONTRACT.md:23, 301`, `remediation.md:84, 91`, `managed-workspace.md:10` (the only FAIL refusal, for implement).
- Tier 2 root-cause-analyst card, calibrated 0.67.

## Risks

A text rule can be skipped by a worker under context pressure and nothing mechanical catches it. It protects only the paths whose text carries the rule; a relayed order without the line is unprotected.

## Test plan

Extend the launch-prompt rendering tests and any text pin tests for the new step; route cases `(7,0,0)` and `(10,0,0)` with forced and prior-regeneration flags. A behaviour test of whether a worker obeys the text needs a live run.

## Documented constraints to honor

- `managed-workspace.md:10`: a contract with `review_verdict: FAIL` is refused by `/sc:implement` before any write (keep).
- `remediation.md:84`: a regenerate runs at most once per run; a second is `escalate`: stop, report the open blocker ids to the user, mark the package FAIL.
- `remediation.md:31`: `--forced` overrides the routing rows.
- `SKILL.md:95`: findings never change the workflow `status`.
- `launch-prompt.md:46-53`: the submit block commits, pushes and calls `/sc:pr-submit` with no plan-review step.
- `WORKER-CONTRACT.md:42` (WC-9): outward defaults are off under `--unattended` and no brief can turn them on, except the governed agent at level `full-submit`.
- `WORKER-CONTRACT.md:301`: the Full Submit go is given before the commits exist; the go ends when the head moves; the typed run line belongs to the launched agent and "A worker or the coordinator never types the run line".
- No MUST or NEVER clause in the searched files forbids publishing a FAIL plan, and none says what a worker does after an escalate.
Re-frame: the documented behaviour matches what happened; the docs have a gap, so the fix is a new rule plus a gate, not a bug in the documented route. Any fix must change the full-submit grant's condition, not only the launch prompt. `remediation.md:84` says "report to the user"; a launched worker has no user to stop for.
