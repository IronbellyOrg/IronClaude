## Claimed by @ironbelly

- **ClickUp:** skipped (no ClickUp credentials set)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

Step 5 of 14 of the Review Panel programme under #992: put one shared finding model in code, as the owner chose in card D1 (D1-a). A digest field and a status map in `ledger.py` let a stoprule report round-trip into `review-ledger/1` with a named refusal when it cannot; the citation check moves out of `verify_cmd._check` into one shared function; one grading statement places each of the four rule differences between the v1 and v2 finding formats, with a test for each. Reflect code and its contract stay untouched. The accuracy check found the issue out of date: RP-4's plan (pull request #1067, still open) now names the fixture and narrows the rules, adds tests and one test edit the body does not list, stoprule is committed (#1035), and the rule that a step waits for the one before it to close was lifted by the owner.

- **Effort estimate:** 24 hours
- **Complexity:** complex
- **Type:** feature
- **First next step:** `/sc:workflow "Implement issue 1002 (RP-5, one shared finding model in code) as scoped in @.dev/issues/1002/issue-summary.md ..." --depth standard --handoff none`

### Files

- Summary: `.dev/issues/1002/issue-summary.md`
- Next steps: `.dev/issues/1002/next-steps.md`
- Analysis: `.dev/issues/1002/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
