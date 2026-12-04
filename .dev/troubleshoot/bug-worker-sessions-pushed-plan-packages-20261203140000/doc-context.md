# Documentation Context Card

**Generated**: 2026-12-03T14:59:42Z
**Wave**: 1.5
**Scope**: src/superclaude/skills/sc-workflow-protocol/, sc-issue-protocol/templates/launch-prompt.md, sc-pr-submit-protocol/, hooks/scripts/launch-level-pre-push.sh

## Release context

- **Release**: v5.0.0 (QA loop findings), with WorkflowV3 as the origin spec
- **Artifacts**: `.dev/releases/current/v5.0.0/QA-LOOP-FINDINGS.md`, `.dev/releases/current/WorkflowV3/SPEC.md`, `.dev/releases/current/WorkflowV3/merged-requirements.md` (under /home/coder/workspaces/worktrees/IronClaude/issue-1147/)
- **Summary**: The workflow plan check is meant to be one advisory read-only reflect pass that cannot loop (a design choice to prevent review loops). It concerns loop length, not whether a FAIL verdict blocks publishing. No release artifact scopes the publish gate or the forced-route override.
- **Confidence**: 0.4

## Architectural docs consulted

Currency verdicts finalized by the parent. File age is the last git change date of the doc against the latest git change of the code surface it describes (git dates, not filesystem times: a worktree checkout resets file times). All gaps are under 90 days.

- `docs/designs/sc-issue-launch-level-hook.md` (changed 2026-12-03) — verdict: `current` — L1 guard and L2 pre-push design; gating is by level and action class, no plan-verdict check.
- `docs/designs/sc-issue-claim-pipeline-flag.md` (2026-12-03) — verdict: `current` — `--pipeline` and `--submit`; the launch prompt's submit block lets the agent push and open the PR. Status: implemented (PR #425), later changed by issue 394.
- `docs/designs/surgical-remediation.md` (2026-11-17) — verdict: `current` — routes none, surgical, regenerate; forced route recorded as forced; under `--unattended` an escalation ends `partial` and the last package keeps `review_verdict: FAIL` (owner decision D2); no gate on publishing a FAIL package.
  > CAUTION: its Status line still says "proposed design (planning only, no code)" although `remediate.py` is implemented; the markers are not deprecated or archived, so the combination rule gives `current`, but treat its status as out of date.
- `docs/designs/issue-pipeline-guard-g2-no-to.md` (2026-11-17) — verdict: `current` — shape check of `--to` on a worker's send and ask.
- `src/superclaude/core/WORKER-CONTRACT.md` (2026-12-03) — verdict: `current` — worker contract; PR only through `/sc:pr-submit --monitor 3`; the full-submit grant (line 23); the publish rule (line 301).
- `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` (2026-11-26) — verdict: `current` — route table, once-per-run regenerate cap, escalate.
- Leads the analyst did not read (unverified, not weighted): `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, `docs/designs/sc-issue-command.md`, `docs/designs/issue-watcher-status-pipelines.md`, `.dev/brainstorms/20261120-pr686-unify/techref/ISSUE-TO-WORK-PIPELINE-TECHNICAL-REFERENCE.md`.

## Restrictions / decisions that constrain the fix

(25 rows kept in `wave1_5-branch-C.md`; the ones that constrain a fix:)

- `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:10` (implement precondition) — "A contract that carries `review_verdict: FAIL` is refused before any write ... with STOP `E-MANAGED-REVIEW-FAIL`" (keep; it guards implement only).
- `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:84` (regenerate cap) — "a regenerate runs at most once per run ... A second `regenerate` result is `escalate`: stop, report the open blocker ids to the user and mark the package FAIL"
- `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:31` (forced override) — "`--forced` ... overrides the rows"
- `src/superclaude/skills/sc-workflow-protocol/SKILL.md:95` (status) — "findings never change the workflow `status`"
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:46-53` (submit block) — commit, push and `/sc:pr-submit` with no plan-review step
- `src/superclaude/core/WORKER-CONTRACT.md:42` (WC-9) — outward defaults are off under `--unattended` and "no brief can turn it on", except the governed agent at level `full-submit`
- `src/superclaude/core/WORKER-CONTRACT.md:301` (publish rule) — the coordinator shows unseen worker commits to the person and pushes on the person's go; the Full Submit go is given before the commits exist and is not conditioned on the plan review verdict
- No MUST or NEVER clause in the searched files forbids publishing a plan with `review_verdict: FAIL` or open blockers, and none says what a worker does after an escalate.

## Re-frame signals

- The documented behaviour matches what happened: `escalate` stops the remediation loop and records FAIL, and the docs name only `/sc:implement` as the refusal. The reported symptom is not a deviation from the docs; the docs have a gap, so the fix is a new rule plus a gate, not a bug in the documented route.
- `WORKER-CONTRACT.md:23` and `:301` grant the full-submit worker commit, push and PR with the go given before the commits exist; any fix must change that grant's condition (or add a refusal before it), not only the launch prompt.
- `refs/remediation.md:84` says "report to the user"; in a launched worker there is no user to stop for, which is the gap the transcripts show.
