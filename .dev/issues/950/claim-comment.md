## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** current (see the accuracy-check comment on this issue)

### Summary

Add a Stop hook that applies only to a positively identified, active, dispatched top-level worker. When such a worker tries to end its turn without `worker_done` or a pending `ask`, the hook blocks the stop with a short instruction. It must allow the contract's exceptions, fail open whenever identity or state is uncertain, avoid loops and spam, keep the existing hooks working, and roll out log-only first with a kill switch. How to identify a worker safely is the open question.

- **Effort estimate:** 24 hours
- **Complexity:** complex
- **Type:** feature
- **First next step:** `/sc:brainstorm "A worker-scoped Stop hook that blocks ending a turn without worker_done or ask: how to identify a worker safely, the exceptions, loop and spam control, and rollout (issue 950) @.dev/issues/950/issue-summary.md" --depth deep --research deep --codebase --blind --handoff design`

### Files

- Summary: `.dev/issues/950/issue-summary.md`
- Next steps: `.dev/issues/950/next-steps.md`
- Analysis: `.dev/issues/950/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
