## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

On 2026-11-23 the coordinator and a claim agent created three Orca Runs, and a worker's question sat unread for about 10 hours because a session reads only the inbox of the Run it is bound to. The issue asks for the cause, a comparison of one Run per project against many, a written Run rule in the coordinator contract with a test that keeps it, a disposable test of the `run-use` switch, and an owner decision on the three existing Runs.

- **Effort estimate:** 24 hours
- **Complexity:** complex
- **Type:** bug
- **First next step:** `/sc:troubleshoot "Coordinator created several Orca Runs by default, so a worker's question sat unread for hours; find why and set a Run rule" --depth deep --fix --context @.dev/issues/755/issue-summary.md --scope src/superclaude/core/WORKER-CONTRACT.md`

### Files

- Summary: `.dev/issues/755/issue-summary.md`
- Next steps: `.dev/issues/755/next-steps.md`
- Analysis: `.dev/issues/755/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
