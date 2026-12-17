## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** current (see the accuracy-check comment on this issue)

### Summary

The Sweep Engine build (issue 1210, PR 1325) left seven small defects, (a) to (g), in the asks relay, the Orca probe, the precheck timing, the paid-harness enumerator and the run ledger, plus two rules (D1, D2) that wait for the owner's answer. Each item needs a fix with a test that fails before the fix, or a written reason for closing it. By the owner's order of 2026-12-12 this issue is built after issue 1330 (run engine modules from a trusted working directory) has merged; its plan is written only then.

- **Effort estimate:** 5.08 hours
- **Complexity:** complex
- **Type:** bug
- **First next step:** `/sc:workflow .dev/issues/1324/issue-summary.md --depth standard --handoff none`

### Files

- Summary: `.dev/issues/1324/issue-summary.md`
- Next steps: `.dev/issues/1324/next-steps.md`
- Analysis: `.dev/issues/1324/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
