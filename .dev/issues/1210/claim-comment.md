## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

Build one engine that owns how often each part runs and the shared central functions (overlap lock, last-run and health stamps, state files with one atomic writer, read budgets and timeouts, the one Orca wake send), and make the current sweep and the ask net two modules of it. Stage 1 is a pure extraction with no behaviour change, proven by every existing test in `tests/sweep/` and `tests/asks/` passing unchanged; the design must also settle how modules read each other's output, the process model, and where configuration and state live. The paused ask-coverage plan (issue 1285) edits the same modules, so Stage 1 should be sequenced with it.

- **Effort estimate:** 6.74 hours
- **Complexity:** complex
- **Type:** feature
- **First next step:** `/sc:brainstorm "Sweep Engine: one engine for run frequency and central functions, with the sweep and the ask net as modules @.dev/issues/1210/issue-summary.md" --depth deep --research deep --codebase --blind`

### Files

- Summary: `.dev/issues/1210/issue-summary.md`
- Next steps: `.dev/issues/1210/next-steps.md`
- Analysis: `.dev/issues/1210/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
