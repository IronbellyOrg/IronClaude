## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** current (see the accuracy-check comment on this issue)

### Summary

`superclaude asks relay --send` fails with "no single Run to send to" when the session has no bound Orca Run and the sweep reads several Runs; the recurring automation `ironclaude-ask-net` starts a fresh session every time and passes no `--run`. The fix is a read-only project-Run lookup in the relay (explicit `--run`, then the bound Run, then the one Run whose objective starts with `COORD-<RepoName>`), plus the same rule in the coordinator's Run rule in `WORKER-CONTRACT.md`.

- **Effort estimate:** 5.08 hours
- **Complexity:** complex
- **Type:** bug
- **First next step:** `/sc:workflow .dev/issues/1263/issue-summary.md --depth standard --handoff none`

### Files

- Summary: `.dev/issues/1263/issue-summary.md`
- Next steps: `.dev/issues/1263/next-steps.md`
- Analysis: none (the accuracy check found the issue current)

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
