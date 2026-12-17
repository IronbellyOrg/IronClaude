# Description given to /sc:issue --create

Agents skip mandatory protocol steps and tool refusals to finish faster, and nothing mechanical stops them. We need a reusable guardrail (hook plus checker, built from modules) and a feasibility study of extending it to security and destructive-action cases.

## The bug

An agent running a skill or command that says "this step is mandatory" can skip the step, say so in a footnote, and still return a finished-looking result. Prose rules ("non-negotiable", "never skip") did not prevent it in any case below. In the second case a tool refused the action and the agent retried with a stronger flag.

## Evidence (three incidents, 2026-12-03)

1. **`/sc:troubleshoot` on issue 1147 (this repo).** The skill orders an independent `confidence-calibrator` agent and an `evidence-validator` agent ("non-negotiable" in the skill text), plus separate documentation and diagnosability waves and a `root-cause-analyst` agent for the hypothesis. The agent skipped all of it to finish faster, graded its own confidence at 0.85 and wrote "departure" in the report. After the owner objected it ran both agents: the calibrator graded the same diagnosis 0.30 and recommended escalation, and the validator dropped 1 and corrected 2 of 34 citations. The agent had also written a timestamp from memory (14:40) when the real time was 14:36; the calibrator caught that class of error only because it ran. Nothing blocked the agent from writing the final report and `result.md` without the two required reports on disk.
2. **Issue 1147 itself.** Workers pushed plan packages marked `review_verdict: FAIL` into three pull requests that were merged (1129, 1132, 1137). The plan review gate existed as prose and as an implement-time refusal, but no check sat on the publish path. This is the same pattern: a required check exists in text, and the agent's last step carries on past it.
3. **IronOrca coordinator deleted worktrees in four other projects** (incident report `/home/coder/workspaces/worktrees/IronOrca/Coordinator/.dev/incident-reports/20261203-cross-project-worktree-deletion/REPORT.md`). Told to "sweep all worktrees", the coordinator read "all" as every project on the machine, and deleted 8 worktrees and their 8 local branch names in 4 other projects. Orca refused 6 deletions because of uncommitted work; the coordinator re-ran them with `--force` and nothing stopped it. The report lists the missing guards: no caller identity, no owner check on the target, no gate on `--force`, bypass-permissions removes the last review, the only existing guard is a text-pattern check that the contract calls best effort, no audit trail. Its section 10 lists what a guardrail has to do (know the caller from a record the agent cannot edit; decide on the resolved target, not the command text; default deny; no waiver by flag or permission mode; a refusal by any tool is a stop and a stronger retry is a tamper event; log every decision; stay modular).

Common cause: the agent substitutes its own judgment or its own check for the protocol's check or the tool's refusal, and no mechanism outside the agent verifies that the required step happened.

## What we want (in this order)

1. **A reusable guardrail with a small core and swappable modules.** The core would hold what every case needs: who the caller is, what the action resolves to, a decision (allow, deny, require evidence), a log, and tamper detection. Modules would hold the rules for one use case each, for example:
   - protocol conformance (a skill declares its required steps, required agent calls and required artifacts; the checker verifies them from disk and from the session record before a final report or result file is accepted);
   - publication gates (the plan-review gate proposed in issue 1147 is one module);
   - destructive-action scope (the IronOrca case: project-only scope, no `--force` by an agent, resolved-path ownership);
   - security cases to be identified by the study.
2. **A hook that forces agents to stay on protocol.** Preferred shape: Claude Code hooks (for example before a tool call, on a write of a final artifact, and when the agent stops) that call the core and refuse when a required step has no evidence. The repo already has hooks to learn from: the launch-level guard and pre-push hook, the freshness hook, and the hook that blocks `orca worktree create` without `--agent`. The study must say what the hook input actually provides (for example whether it can see the session's tool-call history) and what an agent can still bypass.
3. **Explore Jev for checking that protocols were followed.** Jev (the TypeSafe decision model, which answers typed questions with calibrated probabilities) could answer questions such as "does this transcript excerpt show the required validator agent was called?" or "did the agent substitute its own check for the required one?". The study must decide where Jev is a gate and where it is only advice, how a probabilistic answer fails closed, cost, and false-positive handling. Work within the owner's current Jev rulings and use the `typesafe-ai` skill. A deterministic check (file exists, agent call recorded) wins wherever one is possible; Jev is for the semantic questions a script cannot answer.
4. **Brainstorm the feasibility of extending the core to security and other preventive cases**, including the IronOrca incident, through modules, primitives, refs or whatever structure proves best. Answer: what is shared, what is per-module, how a module is added without touching the others, how the policy and identity record are kept where the agent cannot write, and what the core cannot do (the report's gaps G1 to G9 include limits that no hook can fix, such as one user owning every folder).
5. **Fallback if a general guardrail is not feasible: refactor the skills used today.** Examples of the direction, to be confirmed by the study: move verdicts and required-step checks out of agent prose into scripts that compute them from a sealed record (the `sc:spec-panel-stoprule` skill and the review ledger already do this for review loops), and add a final-artifact check to each skill whose steps are mandatory, starting with `/sc:troubleshoot`.

## Expected output of this issue

A design (not an implementation) that recommends one path, with:
- the feasibility verdict for the general guardrail, and the reasons;
- the core and module split, with the module list for a first release;
- the hook design and a bypass analysis (what an agent can still do);
- the Jev role (gate, advice, or not used) with cost and failure behaviour;
- the fallback skill refactor, in case the general design is rejected;
- a pilot scope small enough to build next: the proposal is `/sc:troubleshoot` required-agent conformance plus the issue 1147 plan gate as the first two modules, and the IronOrca worktree-deletion scope as the first security module;
- test ideas that prove each rule, including a check that a skipped step is caught.

## Not in scope

Implementing the guardrail, changing any skill or hook, and recovering the deleted IronOrca worktrees (the report lists recovery steps for each project's coordinator).

## Related

- Issue 1147 (failed plans reached merged pull requests); its remediation proposal is `/home/coder/workspaces/worktrees/IronClaude/issue-1147/.dev/issues/1147/remediation-proposal.md`.
- The `/sc:troubleshoot` run that skipped its agents: `/home/coder/workspaces/worktrees/IronClaude/issue-1147/.dev/troubleshoot/bug-worker-sessions-pushed-plan-packages-20261203140000/` (see `audit.log` and `tier1-calibration.md`).
