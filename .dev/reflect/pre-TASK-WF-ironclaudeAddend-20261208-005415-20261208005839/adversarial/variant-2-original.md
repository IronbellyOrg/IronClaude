# Reviewer 2 card (qa, reflect-reviewer, model class haiku: claude-gw-tier2), saved verbatim by the main session

Received as four messages (1/4 to 4/4) on 2026-12-08; plan line numbers refer to the plan as it stood during this review. The reviewer ran no commands; its predicted test failures follow from the plan text and the existing test logic.

# Reflect Reviewer - Findings

**Persona:** QA, focused on requirement coverage, checkable acceptance criteria, and tests that reject incorrect wording.

| # | Grade | Location (file:line) | Finding | Evidence | Affected action |
|---|---|---|---|---|---|
| 1 | Blocking (Decision) | .dev/tasks/to-do/TASK-WF-ironclaudeAddend-20261208-005415/TASK-WF-ironclaudeAddend-20261208-005415.md:82 | Task 4 cannot pass its stated test under its "change nothing else" restriction. The required new sentence starts with "The same Ruling recorded", which already matches an existing allow-list entry. Adding an identical prefix violates uniqueness; adding a longer, distinct prefix makes the new sentence match two entries while the existing broad entry matches two sentences. The existing entry must be narrowed, but the task forbids that edit. | tests/skills/test_implement_severity_static.py:326 contains the existing `The same Ruling reco` entry. Lines 429-431 require unique entries; lines 441-448 require exactly one entry per matching line and exactly one hit per entry. | Completing Task 4 and passing its acceptance check T4.AC3. |
| 2 | Blocking (Decision) | plan:115 | The planned relay scan rejects text that Task 4 explicitly requires. Task 7 exempts the clause-(c) definition but requires a negator on every other line naming a coordinator's reply or relay. Task 4's required sentence, "The same Ruling recorded from a coordinator's relay of the person's own confirmation...", is not the definition and contains no negator. The scan needs to distinguish valid scoped relay restatements and examples from invalid relays, rather than exempt only the definition. | tests/skills/test_confirmation_channels.py:47 matches `coordinator's relay`; line 48 lists the negators; lines 173-179 scan the contract, QA reference, and ledger. The conflicting sentence is prescribed at plan:82. | Passing Task 7's acceptance check T7.AC1 and the targeted validation in Task 9. |
| 3 | Blocking (Missing) | plan:19 | The plan mentions an independent final review but does not carry forward the complete required review contract: independent per-task reviews by fresh read-only reviewers, followed by a final review covering both the merge commit and the follow-up together. No task or acceptance criterion establishes those requirements. A review limited to the addendum's tasks would not satisfy the required combined review. | source.md:30 explicitly requires both review levels and the combined scope. The plan's constraints and Tasks 1-9 contain no equivalent instruction or acceptance check. | Accepting per-task completion and authorizing the follow-up commit after the required combined final review. |
| 4 | Blocking (Decision) | plan:138 | The final-state recording order dirties the directory it must report as fully staged. Task 9 says to stage after the last edit, then create or update the final-state log inside the task package, including a status check that must show no untracked or unstaged task files. That log write itself creates an untracked or unstaged task file. The plan needs an explicit finalization sequence that includes the completed log in staging and checks status without modifying it again. | The stage-then-record sequence is at plan:138, while plan:143 requires the recorded status to show no untracked or unstaged entry under the task directory. | Producing truthful final-state evidence and satisfying T9.AC3. |
| 5 | Note | artifacts/coverage-matrix.md:14 | The matrix samples requirements rather than representing every requirement-bearing span. Its QA-reference row omits relay provenance and the single-line constraint; its routing-guide row omits checking other relay mentions; its test row omits preservation of unchanged checks and equivalent replacement of intentionally changed pins. These instructions are present in the plan, so this is a traceability gap, not missing implementation scope. | Required spans appear at source.md:17, :19 and :21. The corresponding matrix excerpts are at lines 14, 16 and 18 of the matrix. Plan lines 70-71, 93 and 115-120 cover them. | Interpreting the coverage score as a complete requirement inventory. No execution gate should fail solely for this note. |

## Coverage

"Covered" means the requirement is represented in the plan; it does not override the conflicting checks identified above.

- INF-001: Covered. Plan line 19 requires a separate follow-up commit and preserves the merge commit.
- INF-002: Covered. Plan lines 21, 32 and 40 define the scoped, quoted relay.
- INF-003: Covered. Plan lines 21, 34 and 41 preserve the exclusions.
- INF-004: Covered. Plan line 36 retains recording and adds relay provenance.
- INF-005: Covered. Plan lines 31 and 43 distinguish a coordinator's own reply from the person's relayed confirmation.
- INF-006: Covered. Plan lines 53 and 57 preserve the own-ask steps, standing-order reconciliation, approval exclusion, and single worker-plan-approval line.
- INF-007: Covered. Plan lines 54 and 58 extend the documented code follow-up without authorizing code changes.
- INF-008: Covered. Plan lines 67-76 preserve eligibility, timing, commit-boundary disclosure, exclusions, provenance, and mirror equality.
- INF-009: Covered in wording and examples at plan lines 82-87, but the prescribed allow-list edit is incompatible with the required test pass. See finding 1.
- INF-010: Covered. Plan lines 93-97 update the routing-guide restatement and preserve mirror equality. The lexical matcher's "none" is not a semantic omission.
- INF-011: Covered. Plan lines 103-107 name all three architecture restatements and require current definition citations.
- INF-012: Covered. Plan lines 115-120 require the three added checks and mutation evidence. The separate relay scan conflicts with the mandated example text. See finding 2.
- INF-013: Covered. Plan lines 23, 30, 44 and 138 preserve the terminal-ask rule, standing orders, worker fan-out restriction, and decision marker rule.
- INF-014: Covered. Plan lines 138 and 141 require the decisions record and explanation of terminal-ask behavior alongside the relay clause.
- INF-015: Covered. Plan line 19 forbids rewriting the merge and reserves the follow-up commit for the top-level job.
- INF-016: Covered. Plan lines 19, 138 and 143 exclude the executor's outward and shared-tool actions.
- INF-017: Covered. Plan line 23 limits changes to confirmation text and its test pins.
- INF-018: Partial. Plan line 24 covers mirror equality, synchronization, and staging restrictions, but lines 138-143 leave the final evidence file outside the stated completed-staging sequence. See finding 4.
- INF-019: Covered. Plan lines 138 and 142 require the targeted checks, lint, full suite, saved logs, and real exit statuses. The lexical matcher's "none" is not a semantic omission.
- INF-020: Partial. Plan line 19 names an independent final review, but independent per-task reviews, fresh read-only reviewers, and the combined merge-plus-follow-up scope are not specified. See finding 3.

The repository search found no additional current statement of the two-channel confirmation rule outside the files named by the plan. Other channel references concerned GitHub approval channels, not this confirmation rule. The reviewer also checked the source/plugin text locations, existing test pins, terminal-ask rules, and the unchanged approval and settlement safeguards.

## Verdict

FAIL

## Self-reported confidence

0.92

reviewer_model_self_report: claude-gw-tier2[1m]

No commands or tests were run, and no files were changed. The predicted test failures follow from the required plan text and the existing test logic, not an observed test run.
