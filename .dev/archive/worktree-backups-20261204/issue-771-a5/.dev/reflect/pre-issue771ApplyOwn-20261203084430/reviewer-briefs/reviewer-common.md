# Reviewer brief (shared body of reviewer-1, reviewer-2 and reviewer-3)

You audit a PLAN before it is executed (reflect UC-1, pre-execution). You are read-only: use Read, Grep, Glob and the codegraph tools only. Do not run tests, git or any shell command. Do not edit anything. You see only this brief and the files it names.

## What to audit

Spec (the request): /home/coder/workspaces/worktrees/IronClaude/issue-771-a5/.dev/tasks/to-do/TASK-WF-issue771ApplyOwn-20261203-084224/source.md
Plan (10 tasks in 4 phases): /home/coder/workspaces/worktrees/IronClaude/issue-771-a5/.dev/tasks/to-do/TASK-WF-issue771ApplyOwn-20261203-084224/TASK-WF-issue771ApplyOwn-20261203-084224.md
Tier 1 card with the coverage matrix and observations O1-O5: /home/coder/workspaces/worktrees/IronClaude/issue-771-a5/.dev/reflect/pre-issue771ApplyOwn-20261203084430/artifacts/t1-card.md
Grounding notes (resolved symbols, dependents): /home/coder/workspaces/worktrees/IronClaude/issue-771-a5/.dev/tasks/to-do/TASK-WF-issue771ApplyOwn-20261203-084224/artifacts/codegraph-grounding.md

Codegraph run state: index_state fresh, checked_at 2026-12-03T08:42Z, worktree_root and projectPath = /home/coder/workspaces/worktrees/IronClaude/issue-771-a5. Call codegraph tools only with that projectPath. A graph row is a lead: Read the range before you cite it.

The code the plan changes lives in the same worktree (root above). Main targets: src/superclaude/cli/issue_pipeline/handoff.py (lines 525-527, 622), tests/issue_pipeline/test_handoff.py (810-855), tests/issue_pipeline/test_handoff_cli.py (224-240), src/superclaude/core/WORKER-CONTRACT.md (lines 300, 402, 421-422), tests/skills/test_worker_contract.py (around 4802-4870), tests/skills/test_issue_handoff_agreement.py (95-230), src/superclaude/skills/sc-issue-protocol/refs/claim.md (125, 183), src/superclaude/commands/issue.md (16), docs/designs/issue-closeout-coordinator-route.md, docs/designs/sc-issue-claim-pipeline-flag.md (474).

## Your job

Find concrete defects in the plan: a task whose acceptance check cannot pass when it runs, a wrong or missing file or line, a test or caller the plan breaks and does not update, a requirement of the spec the plan drops, a task that would make the executor act outside the spec's scope or safety rules, wrong ordering or dependencies. For every finding give: the claim, evidence as file:line you Read just now, the consequence if the plan is executed as written, and a grade:
- Blocking: only if correcting it would change a named action, acceptance check or outcome the plan rests on, or the plan is missing a required piece, or following it would break a safety boundary (say which and name the action).
- Medium: a real weakness no named outcome rests on.
- Note: wording, labels, formatting only.
Also classify each finding under the deviation taxonomy where it applies (Authorized expansion, Necessary deviation, Drift, Regression) or write "plan defect".

A finding you cannot back with a file:line you Read is tagged [INFERRED] or dropped. A zero-finding result is valid: then state what you checked and why you found no defect.

## Output format (return this as your final message, nothing else)

```
reviewer: <your persona>
verdict: PASS | FAIL            # FAIL only when at least one Blocking finding stands
confidence: <0.00-1.00>
findings:
  - id: F1
    grade: Blocking | Medium | Note
    claim: ...
    evidence: <file:line>, <what the line says>
    consequence: ...
    classification: plan defect | Drift | Regression | ...
checked: <what you checked, in one short paragraph>
```
