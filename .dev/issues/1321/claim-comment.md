## Claimed by @clayphi

- **ClickUp:** skipped (no_workspace)
- **Accuracy check:** current (see the accuracy-check comment on this issue)

### Summary

Add `/sc:release-prep [X.Y.Z] [--pr <n>]`, a command, a one-file skill (`sc-release-prep-protocol`) and one read-only script (`scripts/release_prep.py`) that run the prep phase of a release in a fixed order, check early, and stop at the owner's hand merge. The brainstorm and the design for it are already done and owner-approved (`.dev/designs/20261211-release-packaging/`), so the next step is the plan, not another design round.

- **Effort estimate:** 6.74 hours
- **Complexity:** complex
- **Type:** feature
- **First next step:** `/sc:workflow @.dev/designs/20261211-release-packaging/design.md --depth standard --handoff none`

### Files

- Summary: `.dev/issues/1321/issue-summary.md`
- Next steps: `.dev/issues/1321/next-steps.md`
- Analysis: `.dev/issues/1321/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

Route floor: violated on purpose (owner order: the brainstorm and the design are already done, so `next-steps.md` lists neither); next-steps.md sha256 cc167fe34c957983. Only the model-run check ran: no hook checks this file later.

<!-- sc:issue:claim -->
