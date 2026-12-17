# Code analysis: issue 1147

## Scope and method

Static quality and architecture pass following `/sc:analyze`, with no depth flag. Checked `origin/integration` at `27e91dc2d3e70d3da4e1c62e165f54983313793e`, fetched before inspection. Main target: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`; related targets: claim launch instructions, plan selection, submission instructions and the implementation refusal. No dedicated analysis template exists in the issue-protocol templates directory; this file uses the analysis command's required output sections.

Codegraph: index_state=fresh, checked_at=2026-12-03T13:55:39Z; degraded: graph:unlisted

Graph access was CLI only, version 1.6.2, for the Coordinator worktree. No MCP lookup tools or Auggie tools were available. Inspection used Git revision reads, Grep, Glob and Read. The local checkout differs from integration, so findings below use the fetched revision, not the older local launch template. No tests or live worker replay ran.

## Severity-rated findings

### High: route precedence does not enforce the owner's new limit

In the checked revision, `remediate.py` function `route` honors a forced route first. Without a force, zero blockers returns none; one to three blockers select surgical only when label_high is at most five and medium is at most nine. Other cases select regenerate, but prior regeneration then changes regenerate to escalate. Consequently ten blockers with prior regeneration selects escalate, and eight blockers with forced surgical selects surgical. These are static branch evaluations, not executed test results.

Workflow Wave 4R documents the same once-per-run regeneration limit. Tests in `tests/skills/test_workflow_remediation.py` explicitly expect escalation after prior regeneration and permit forced surgical. Changing the helper alone would leave conflicting instructions and tests.

### High: submission instructions lack a final plan-review check

The submit block of `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` checks existing PRs and regression results, then directs commit, push and PR submission. It contains no final contract check for FAIL or open blockers. A search of `src/superclaude/skills/sc-pr-submit-protocol/` at the same revision found no `review_verdict` or `open_blockers` check. PRs 1129, 1132 and 1137 establish that failed plans reached merged PRs, but this static pass does not establish the exact session path or all runtime gates involved.

### Medium: the issue describes an older full-level plan chain

The fetched launch template has a separate `planfull` block which continues from planning to implementation. `orca_worktree.py` selects that block for stage plan at level full. Current `refs/claim.md` also defines plan then implement for full and full submit; its tasklist locator ignores FAIL packages and stops when none or several remain. Commit `86d3cfa21` changed the launch template. The issue's statement that the plan-stage block always stops at the package is therefore no longer true for full level. It remains true for worktree level. Installed and local older instructions can differ, so troubleshooting must recover the actual rendered incident prompts before attributing the failures to today's chain.

### Existing protection to preserve

`src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` refuses a managed plan with `review_verdict: FAIL` before writes or ledger creation, using `E-MANAGED-REVIEW-FAIL`. This is an implementation boundary, not a general publication gate. Current locator filtering is another useful protection but does not establish a universal commit or push refusal.

## Quality metrics

- Three merged incident PRs checked, all targeting integration.
- Five failed archived incident contracts checked: four in issue-881 and one in issue-706.
- One later successful issue-881 contract checked; its focused review was not a full tier 2 reflect run.
- Automated tests executed: zero.
- Security exposure, data loss and performance regression: not established by this pass.

## Recommendations and improvement roadmap

1. Start the requested `/sc:troubleshoot` investigation. Recover the actual rendered prompts, installed instruction versions and publication sequence for the two workers. Keep the final report and remediation proposal as Markdown for the coordinator to attach to issue 1147.
2. Define the current finished plan explicitly. Check its final review verdict and blocker list, not stale routing counts, and do not reject a passing replacement merely because archived failed predecessors are retained.
3. Place a failed-plan stop before the earliest controlled commit or push, with matching direct PR-submission protection. Preserve the explicit current owner chat-order exception without treating a generic submit flag or a previous merge as consent.
4. Make more than six blockers take regenerate before forced-route and prior-regeneration handling, and align workflow instructions and tests. Troubleshooting must settle bounded retry behavior without publishing a failed plan or silently choosing surgical or escalate above that limit.
5. Add routing boundary tests, rendered full-submit instruction tests and publication preflight tests. Cover stale finding_counts, malformed evidence, FAIL with or without blockers, blockers without FAIL, passing replacements with archived failures, ordinary non-plan PRs and the existing implement refusal. Use mocked publication actions, not real failed-plan PRs.

These are proposed changes, not fixes applied or a completed root-cause diagnosis.
