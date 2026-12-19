/model claude-gw-tier1b

# Next steps for #1147

Plan boundary: after step 3
Stage: debug
Level: worktree

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does. Owner order of 2026-12-03: troubleshoot exactly what led worker sessions to push plan packages with review_verdict FAIL into pull requests that were merged (PRs 1129, 1132, 1137), how the plan reached the pull request without being regenerated, and what changes prevent it, so that any open blocker stops a push and more than six blockers always force a full regenerate. No fix is applied at this level.

1. `/sc:troubleshoot "Worker sessions pushed plan packages with review_verdict FAIL into pull requests 1129, 1132 and 1137, which were merged. Find exactly how each plan reached a pull request without the review gate or a regenerate stopping it, trace every step the issue-881 and issue-706 workers took, and name the changes needed so any open blocker stops a push and more than six blockers always trigger a full regenerate." --type bug`
   - Input: `@.dev/issues/1147/issue-summary.md`, `@.dev/issues/1147/analysis/analyze-remediate.py.md`, the issue body of #1147, the package contracts under `/home/coder/workspaces/worktrees/IronClaude/issue-881/.dev/tasks/archive/` and `/home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/tasks/`, and the bodies of PRs 1129, 1132 and 1137.
2. Write the final report to `.dev/issues/1147/troubleshoot-final-report.md`: timeline of every step each worker took, the root cause with file:line evidence, why no regenerate ran, and why nothing refused the push.
3. Write the remediation proposal to `.dev/issues/1147/remediation-proposal.md`: each change (file, what changes, why), the new route thresholds (more than six blockers forces a full regenerate, no push with any open blocker), the tests that prove each change, and risks. Then write `.dev/issues/1147/result.md` (outcome, artifacts, pull_request: none) and stop. The coordinator adds both files to the issue.

- Effort estimate: 24 hours
