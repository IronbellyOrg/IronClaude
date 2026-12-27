# Additions ordered by the coordinator at plan approval

Source: coordinator message msg_61725f6b9f6b, 2026-12-26 22:19 UTC, approval line
`approved ap-1779-plan-a4598bce92b0 plan-sha256=a4598bce92b06991ee71aacedc9a8a6666137e40ec74e8409265fb5a356c08b7`.
The plan text is not changed by these additions; they are built with Task 2 and named in the pull request text.

## Addition 1 (review finding F1)

The coordinator's words: "in Task 2, for a repository without a work tree, a core.bare value the typed read rejects and a core.worktree record with no value give "not checked" (reason as in the work tree bullet) before the answer "not a repository". Failing-first test case for each, tried with real git first. This makes the call refuse more, never less. If it does not fit as a small change of the order of checks, stop and report to me; do not leave it silently."

Reason given: the owner's words "A3 - accept costs" (2026-12-26 22:03 UTC) named the cost for settings the call does not read, and this one the call reads.

## Addition 2 (review finding F3)

Two more cases in `test_guarded_call_names_what_it_does_not_check`: `extensions.objectFormat` with no value and `extensions.refStorage` with no value.

## Also ruled

- F2: the accepted cost is the one exception to the plan's limit line; any other case of refusing less is reported.
- The checksum difference of the last repair round (the automatic decision ledger) is accepted.
- Retry advisers of the build step run on the sonnet alias (owner, 2026-12-26: "A6 -recomment sonnet").
- Ask the coordinator before a full test run; report before the commit.
