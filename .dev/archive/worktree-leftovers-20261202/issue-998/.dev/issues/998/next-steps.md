/model claude-gw-tier1b

# Next steps for #998

Plan boundary: after step 1

Run these in order, after the `/model` line (use `claude-gw-tier2` when `claude-gw-tier1b` is not in your /model list). `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow "Implement issue 998 (RP-2, caller map, entry-point document and ledger glossary) as scoped in @.dev/issues/998/issue-summary.md and the issue's Done when list. Docs-only: one new file docs/reference/review-panel-callers.md, no code, prompt, skill or test edits." --depth standard --handoff none`
   - Input: `@.dev/issues/998/issue-summary.md`
2. `/sc:implement <plan path printed by step 1>`
   - Input: the actual printed plan `.dev/tasks/to-do/<id>/<id>.md`

- Effort estimate: 8 hours
- Default row not used: Feature, medium (brainstorm, design, workflow, implement). The issue already states its requirements and acceptance criteria, so the plan is built from it directly.

## Update 2026-12-02 (owner switched this issue to level full with submit)

- Step 1 is already done in this worktree. The plan is `.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-051444/TASK-WF-implementIssue99-20261202-051444.md` (0 blocking findings; the review was a partial Tier 1 pass). Do not run step 1 again and do not build a second plan.
- The owner approved the plan in chat on 2026-12-02 ("998 switch to full + submit").
- Start at step 2: `/sc:implement .dev/tasks/to-do/TASK-WF-implementIssue99-20261202-051444/TASK-WF-implementIssue99-20261202-051444.md`. After implementation and the scope check (only docs/reference/review-panel-callers.md plus .dev files; no .claude/ mirror staged), push with `/sc:pr-submit --monitor 3`.
