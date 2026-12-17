# Reviewer brief (UC-2, post-execution deviation audit), read-only

Worktree root: /home/coder/workspaces/worktrees/IronClaude/issue-1030. Codegraph index_state: stale, so do NOT call codegraph; use Read, Grep, Glob only. You are read-only: run no command, edit nothing.

Spec (driving diagnosis): /home/coder/workspaces/worktrees/IronClaude/issue-1030/.dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/REPORT.md
Source of the plan (requirements and design): /home/coder/workspaces/worktrees/IronClaude/issue-1030/.dev/tasks/done/TASK-WF-remediationSourc-20261201-224834/source.md
Tasklist (7 tasks): /home/coder/workspaces/worktrees/IronClaude/issue-1030/.dev/tasks/done/TASK-WF-remediationSourc-20261201-224834/TASK-WF-remediationSourc-20261201-224834.md
Task log: /home/coder/workspaces/worktrees/IronClaude/issue-1030/.dev/tasks/done/TASK-WF-remediationSourc-20261201-224834/progress.md
Diff (all changes against the baseline commit ca3435a9b, src plugins docs tests): /home/coder/workspaces/worktrees/IronClaude/issue-1030/.dev/reflect/post-closeoutNotMerged-20261201232705/artifacts/diff.patch (834 lines)
Test evidence logs: /home/coder/workspaces/worktrees/IronClaude/issue-1030/.dev/tasks/done/TASK-WF-remediationSourc-20261201-224834/artifacts/t7-positive-witness.log, t1-negative-witness.log, t6-test-run.log. A reflect-owned verification run may finish later at /home/coder/workspaces/worktrees/IronClaude/issue-1030/.dev/reflect/post-closeoutNotMerged-20261201232705/verify-logs/pytest.out (do not wait for it).
Live code: /home/coder/workspaces/worktrees/IronClaude/issue-1030/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh and the tests under tests/skills/.

Job: audit the completed work against the plan and spec, and classify every divergence under the four categories: Authorized expansion (explicitly approved scope addition), Necessary deviation (forced by a constraint, documented inline), Drift (silent change with no spec or tasklist basis and no rationale), Regression (contradicts an acceptance criterion, a constraint, or a previously passing test). Check in particular:
1. Each of the five steps (issue, audit, evidence, entry, task) refuses an unmerged pull request with `escalated why=not_merged`, using only the predicate `(.mergedAt // "") != ""`; a failed or unreadable read keeps the step's own lookup token; nothing is written on refusal; `--match differs` still comes first; `entry` requires `--pr` only after it.
2. Every file the plan said to change was changed, and nothing outside the plan's edit list was (the plan allows src skill folder, docs/designs/sc-closeout.md, tests/skills/test_closeout_protocol.py, tests/skills/test_worker_contract.py, the plugin copy). `branch-landed.sh` is untouched. The plugin copy equals the src copy.
3. Existing behaviour on a merged pull request is unchanged (the existing tests were edited only to add `--pr 34` and a merged pull request fixture).
4. Hardening closure items HC1 (negative then positive witness), HC2 (ledger re-check), HC3 (all five steps swept), HC5 (this review).
5. Any behavioural hole in settle.sh itself (race, wrong exit code, a path that still writes on an open pull request, a message that is wrong).

Return as your final message (complete data, do not claim a file path): a list of deviations. Each: id, class, one-line claim, evidence as file:line you actually Read, affected task, severity (blocking | medium | note), confidence 0.0-1.0. Blocking only if correcting it changes a required behaviour, an acceptance check, or a safety boundary. If you find nothing, say what you checked. Be specific; do not invent findings.
