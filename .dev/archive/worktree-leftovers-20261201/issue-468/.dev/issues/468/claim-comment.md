## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

Routine orchestration check notifications should drop to at most half their current frequency, with heartbeat-only and repeated deliveries coalesced without losing acknowledgments. An outstanding-decision ledger should show only unanswered user questions, and routine checks should stop printing DONE/NEXT tables and empty-decision notices. The notification producer is not yet identified; the only in-repo cadence control is the worker contract.

- **Effort estimate:** 24 hours
- **Complexity:** complex
- **Type:** bug
- **First next step:** `/sc:troubleshoot "Routine orchestration check notifications are too frequent and noisy: heartbeat-only deliveries are not coalesced and no outstanding-decision ledger exists" --fix --context .dev/issues/468/issue-summary.md --scope src/superclaude/core/WORKER-CONTRACT.md`

### Files

- Summary: `.dev/issues/468/issue-summary.md`
- Next steps: `.dev/issues/468/next-steps.md`
- Analysis: `.dev/issues/468/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
