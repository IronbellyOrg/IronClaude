# Evidence Validation Report

Persisted by the orchestrator from the evidence-validator agent's returned result (condensed; counts, drops and corrections are as returned).

**Report under validation**: .dev/troubleshoot/bug-worker-sessions-pushed-plan-packages-20261203140000/REPORT.md (first draft, before the corrections below)
**Total citations**: 34 | **Verified**: 31 | **Corrected**: 2 | **Dropped**: 1 | **Passed through (command, no re-execution)**: 2 groups
**Suggested report status**: partial

## Corrected citations

| # | Location | Problem | Action taken |
|---|---|---|---|
| 1 | `templates/launch-prompt.md:45-52` | The submit block runs 45-53; `/sc:pr-submit --monitor 3` is line 53 | Cite changed to `:45-53` in REPORT.md |
| 2 | issue-706 `...120201` counts "9 blocking, 11 medium, 6 note" | That contract holds only `superseded_by`; the counts are in `finding_counts` of the 123603 contract | Attribution fixed in REPORT.md |

## Dropped citations

| # | Location | Reason | Action taken |
|---|---|---|---|
| 1 | `templates/launch-prompt.md:65` for "locator skips FAIL packages" | Line 65 only says "runs the tasklist locator it describes" | Replaced by `src/superclaude/skills/sc-issue-protocol/refs/claim.md:117`, which the orchestrator re-read: "Ignore a package whose `return-contract.yaml` says `status: failed` or `review_verdict: FAIL`" |

## Passed through (not re-executed)

- `gh pr view` data of PRs 1129, 1132, 1137: bodies, commit times, merge times, the "forced surgical route" quote. The blocker counts and FAIL states agree with the contracts; the times and text could not be checked by the validator.
- The launch guard refusal text seen in this session (chat output, not a file).

## Structural assertions

A1 and A3 ran on their independent clauses and did not fire. A2, A5, A7, A8, A9, A10 skipped (inputs absent). A4 and A6 did not fire. No structural FAIL, blocked or partial contribution.

## Notes

- Negative search confirmed: `src/superclaude/skills/sc-pr-submit-protocol/` (23 files), 0 matches for `review_verdict|open_blockers|.dev/tasks|TASK-WF`.
- The draft skips intermediate issue-881 packages 120118 and 132138; not wrong.
- "Reviewed at tier 2" for 123603 is not stated in its contract (reflect/REPORT.md not read); "FAIL contract still live in to-do/ at the 1137 merge" cannot be checked from today's tree (123603 is now archived).
- The hook refuses protected branches (lines 8 and 17); feature-branch pushes are not checked. Ordinary actors exit at line 188.
