# Troubleshoot Report

**Target**: Worker sessions pushed plan packages with review_verdict FAIL into pull requests 1129, 1132 and 1137, which were merged (issue 1147)
**Type**: bug
**Tier reached**: 2
**Confidence**: 0.67 (independent calibrator of the root-cause-analyst Tier 2 card; the Tier 1 card calibrated 0.58, the quality-engineer and system-architect cards 0.30 each)
**Status**: partial
**Escalation reason**: low_confidence
**Test is wrong**: false
**Behavior is documented**: false
**Doc context card**: /home/coder/workspaces/worktrees/IronClaude/issue-1147/.dev/troubleshoot/bug-worker-sessions-pushed-plan-packages-20261203140000/doc-context.md
**Duration**: 5156 seconds (from 2026-12-03T14:00:00Z, the output directory's creation)
**Date**: 2026-12-03T15:25:56Z

---

## Summary

Three plan packages whose contract said `review_verdict: FAIL` were committed, pushed and opened as pull requests by two worker sessions, because no step on the publish path reads that verdict and no instruction says that FAIL means stop. The session transcripts show both workers knew the verdict and published anyway: the first push followed the launch prompt's submit block, the other two followed coordinator-relayed orders that said to open a pull request with no condition on the review. The reported cause is supported at confidence 0.67, below the 0.85 bar, because the evidence is the transcripts and source files only: nothing was replayed and the workers' reasons are not recorded. The report is `partial`: the debate that chose the fix did not converge, an independent review of the merged fix found four blocking points (corrected in the proposal, not re-reviewed), and pipeline hardening closure is NOT PROVEN because the fix is not built.

## Documentation Context

- **Relevant refs**: `docs/designs/surgical-remediation.md`, `docs/designs/sc-issue-launch-level-hook.md`, `docs/designs/sc-issue-claim-pipeline-flag.md`, `docs/designs/issue-pipeline-guard-g2-no-to.md`, `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`, `.dev/releases/current/v5.0.0/QA-LOOP-FINDINGS.md`
- **Documented behavior**: `escalate` means "stop, report the open blocker ids to the user and mark the package FAIL"; only `/sc:implement` refuses a FAIL package; the Full Submit go is given before the commits exist and is not conditioned on the review result. The docs have a gap (no rule on publishing or on what a worker with no user does), not a stated rule that was broken.
- **Restrictions honored**: `managed-workspace.md:10` (implement refusal kept); `SKILL.md:95` (findings never change workflow status); `WORKER-CONTRACT.md:42` and `:301`.
- **Restrictions overridden**: `remediation.md:84` and `:31` and `SKILL.md:101` (the more-than-six rule contradicts them; the proposal amends them in the same change).
- **Card path**: /home/coder/workspaces/worktrees/IronClaude/issue-1147/.dev/troubleshoot/bug-worker-sessions-pushed-plan-packages-20261203140000/doc-context.md

## Diagnosability Context

**Verdict**: partial
**Complexity classification**: trivial
**Captured-bytes (failing run)**: 15253012 (issue-881 transcript) and 26300564 (issue-706 transcript), whole-session sizes

The helper `remediate.py` has no logging; its only signals are the JSON it prints and stderr error lines, and nothing reads them. The gap: no durable record of an escalate or FAIL exists apart from the session transcripts, so the diagnosis rests on the transcripts and the workers' reasons stay unobserved. The audit did not hard-stop; the incident is fully captured in the transcripts.

(Full card: /home/coder/workspaces/worktrees/IronClaude/issue-1147/.dev/troubleshoot/bug-worker-sessions-pushed-plan-packages-20261203140000/diagnosability-context.md)
(Tasklist (informational): /home/coder/workspaces/worktrees/IronClaude/issue-1147/.dev/troubleshoot/bug-worker-sessions-pushed-plan-packages-20261203140000/diagnosability-tasklist.md)

## Diagnosis

**Root cause**: The publish path (the launch prompt's submit block, the Full Submit grant, `/sc:pr-submit`, the push hook) never reads a plan package's `review_verdict` or `open_blockers`, and no instruction tells a launched worker that FAIL means stop. Both workers knew the verdict and treated the `/sc:implement` refusal as FAIL's only consequence.

**Cause class**: Other (a missing gate and a missing rule at a boundary; the code ran as documented)

**Detailed explanation**: Worker 881 ran the route helper, got `escalate`, marked the package FAIL and, 84 seconds later, ran `/sc:pr-submit` (transcript L1426 to L1570); its own words before the commit were "review FAIL" (L1454). Worker 706 got `escalate` and marked FAIL at L5259 and published at L5444 with "review verdict FAIL" in the title. Pull request 1132 and 1137 followed coordinator-relayed owner orders ("open it as a new pull request ... /sc:pr-submit") with no condition on the review; where an order did carry "if the re-review fails, stop and report" (706 L6695, L7116) the worker stopped and pushed nothing. A second, separate defect explains why 1129 carried ten blockers and 1132 a forced surgical route: `route()` lets a forced route and a per-run regenerate flag override the blocker count, and the flag resets each run. Of the three merged pull requests only 1129 (10 blockers) is a "more than six" case; 1132 and 1137 carried exactly six open blockers (the 706 route call was fed `--blocking 6`, although that contract also stores a stale `finding_counts` blocking 9, and the 881 `121217` contract stores 4 beside six open), so only a publish gate would have stopped them. The 84 seconds are counted from the `escalate` result (L1426, 10:09:29Z) to the `sc:pr-submit` call (L1570, 10:10:53Z); the `mark` call at L1455 came 66 seconds before the call. Evidence is in `tier1-observation.md`; see the Evidence section.

## Evidence

1. `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:45-53` — the submit block: "After the last step: 1. Check that no pull request is already open ... 4. Commit ... 5. Push ... 6. Run `/sc:pr-submit --monitor 3`"; no step reads the plan review result
2. `src/superclaude/core/WORKER-CONTRACT.md:301` — "That go is given before the commits exist." and "A worker or the coordinator never types the run line."; `:23` grants commit, push and PR to the governed agent at level `full-submit`
3. `src/superclaude/hooks/scripts/launch-level-pre-push.sh:17` — `L2_PROTECTED=(refs/heads/main refs/heads/master refs/heads/integration)`; a feature branch is never checked
4. `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:298` and `:299` — Wave 0 is shell prose for the agent ("BEFORE creating anything"); no `review_verdict`, `open_blockers`, `.dev/tasks` or `TASK-WF` appears anywhere in `src/superclaude/skills/sc-pr-submit-protocol/` (0 matches in 23 files, confirmed by the evidence-validator)
5. `src/superclaude/pr_submit/fsm.py:620` — `def pr_head_ok(`; no `src/superclaude` Python file calls it; the other hits are prose in `SKILL.md` (`:299`, `:308`) and `refs/conflict-mechanical.md`, tests, and a manual check in `docs/testing/v5.0.0/user/D07-pr-submit.md` (the validator read `SKILL.md:299` directly and assumed `:308` is prose from its place in Wave 0)
6. `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:73-74` and `:81-82` — `if forced is not None: result = forced`; `if result == "regenerate" and regenerated_already: result = "escalate"`
7. `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:84` and `:91` — "A second `regenerate` result is `escalate`: stop, report the open blocker ids to the user and mark the package FAIL"; the run "escalates to the user, and `/sc:implement` refuses the package"
8. `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:10` — "A contract that carries `review_verdict: FAIL` is refused before any write ... STOP `E-MANAGED-REVIEW-FAIL`" (the only FAIL refusal; implement only)
9. issue-881 worker transcript `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-881/0bdaec2a-51b9-475c-89c1-de4615094636.jsonl` L1422 to L1426 (route `--blocking 10 ... --regenerated-already` gives `escalate`), L1455 (`mark --review-fail`), L1516 (commit), L1544 (push), L1570 (`sc:pr-submit`), L1828 (relayed order to open a new pull request), L1884 (the worker's own `--remediate surgical`)
10. issue-706 worker transcript `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-706/ccd9cb0a-c8e3-4aee-a266-c1208f374c60.jsonl` L2896 (relayed order), L5259 (escalate), L5332 (commit), L5361 (push), L5444 (Skill `sc:pr-submit-protocol`, title "review verdict FAIL"), L6695 and L7116 (orders with a stop condition; the worker stopped)
11. contracts: `/home/coder/workspaces/worktrees/IronClaude/issue-881/.dev/tasks/archive/TASK-WF-regenerateSource-20261203-095536/return-contract.yaml` (FAIL, ten open blockers) and `.../TASK-WF-regenerateSource-20261203-121217/return-contract.yaml` (`finding_counts` blocking 4 beside six open blockers); `/home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/tasks/archive/TASK-WF-designSpec-20261203-123603/return-contract.yaml` (FAIL, M2-01 to M2-06)
12. `gh pr view` of 1129, 1132 and 1137 (not re-run by the validator): bodies disclose the FAIL; merged 2026-12-03T11:57:27Z, 13:01:40Z and 13:18:29Z

## Proposed Fix

A layered change set, in three commits, in `/home/coder/workspaces/worktrees/IronClaude/issue-1147/.dev/issues/1147/remediation-proposal.md`: a read-only `remediate.py gate` with a strict parser, called from a new submit-block step before the commit and from `/sc:pr-submit` Wave 0; one stated definition of "stop" for a worker with no user; a condition on the Full Submit grant; the coordinator's order wording; and the route rule (more than six blockers always route to `regenerate`, ahead of a forced route and of "already regenerated", bounded by a regeneration counter that `mark` and `place` carry forward, with a cap at which the run ends blocked and publishes nothing), plus the three amended sentences it contradicts.

**Files to change**:
- `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` — `gate` subcommand; `route()` clamp and `--regenerations`; `mark` and `place` carry the counter
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` — gate step before the commit
- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` and `src/superclaude/pr_submit/fsm.py` — Wave 0 gate run and `plan_gate_ok` decision helper
- `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` and `SKILL.md` — stop definition; amended lines 84, 31 and 101
- `src/superclaude/core/WORKER-CONTRACT.md` — grant condition at lines 23, 42, 301
- the coordinator's relayed-order wording (location not observed)

**Test to verify**:
- `tests/skills/test_plan_gate.py` (new): the 23-case gate matrix
- `tests/skills/test_workflow_remediation.py`: route cases above six blockers with forced and prior-regeneration flags, counter carry-forward through `place` and `mark`
- `tests/skills/test_issue_orca_worktree.py`: gate step before `git commit` in the full submit prompt
- `tests/pr_submit/test_pre_pr_checks.py`: `plan_gate_ok` fails closed

**Apply with**: this run did not use `--fix`; nothing is applied. Implementation follows `/sc:workflow` then `/sc:implement`, started by a person, after the owner answers the four decisions in the proposal (cap value, the owner's publish exception, the pre-push hook, a plan digest).

## Alternative Fixes Considered

- **Fix 1 — a stated rule only, no new script** (from the root-cause-analyst card, 0.67)
  - Kept as a layer, rejected as the only fix: the nested reflect contracts and stale `finding_counts` make "carries FAIL" ambiguous for an agent; relayed orders without the rule remain unprotected; its behaviour cannot be tested without a live run.
- **Fix 2 — the quality-engineer's ordering: keep "already regenerated" ahead of the clamp, no cap yet** (0.30)
  - Rejected because it contradicts the issue text ("even after an earlier regeneration") and the 881 L1422 input would still escalate; the clamp needs a counter instead.
- **Fix 3 — the pre-push hook as the first layer**
  - Deferred, not rejected: it is the only layer outside the agent's control, but the system-architect card says it cannot read plan files under its own rules and carries a re-claim cost (claims not re-checked); a feasibility spike is decision 6c.
- **Fix 4 — an `--allow` flag, or a free-text order, that disables the stop**
  - Rejected: an agent could type it, and the same order channel produced two of the three incidents.

## Risk + Rollback

- **Likelihood of regression**: medium in the route rule and the gate parser; low in the text amendments
- **Test coverage of the changed code**: partial. The gate and route logic are testable by script; the text steps and the Wave 0 prose cannot be shown to be obeyed without a live run
- **Rollback**: three commits; revert commit 3 (route rule, counter, amended sentences) as a unit without touching the gate; removing the gate means removing the subcommand and its call sites together

## Follow-up tasks

- Owner decisions 6a (cap value), 6b (how the owner's explicit publish order is honoured under `WORKER-CONTRACT.md:301`), 6c (pre-push hook feasibility spike), 6d (digest of the reviewed plan text). Suggested type: bug.
- A freshly placed plan with no verdict passes the gate (absence passes); closing it means the review step writes `PASS` and `place` writes a pending value the gate refuses. Suggested type: bug.
- Locate the coordinator's order template (not observed) before changing its wording. Suggested type: docs.
- The `/sc:pr-submit` Wave 0 helper `pr_head_ok` has no caller in `src/superclaude` code (`fsm.py:620`); Wave 0 is prose. Suggested type: refactor.

## Grounding Gaps

- The workers' reasoning is not recorded (thinking blocks are empty in the transcripts), so why each worker decided to publish is inferred from what it wrote and did.
- The transcript digest keeps assistant text only when it matches a keyword filter; the Tier 2 root-cause analyst read the raw lines around the key events, but not every line.
- Who typed the 12:47 `/sc:workflow --revise` command in session 881 is not recorded.
- Skill versions installed on the workers' machine at the time were not recovered.
- Codegraph MCP and Augment search were not used by the orchestrator or the analysts (the analysts' Grep tool was denied `rg` at times; they used Read and Glob).
- No test was run and no worker session was replayed, so the runtime check scores 0.5 at best.
- Evidence-validator: it could not check the `gh pr view` data (bodies, commit and merge times) or the launch-guard refusal text seen in this session.
- The first debate-orchestrator agent ended its turn early and left stub artifacts; messaging it was blocked by the launch-level guard. The top-level session ran the advocates and a fresh orchestrator and a merge-executor finished the pipeline; the debate's two position-bias passes were run by one agent, not independent judges.
- The debate ran at depth quick: Round 2, the invariant probe and Round 3 were skipped.
- Claims about the pre-push hook cost (re-claim, `IR7_REFUSE = False`) come from the system-architect card and the calibrator's notes and were not re-checked.
- The reviewer's reports of existing pin tests (`tests/skills/test_worker_contract.py`, `tests/pr_submit/test_static_grep.py`, `test_merge_guard_protocol.py:553`) were not re-read.

## Next Steps

1. The owner answers decisions 6a to 6d in `/home/coder/workspaces/worktrees/IronClaude/issue-1147/.dev/issues/1147/remediation-proposal.md`. Pending diagnosability rows: the tasklist's Task 1 (keep the helper's printed result next to the package) is an optional proposal; its verification is one timestamped line per `route` and `mark` call after a run.
2. The coordinator adds the final report and the proposal to issue 1147.
3. Plan and implement through `/sc:workflow` then `/sc:implement`, started by a person; run `/sc:reflect --mode post` before committing. The built gate then needs the independent off-path review (HC5) and the positive witness (HC1).

## Audit

- **Hypothesis cards**: tier1-hypothesis.md (first draft kept as tier1-hypothesis-orchestrator-draft.md), tier2-root-cause-analyst-hypothesis.md, tier2-quality-engineer-hypothesis.md, tier2-system-architect-hypothesis.md; calibrations beside each (tier1-calibration.md, tier1-calibration-orchestrator-draft.md, tier2-*-calibration.md), all under /home/coder/workspaces/worktrees/IronClaude/issue-1147/.dev/troubleshoot/bug-worker-sessions-pushed-plan-packages-20261203140000/
- **Adversarial artifacts** (Tier 2 only): /home/coder/workspaces/worktrees/IronClaude/issue-1147/.dev/troubleshoot/bug-worker-sessions-pushed-plan-packages-20261203140000/adversarial/adversarial/ (status partial; 52% agreement; base V2 0.875 against V1 0.650)
- **Self-review** (Tier 2 only): FAIL with four blocking points (B1 to B4), see self-review.md; corrections applied in the proposal, not independently re-reviewed
- **Audit log**: /home/coder/workspaces/worktrees/IronClaude/issue-1147/.dev/troubleshoot/bug-worker-sessions-pushed-plan-packages-20261203140000/audit.log

## Pipeline Hardening Closure

**Applicable**: true
**Closure verdict**: blocked
**Waiver status**: none
**Backtest status**: not_run
**Off-path review**: required

**Wave statuses**:

- **HC0 Applicability + Boundary Scan**: PASS — three boundaries (gate-status-enum, persisted-state, sibling-pipeline) scanned and judged applicable
- **HC1 Runtime-Entrypoint Verification**: FAIL — the negative witness exists (the two recorded sessions publish FAIL plans) but no positive witness can exist until the gate is built
- **HC2 Contract Enumeration**: PASS — 11 ledger rows, no unclassified live consumer; implement, the reflect handoff and the claim locator fail closed, the publish path does not read the token
- **HC3 Unmask + Sweep**: N/A — no classifier exists yet; its fixtures are pre-registered as cases A1 to A23
- **HC4 Effective-Input Proof**: N/A — no indirect review selector is involved; a related gap (the verdict is not bound to the reviewed plan text) is recorded as decision 6d
- **HC5 Off-Path Reviewer + Waiver**: FAIL — required for a gate that controls HALT of a push; not performed on a built gate

**Evidence cards**:

- Runtime-entrypoint card: /home/coder/workspaces/worktrees/IronClaude/issue-1147/.dev/troubleshoot/bug-worker-sessions-pushed-plan-packages-20261203140000/runtime-entrypoint-card.md
- Contract ledger: /home/coder/workspaces/worktrees/IronClaude/issue-1147/.dev/troubleshoot/bug-worker-sessions-pushed-plan-packages-20261203140000/contract-ledger.md
- Unmask/sweep card: /home/coder/workspaces/worktrees/IronClaude/issue-1147/.dev/troubleshoot/bug-worker-sessions-pushed-plan-packages-20261203140000/unmask-sweep.md
- Effective-input card: /home/coder/workspaces/worktrees/IronClaude/issue-1147/.dev/troubleshoot/bug-worker-sessions-pushed-plan-packages-20261203140000/effective-input.md

**Known escapes caught**: None claimed

**Closure blockers**:

- NOT PROVEN — failed hardening wave: HC1, HC5
