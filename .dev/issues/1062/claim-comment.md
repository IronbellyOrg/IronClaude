## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

The watcher should make its own operation id for the first launch, save it with the `pending` entry and send it as `--retry-launch <id>`, so a launch lost at the 120-second limit can be replayed instead of staying manual. The issue is not a code request yet: it first needs a recorded live test on a separately approved disposable issue (one session on first launch, one session after a forced kill and replay, refusal of a changed replay) and then the owner's build-or-drop decision. The next steps therefore stop at a design that covers the live-test procedure and the build design.

- **Effort estimate:** 5 hours
- **Complexity:** medium
- **Type:** feature
- **First next step:** `/sc:brainstorm "Issue watcher: watcher-made operation id on the first launch so a timeout is recoverable @.dev/issues/1062/issue-summary.md" --blind`

### Files

- Summary: `.dev/issues/1062/issue-summary.md`
- Next steps: `.dev/issues/1062/next-steps.md`
- Analysis: `.dev/issues/1062/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
