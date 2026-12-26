## Advocate: Variant 2 (current model:qa)

### Position Summary

Variant 2 found the one defect that is certain to happen if the plan is followed as written: two statements the coordinator requires in the pull request text are assigned to nobody. Variant 1 found more, and its findings are true on disk, but its one blocker depends on a wording choice the implementer may or may not make. The merged verdict should keep the findings of both cards. Variant 2's finding is the stronger candidate for the blocking grade; Variant 1's first finding fits medium better.

### Steelman: Variant 1

Variant 1 is the more thorough card, and its mechanics check out. The audit in `tests/skills/test_worker_contract.py:3282-3285` matches any line holding `gh pr`, and `:3339-3346` fails for every (file, verb, whole line) not listed in the table. The pull request skill already holds 7 `gh pr view` lines, so an implementer told to read "the PR's head branch" (plan line 144) will very likely copy that style. Task 6's test list (plan line 150) does not run that test; Task 7's does (line 171). Its second finding is also true: `release.sh:553,560` sets the source branch to the staging or release branch and `:648-649` prints a `/sc:pr-submit --head` command for it, so the new warning would fire falsely. Findings 4 and 5 are true (`WORKER-CONTRACT.md` section runs 311 to 321; `release-procedure.md:255` is inside a command block). It also reports measured values and says what it did not check. That is better review practice than Variant 2 shows.

### Key Strengths Claimed

1. The finding is true on disk and unconditional. `decisions.md:17` says "the pull request text says that nothing in this repository creates such a branch today"; `decisions.md:18` says "name it in the pull request text as a file outside the issue's list". Plan line 29 restates both decisions but drops both pull request clauses. Plan line 30 says only "Follow-ups are written into the pull request text by the session that submits". `source.md:105` makes the decisions binding.
2. No later step catches it. The submit steps in `.dev/issues/1418/launch-prompt.md:23-31` name the issue line and the regression gate, and never mention `decisions.md` or either statement. A search of `launch-prompt.md`, `next-steps.md` and `issue-summary.md` for `auto/upstream` and "outside the issue" found nothing.
3. It matches the blocking rule directly: "a required thing is missing". No acceptance check in any of the nine tasks would notice the omission.
4. The fix is one sentence in the Constraints, so keeping it costs nothing.

### Weaknesses in Variant 1

1. Finding 1 is over-graded. The card itself says "It happens only if the implementer writes the command". An acceptance check that can pass is not "cannot pass". If it does fail, it fails loudly in Task 7, and adding a table row weakens no assertion. That is medium.
2. It says it checked the plan against "the coordinator's decisions" yet missed the two statements at `decisions.md:17-18`. This is a coverage gap in the very area it claims.
3. Finding 6 concerns a file the issue does not list (the card says so), so it is a note at most. Findings 3 and 6 were not rechecked by me.

### Concessions

- Variant 2's grade contradicts itself: the table says category "Drift" and severity "MEDIUM", the text and block say blocking. That is a real defect of the card.
- Variant 2 missed Variant 1's findings 1 and 2, both true. For a qa persona, missing the audit-test risk is a clear coverage failure.
- "Addressed in substance" for all 19 rows is asserted with no measured value.
- The coverage-table remark (U-009) is about the review brief, not the plan. It is not a plan defect.
- Speculation: the submitting session is the same session that received the decisions, so it may remember them. If the judges weigh that, medium is defensible for U-007.

### Shared assumptions

A-001: QUALIFY - The assumption is framed too generously. Even a session that reads the Constraints does not get the two statements, because plan line 29 summarizes the decisions without them. Delivery depends on someone re-opening `decisions.md`, and no task or submit step requires that. So Variant 2's finding does not need "the Constraints are not read"; it holds either way. What stays unproven is whether the session recalls the decisions from its own context.

### Per-point positions

| Point | Superior | One-line reason |
|---|---|---|
| S-001 | equal | Presentation only; both are readable. |
| S-002 | variant-1 | States what was not checked. |
| S-003 | variant-1 | Six true findings against one; finer grain helps the merge. |
| C-001 | variant-2 | Its blocker is unconditional; Variant 1's depends on implementer wording. |
| C-002 | variant-1 | Variant 2 says MEDIUM and blocking for the same finding. |
| C-003 | variant-1 | Gives measured values (498 words, 19 bytes). |
| X-001 | equal | Each missed the other's finding; the merged set needs both. |
| A-001 | variant-2 | Plan line 29 omits the statements, so reading Constraints does not deliver them. |
| U-001 | keep, medium | True mechanism, but the check can pass; fails loudly and is cheap to repair. |
| U-002 | keep, medium | True (`release.sh:648-649`); a false warning, run continues. |
| U-003 | keep, minor | Wording only; not rechecked. |
| U-004 | keep, minor | True; wrong line range on a true statement. |
| U-005 | keep, minor | True; placement hint. |
| U-006 | keep, minor | Outside the issue's file list; not rechecked. |
| U-007 | keep, blocking | Required statements missing, no check or submit step catches it; medium is the fallback. |
| U-008 | keep | Useful confirmations, not findings. |
| U-009 | drop | About the review brief, not the plan; already part of U-007. |
