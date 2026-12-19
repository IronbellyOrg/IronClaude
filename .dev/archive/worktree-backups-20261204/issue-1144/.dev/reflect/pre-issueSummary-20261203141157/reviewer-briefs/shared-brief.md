# Reviewer brief (UC-1 pre-execution audit): plan vs source

You are a read-only reviewer. Audit ONLY whether the plan covers the source and whether the plan's claims about the code are true. Do not run commands. Read files with Read/Grep/Glob. Report concrete defects with file:line evidence; a zero-finding result is valid if you state what you checked.

## Inputs (repo-relative, worktree root /home/coder/workspaces/worktrees/IronClaude/issue-1144)

- Source (spec): .dev/tasks/to-do/TASK-WF-issueSummary-20261203-140923/source.md
- Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-140923/TASK-WF-issueSummary-20261203-140923.md
- Issue body (original ask, quoted): three stale sentences left by PR 1125 (issue 771, amendment A5): (1) claim.md manual `--submit` ban reason is now only "the coordinator starts level full-submit"; the text should state the real rule. (2) The design's F12 row mixes baseline line numbers with this branch's line numbers. (3) WORKER-CONTRACT.md still says a worker never types the run line while the full-submit agent now has an exception. Done when: each of the three texts is corrected, agrees with merged A5 behaviour, and the contract tests that pin these sentences are updated. Text only.

## Grounding hunks (already read by the orchestrator at origin/integration 27e91dc2d, equal to HEAD)

- src/superclaude/core/WORKER-CONTRACT.md:300 "PRs go only through `/sc:pr-submit --monitor 3`, run in an ordinary top-level session as decision D3 states, never as a worker. A governed work agent at level `full-submit` is the one exception (Full Submit go)."
- src/superclaude/core/WORKER-CONTRACT.md:301 (long) contains "...It covers only that issue's first push, its pull request and the fast-forward fix pushes of the one `/sc:pr-submit --monitor 3` run the launched agent starts in its own top-level session; it never covers a merge, a force push, a push to the default or a protected branch, a branch deletion or any other push. A worker or the coordinator never types the run line. The go ends when that run ends, ..."
- tests/skills/test_worker_contract.py:4437-4444 asserts that whole passage as one string ending "worker or the coordinator never types the run line."
- tests/skills/test_worker_contract.py:93-116 pins four full-submit exception phrases (WORKER-CONTRACT lines 23, 24, 42, 300).
- src/superclaude/skills/sc-issue-protocol/refs/claim.md:191 (long) contains "never pass `--submit` by hand: the coordinator starts level `full-submit` through the handoff duty".
- src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2150 only requires `--submit` to go with `--level full` (a hand launch is technically possible).
- src/superclaude/cli/issue_pipeline/handoff.py:525-528 `SUBMIT_AUTHORIZED = True`; :623 refusal `submit-not-authorized` when False.
- docs/designs/issue-closeout-coordinator-route.md:3 declares baseline origin/integration 2eba2d81..., "every line number below is a line of that commit's file"; :26 row F12 cites handoff.py:525-528,623 "(lines on this branch, after the A5 change)", WORKER-CONTRACT.md:300 "(this branch)", launch-prompt.md:46-53,80-86 "(this branch)".
- No test or src file references docs/designs/issue-closeout-coordinator-route.md (Grep).
- No test pins the claim.md "by hand" sentence (Grep).
- tests/skills/test_issue_protocol.py:2522 pins _FULL_SENTENCE and _MANUAL_VS_WATCHER in claim.md.

## What to return

A markdown card with sections: `## Verdict` (one line: PASS or FAIL for the plan as an executable plan against the source), `## Coverage` (each source requirement -> task, or MISSING), `## Findings` (each: file:line evidence, consequence if the plan text is corrected, grade Blocking/Medium/Note using: Blocking only if correcting it changes a decision, a required behaviour, an acceptance check or a quoted number, or a required item is missing, or following the plan would widen approval or break a safety boundary), `## Checked` (what you read and why you concluded no defect where you found none), and `## Confidence` (0 to 1, self-reported). Tag claims you could not ground as [INFERRED].
