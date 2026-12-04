# Fix proposal 2: a shared read-only publish gate called before the push and the PR

## Problem statement

Worker sessions committed, pushed and opened pull requests 1129, 1132 and 1137 for plan packages whose `return-contract.yaml` says `review_verdict: FAIL`. Nothing on the publish path reads the contract: the launch-prompt submit block, the Full Submit grant, `/sc:pr-submit` and the push hook never look at `review_verdict` or `open_blockers`. Both workers ran `git push` before `/sc:pr-submit`. Two of the three pushes were driven by coordinator-relayed orders with no stop condition, one by the launch-prompt submit block. The workers knew the verdict but nothing told them FAIL meant stop.

## Proposed change

Add `remediate.py gate --root <checkout> [--base <ref>]` (read-only, standard library, one parser for every caller):
1. Check only `<root>/.dev/tasks/{to-do,done}/<id>/return-contract.yaml`, one level deep, never `artifacts/`; only ids the branch touches (diff against the base plus working-tree changes); skip ids whose directory no longer exists.
2. Refuse when top-level `review_verdict` is anything but absent or exactly PASS (quotes, comments and case stripped) or when `open_blockers` has any element (inline `[a]`, `["a"]` or a `- ` block list). FAIL with an empty list and blockers without FAIL are both refused.
3. Refuse on a duplicated key, a missing contract on a touched live package, a scalar `open_blockers` other than `[]`, `null` or `~`, or a symlinked contract. Never read `finding_counts`.
4. Print JSON; exit 1 with `E-PLAN-REVIEW-FAIL` or `E-PLAN-CONTRACT`.
Call it from: (a) the launch-prompt submit block, a new step before the commit (outcome `blocked`, no commit, no push); (b) `/sc:pr-submit` Wave 0 before `gh pr create`, through a `plan_gate_ok` helper in `pr_submit/fsm.py`; (c) the `WORKER-CONTRACT.md` grant (lines 23, 42, 301): the Full Submit go does not cover a plan the gate refuses; (d) the coordinator's order wording ("if the plan review fails, stop and report"). The pre-push hook stays out of the first release (it cannot read plan files under its own rules and a template change has a re-claim cost).
Route rule in `remediate.py` `route()`: more than six blockers always return `regenerate`, ahead of a forced route and ahead of "already regenerated in this run" (the issue's requirement), bounded by a regeneration counter that `mark` and `place` carry forward in the contract, with a cap at which the run ends `blocked` and nothing is published (the cap value is an owner decision).
Owner exception: the owner's order is honoured by the person typing the run line in their own session (`WORKER-CONTRACT.md:301`); no flag an agent can type.

## Evidence

- Tier 1 card (0.58), quality-engineer card (0.30; parser shapes, 22-case test matrix), system-architect card (0.30; layer analysis); `launch-prompt.md:46-53`, `WORKER-CONTRACT.md:23, 42, 301`, `launch-level-pre-push.sh:17, 188-199`, `sc-pr-submit-protocol/SKILL.md:282`, `remediate.py:62-83, 557-607, 683`.
- Nested reflect contracts under `artifacts/` also carry `review_verdict: FAIL`; `finding_counts` is stale in archived contracts (121217 stores blocking 4 with six open); a live FAIL package from PR 1132 sits in `to-do/` on integration.

## Risks

A fail-closed parser blocks a push on an odd contract shape (the refusal names the package and key). The gate trusts a contract the worker writes; it stops inadvertent publication, not a determined agent. A `/sc:pr-submit` Wave 0 check comes after the push when the worker pushed first; the submit-block step and the grant text cover the bare push. If `fsm.py` is only described in prose, Wave 0 is agent-executed and skippable.

## Test plan

`tests/skills/test_plan_gate.py` (new; 22-case matrix: FAIL with and without blockers, block and inline lists, stale counts, nested contracts, duplicated keys, passing replacement with archived FAIL predecessors, untouched FAIL package, deleted path, `done/`, symlink); `tests/skills/test_workflow_remediation.py` (route cases above six with forced and prior-regeneration flags, counter carry-forward through `place`); `tests/skills/test_issue_orca_worktree.py` (gate step before `git commit` in the full submit prompt); `tests/pr_submit/test_pre_pr_checks.py` (`plan_gate_ok` fails closed).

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
