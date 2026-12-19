/model claude-gw-tier1b

# Next steps for #961

Plan boundary: after step 1
Stage: plan
Level: full

Run these in order, after the `/model` line (use `claude-gw-tier2` when `claude-gw-tier1b` is not in your /model list). `/sc:issue` itself does not run them: the agent it launches does.

1. `/sc:workflow "Plan the research in issue 961 (reviewer-first PR template) as scoped in @.dev/issues/961/issue-summary.md and its acceptance criterion REQ-961001. Research only: no template rollout, no formatter implementation (issue 956 is separate), no edit to an old PR before the recommendation is reviewed. Issue 958 stays out of the acceptance text." --depth standard --handoff none`
   - Input: `@.dev/issues/961/issue-summary.md` and `@.dev/issues/961/accuracy-check.md`
   - The plan covers: baseline of the 72-line incumbent `.github/PULL_REQUEST_TEMPLATE.md` and how people and automated PR creation fill it; a comparison of maintained public or approved templates with links; at least three variants (a minimal revision and a size-aware one among them); rendering the incumbent and each variant on the same three real PRs (PR 951's current body, a small fix such as PR 1175, a larger change); measurements kept apart from judgments; tradeoffs; and an exact recommended template diff posted for review. The checks that read the template (`tests/core/test_default_branch_agreement.py`, `tests/core/test_pr_template_launch_contexts.py`) must still hold for the recommended wording.
2. `/sc:implement <plan path printed by step 1>`
   - Input: the actual printed plan `.dev/tasks/to-do/<id>/<id>.md`
   - After step 2, write `.dev/issues/961/result.md` (three lines: `outcome`, `artifacts`, `pull_request`). Post nothing on any issue; the coordinator posts. Delete no worktree or branch.

- Effort estimate: 6.5 hours
