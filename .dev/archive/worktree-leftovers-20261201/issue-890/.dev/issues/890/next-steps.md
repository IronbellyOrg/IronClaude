/model claude-gw-tier1b

(Use claude-gw-tier2 when claude-gw-tier1b is not in your /model list.)

# Next steps for #890

Plan boundary: after step 1
Stage: debug
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:troubleshoot @.dev/issues/890/issue-summary.md --fix`
   - Input: `@.dev/issues/890/issue-summary.md` (also read `@.dev/issues/890/accuracy-check.md` and `@.dev/issues/890/analysis/analyze-tasklist-review-panel.md`).
   - Scope: correct the blocking-recall numerator in `20261116-severity-test/analyze_s.py` and the same error in `20261116-levers-report/joint_report.py`, with a mixed blocking/non-blocking regression test (`uv run pytest`).
   - Do NOT rewrite archived figures (`results/metrics.json`, `results/report.md`, `RESULTS.md`, `REPORT.md`) without the owner's go: record the corrected figures and the open approval in `.dev/issues/890/result.md` instead. Do not label the missing stronger-panel inputs permanently lost until a bounded disk and session-log search has been done; document what `run-joint.sh` needs.
2. Last step: write `.dev/issues/890/result.md` (three lines: `outcome`, `artifacts`, `pull_request`).

- Effort estimate: 8 hours
