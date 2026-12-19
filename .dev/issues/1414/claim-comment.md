## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** current (see the accuracy-check comment on this issue)

### Summary

Make the `/sc:workflow` plan-repair script `remediate.py` enforce the stop when the same blocking finding comes back, instead of leaving it to a written rule. Per the owner's answers, the re-reviewer writes a `repeat_of` link for each open or regressed blocker (D1-a), the script checks those links, and `route` answers `escalate` when the same blocker is open or regressed in two reviews in a row (D2-a). The plan must also settle how `repeat_of` relates to the existing findings-v1 prior lines in `src/superclaude/rules/prompts/document_review_loop_prompts.md`.

- **Effort estimate:** 6 hours
- **Complexity:** medium
- **Type:** feature
- **First next step:** `/sc:brainstorm "<the topic in next-steps.md> @.dev/issues/1414/issue-summary.md" --blind --output .dev/brainstorms/issue-1414-same-blocker/`

### Files

- Summary: `.dev/issues/1414/issue-summary.md`
- Next steps: `.dev/issues/1414/next-steps.md`
- Analysis: `.dev/issues/1414/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
