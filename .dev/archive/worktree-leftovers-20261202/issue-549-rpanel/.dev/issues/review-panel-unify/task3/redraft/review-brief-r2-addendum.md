# Addendum for redraft review round 2

Read `review-brief.md` in this folder first; everything there still applies, except that requirement 2 ("change nothing else of substance") now has these owner-given exceptions for #1040 and #1042 only.

On 2026-12-02 the owner sent this in chat (verbatim):

```
1040:
- D1-A
-- Ensure robust testing protocols, evals, multi-model, review panel evals to ensure the best model combinations are picked.  Similar to spec-panel, we can grab a past large and diverse PR and run 20-30 reviews using sonnet and opus in order to discover every flaw, debate their severity 5 times and then plant our own issues of various severity.   Ideally we can select or create 8 PRs, as future sub-issues, for different programming languages or specialties (backend, DB, Frontend, python, node, go, c++, c#)
--- Before baseline as comparison
-- Update specs to enable different review panels depending on scope and complexity of the PR
-- Update specs to ensure that we keep test PRs in storage to use in future evals 

1042: 
- D1-A
- D2-B
```

Extra requirements for this round:

1. #1040 records card D1 as answered `D1-a` with the owner's words and the date, and records every part of the owner's direction above faithfully (nothing dropped, nothing added that the owner did not say unless tagged as an agent inference or put to the owner as an open card with a pick). Check each clause of the owner's text against the draft.
2. Where the owner's text is ambiguous, the draft must not decide it silently; it must be an open card with a recommendation, or listed under "Not verified".
3. #1042 records D1 as `D1-a` and D2 as `D2-b` with the owner's words and the date, and every part of the body that depended on those cards is consistent with the answers (no leftover "per D1" / "the D2 caller" / "open decisions" wording that now misleads).
4. The answered cards keep their original options and agent pick (the record of what was asked).

#1041 and #1043 are unchanged since round 1 apart from the round-1 fixes.

Write the report to `redraft/review-r2.md` with the same headings as round 1 (replace {{ROUND}} with 2).
