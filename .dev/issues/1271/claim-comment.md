## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

The issue asks for a free test, `tests/lifecycle/test_launch_paths.py`, and a document, `docs/developer-guide/lifecycle-matrix.md`, that run the shipped ask-relay automation's real precheck and prompt command in fresh processes across seven lifecycle rows, plus an eval report and one read-only check against the real host. Its central premise is out of date: pull request 1274 fixed issue 1263, so the zero-Run and several-Run rows pass today and need no expected-failure marks. The plan has to be re-decided around that, and the real-host check must be limited to read-only lookups because `asks relay --check` writes reports and ledgers.

- **Effort estimate:** 15 hours
- **Complexity:** medium
- **Type:** feature
- **First next step:** `/sc:brainstorm "Lifecycle-matrix test for the shipped ask-relay automation @.dev/issues/1271/issue-summary.md" --blind`

### Files

- Summary: `.dev/issues/1271/issue-summary.md`
- Next steps: `.dev/issues/1271/next-steps.md`
- Analysis: `.dev/issues/1271/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
