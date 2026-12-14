# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

- Fetched integration lacks the handoff implementation and PR #968 is open; the pass inspects its head instead (git fetch origin; git show origin/integration:src/superclaude/cli/issue_pipeline/handoff.py; gh pr view 968 --repo IronbellyOrg/IronClaude).
- Failed worktree handoffs can be settled separately; ready handoffs cannot (commit 4dcecd0ad, src/superclaude/skills/sc-issue-protocol/refs/claim.md:137; src/superclaude/cli/issue_pipeline/handoff.py:484).
- Handoff creation blocks an earlier unsettled record; the CLI provides create, show and mark (commit 4dcecd0ad, src/superclaude/cli/issue_pipeline/handoff.py:413; src/superclaude/cli/issue_pipeline/cli.py:166).
- H1-H6 include eligibility, agent counting and reservation; the issue-and-stage adoption key is a separate limitation (commit 4dcecd0ad, src/superclaude/core/WORKER-CONTRACT.md:320-326).
- Proposed handoff tests include unit, CLI, concurrency and crash coverage (git ls-tree -r --name-only 4dcecd0ad tests/issue_pipeline).
- The related per-attempt follow-up's issue number could not be established (scout.md; gh issue list searches).
- Medium priority and severity reflect degraded behavior with a manual launch workaround that does not settle the handoff (refs/create.md:79; commit 4dcecd0ad, claim.md:161).
- Reproduction and reviewer check use a manual worktree or full claim followed by another claim (commit 4dcecd0ad, claim.md:127-139,161).
- Test proposals cover existing records, CLI behavior, concurrency, crashes and uncertain starts (commit 4dcecd0ad, tests/issue_pipeline; WORKER-CONTRACT.md:323-329).
- Workflow and regression commands follow the supplied job instructions.
- Codegraph lookup tools and Auggie were unavailable; the fresh CLI status was checked and Git revision inspection used instead (codegraph status; git show).
- Assumption: The chosen policy must safely handle handoffs already left open, not only prevent new ones.
- Assumption: A disposable issue and an Orca setup are available for the live reviewer check; preserve the existing safety refusal when the earlier start cannot be established.

## Contradictions

- None
