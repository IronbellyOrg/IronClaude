# Reviewer brief (UC-1, pre-execution), read-only

Worktree root: /home/coder/workspaces/worktrees/IronClaude/issue-1030 (all paths below are absolute under it).
Codegraph index_state: stale. Do NOT call codegraph. Use Read, Grep, Glob only.

Spec (source): .dev/tasks/to-do/TASK-WF-remediationSourc-20261201-223554/source.md
Plan (tasklist): .dev/tasks/to-do/TASK-WF-remediationSourc-20261201-223554/TASK-WF-remediationSourc-20261201-223554.md
Target code: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
Tests: tests/skills/test_closeout_protocol.py
Coverage matrix (deterministic, lexical): .dev/reflect/pre-remediationSourc-20261201223933/artifacts/coverage-matrix.json (32 inferred requirements, 27 matched; unmapped INF-027, 028, 030, 031, 032 look lexical only)

Job: decide whether the plan, if executed as written, satisfies the spec. Check specifically:
1. Every spec requirement and acceptance criterion is covered by a plan task (name the task).
2. Each plan task cites real files, line anchors and symbols (Read the cited lines; anchors may have shifted; judge by content).
3. Pinned tests the spec lists (:2607, :3013-3019, :2905, :3134, :4097-4136) would still pass given the plan's gate placement. Read those test ranges and the settle.sh functions.
4. Task ordering and Depends on lines are consistent; no task needs an output of a later one.
5. The plan carries the Pipeline Hardening steps (HC1 negative then positive witness, HC2 ledger re-check, HC3 K_swept=5, HC5 off-path post review).

Return (as your final message, complete data, do not claim a file path): a list of findings. Each finding: id, severity (blocking | medium | note), a one-line claim, evidence as file:line you actually Read, the affected plan task, and confidence 0.0-1.0. Say what you checked if you find nothing. Blocking only if correcting it changes a named decision, a required behaviour or an acceptance check, or a safety boundary. Do not edit any file.
