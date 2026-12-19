## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** current (see the accuracy-check comment on this issue)

### Summary

Add a `superclaude contract keep` command that the coordinator runs at admit to copy each worker's `return-contract.yaml` (with a receipt) into `.dev/run-contracts/<dispatch id>/` in the Coordinator checkout, a `--check` gate that must pass before the worktree is removed, and a read-only sweep fallback that reads the kept copy after strict trust checks, so a removed worktree no longer leaves its row unfinished.

- **Effort estimate:** 20 hours
- **Complexity:** complex
- **Type:** feature
- **First next step:** `/sc:workflow @.dev/issues/954/issue-summary.md --depth standard --handoff none`

### Files

- Summary: `.dev/issues/954/issue-summary.md`
- Next steps: `.dev/issues/954/next-steps.md`
- Analysis: `.dev/issues/954/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
