# Hypothesis: no step on the publish path reads a plan's review verdict, so a FAIL plan reaches commit, push and PR whenever the worker's last step ends

**Agent**: root-cause-analyst (written by the orchestrator, not by the separate agent; disclosed)
**Tier**: 1
**Timestamp**: 2026-12-03T14:36:15Z
**Cause class**: Missing guard / missing validation at a boundary
**Claim class**: `mixed`
  — a static absence (no gate exists in the launch prompt, /sc:pr-submit, push hook) plus the recorded history of two workers
**Evidence class**: `source_static`
  — source and contract files Read; no execution, no transcript
**Verdict direction**: `AFFIRM`
**Consistency with docs**: not_applicable
runs-in=unknown

## Claim

The `--submit` block of the launch prompt orders commit, push and `/sc:pr-submit` after the last step with no check of `review_verdict` or `open_blockers`. No later layer checks either: `/sc:pr-submit` has no such check and the push hook guards only main, master and integration. A second regenerate becomes `escalate`, which only reports and marks the contract FAIL, so the worker carries on to the submit block. Separately, a forced route and the per-run regenerate flag override the blocker count in `remediate.py`, which is how 1132 got a surgical route on 10 blockers.

## Evidence

- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:45-52` — the submit block: PR check, regression gate, issue wording, commit, push; no plan-review step
- `/home/coder/workspaces/worktrees/IronClaude/issue-881/.dev/issues/881/launch-prompt.md` — the prompt as rendered at 09:22:59Z: level full, submit, stage plan "Stop at the tasklist package", commit, push, `/sc:pr-submit --monitor 3`
- `src/superclaude/hooks/scripts/launch-level-pre-push.sh:17` — protected refs are `refs/heads/main refs/heads/master refs/heads/integration` only
- `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:73-74` and `:81-82` — a forced route wins; a second regenerate becomes escalate
- `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:84` — escalate is "stop, report the open blocker ids to the user and mark the package FAIL"
- `/home/coder/workspaces/worktrees/IronClaude/issue-881/.dev/tasks/archive/TASK-WF-regenerateSource-20261203-095536/return-contract.yaml` — `review_verdict: FAIL`, 10 open blockers, status partial; PR 1129 pushed it
- Search of `src/superclaude/skills/sc-pr-submit-protocol/` for `review_verdict`, `open_blockers`, `.dev/tasks`, `TASK-WF`: 0 matches

## Proposed Fix

Add one shared plan gate (`remediate.py gate`) that refuses a touched live plan package with `review_verdict: FAIL` or open blockers; call it from the launch submit block and from `/sc:pr-submit` Wave 0. Make more than six blockers always route to `regenerate`, with a chain cap. Files: `remediate.py`, `refs/remediation.md`, `SKILL.md` of sc-workflow-protocol, `templates/launch-prompt.md`, sc-pr-submit-protocol `SKILL.md` and `pr_submit/fsm.py`.

- New: `tests/skills/test_plan_gate.py`, extended `tests/skills/test_workflow_remediation.py`, `tests/skills/test_issue_orca_worktree.py`, `tests/pr_submit/test_pre_pr_checks.py`

## Confidence

Self-reported confidence: 0.85

Per-dimension self-assessment:
- Evidence grounding: 1.0 — each citation re-read in this session
- Runtime check: 0.5 — claim is mostly static absence; no worker transcript or replay (runs-in=unknown)
- Symptom coverage: 1.0 — explains all three PRs (1129 by prompt plus route, 1132 and 1137 by prompt plus escalate)
- Reproducibility fit: 0.5 — history is reconstructed from contracts and PR bodies, not replayed
- Fix directness: 1.0 — the gate sits exactly where the chain lacks a check
- Domain coherence: 1.0 — one subsystem (issue pipeline and workflow routing)

## Risks

A gate that reads contract text can refuse a legitimate push when a contract has an odd shape; fail-closed by design.

## If I'm wrong, it's probably because...

The workers pushed on an explicit chat order from the coordinator or owner, not because of the prompt text.

## Falsification standard

A worker transcript showing the plan-review verdict was checked and the push was ordered anyway, or a gate on the publish path that this search missed, would disprove it.

## Evidence classification

- **Claim class**: mixed — static absence plus recorded worker history
- **Evidence class**: source_static — files Read, nothing executed
- **Runtime check performed?**: no — no worker session is replayable from here
- **If REFUTE verdict, coverage statement**: not applicable

## Alternatives considered

- Workers ignored an existing gate: rejected, no such gate exists in the three layers searched.
- Owner-ordered pushes: not excluded; not observable from files (see Grounding gaps).

## Grounding gaps

Worker transcripts not read. Order behind the forced surgical route of 1132 not on disk. Plan-stage prompt of issue 706 not on disk. Diagnosability audit was not run (no runtime failing component); Wave 1.5 documentation grounding was not run as a separate pass.
