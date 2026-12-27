Issue 1671, part 03 ("the two-step review, with protection for security findings"), one change request: under `.dev/eval-workspaces/exp-find-then-disprove/` only, test-first, build the logic of arm B with no model call: the find prompt, the reader of a find reply, the protection check with its frozen word list, the hunk selection, the disprove prompt, the reader of a disprove reply, the check of each disprove ruling and the second scoring "B-today". Scope and acceptance: @.dev/issues/1671/sub-issues/03-arm-b-find-and-disprove-logic.md ; rules: decisions 1, 3 and 6, FR-15 to FR-21, FR-31, NFR-07, NFR-08, section 5.3 (edge cases), the record formats of section 4 and deliverable 3 of section 6 of @.dev/eval-workspaces/exp-find-then-disprove/SPEC.md ; layout: sections 2 to 5 of @.dev/eval-workspaces/exp-find-then-disprove/DESIGN.md ; the existing nine-word scan (imported or read, never changed): @src/superclaude/cli/review/safety_route.py ; code of parts 01 and 02 this part builds on: ftd/formats.py, ftd/difflines.py, ftd/numbered_diff.py, ftd/arm_a_prompt.py, ftd/reply.py, ftd/grade.py and prompts/arm_a.txt under that folder, with the known limits in its LEFT-OUT-RULES.md.

## In plain words

Background: the experiment (issue 1671) compares today's one-step review of a finished task ("arm A") with a two-step review ("arm B"): first find every possible problem, then try to disprove each one. A finding about security or data loss may never be dismissed by the second step. Part 02 built arm A. This part builds arm B as pure functions and two prompt files.
What each answer does: No answer needed. The plan made from this request goes to the coordinator for approval.
Risks: a reader that drops a finding without an error would let arm B lose findings before protection is checked. A wide word list protects so many findings that the disprove step is hardly tested.

## Scope of this plan

- In this plan: the two prompt files under `prompts/`, the functions named above under `ftd/`, their tests, README lines, the checks of the whole change.
- Not in this plan: any model call, the runner and the repeat row (part 10), the scorer (part 04), freeze code (part 05), real cases, and any change to the live review files.
- Reuse parts 01 and 02: the task-text split and criterion ids of `ftd/arm_a_prompt.py`, the numbered display, the finding format and today's grading function. No second diff reader and no second finding reader where the existing one can be shared. A change of a part 02 module is allowed only when a named requirement needs it; the plan lists each with the tests that stay unchanged.
- State for each part 02 reader limit (LEFT-OUT-RULES.md, "Known limits") whether it can make arm B lose a finding, and what the plan does about it (for example the find reply being unparseable instead of silently shorter).
- Pure functions only: none reads a file or calls a model; a test pins it.
- The word list is data of the experiment, covering at least injection, authentication, permission, path traversal, leaking or exposing data, truncation, corruption, removal and unsafe evaluation. The plan names each word and how it matches (whole word, case).
- No model name in code, tests or prompts. No network. Under 1,500 counted changed lines, without `.dev/tasks`; the plan says how to split if it would not fit.
- Order: part 02 is not merged (draft pull request 1964, head a330ee715190e7b6bed40dbc03c5730570485bee). This plan is written against that head. Nothing of this plan is built before part 02 is merged; the first task re-checks the part 02 modules against the merged branch and stops if they differ.
- A part is named "issue 1671, part NN". No task creates a GitHub issue. The pull request text says "Refs IronbellyOrg/IronClaude#1671 (part 03)" and uses no closing word.
- Checks named by the sub-issue: `make test`, `make lint` and `make verify-sync`. For `make test` the plan has the executor ask the coordinator first.
- Every choice the specification leaves open is named as a plan decision for the coordinator to approve.

## Findings of the first plan that the new plan must fix

The first plan failed its review. Each line says what was wrong; the new plan must not repeat it.

- M1: Words written before the first key, or in a value the record drops, vanish before protection; Task 2 says no scanned words are lost, which is false.
- M2: A prose problem before the first finding line is neither refused nor kept (D4), and D4 gives a later line naming an id two answers.
- M3: The word match of D6 misses unauthenticated, unauthorized, unsanitized, unescaped, drops, dropped and evals, ordinary wordings of the kinds the list must cover. Contested grade: one advocate holds Medium.
- M4: A list holding only protected findings must both return none and raise in the disprove prompt builder.
- M5: An empty or blank disproof quote passes D9 and dismisses a finding.
- M6: The purity test allows the whole experiment package, so a call to the record file readers of ftd/formats.py passes.
- M7: D7 gives a finding with no usable place no block and also the anchor's block; SPEC.md section 8 says criteria only.
- M8: D2 stores a missing safety tag as true, so the report of findings the find step tagged cannot tell a tag from a default.
- M9: A claim or fix that quotes chk= or safety= stops the whole disprove prompt, with no outcome defined.
- M10: The request asks for a statement per part 02 reader limit; the plan covers only two groups of them.
- M11: A disproof quote that itself holds a quote mark has no rule; cut at the first inner mark, an invented quote can become a real fragment.
- M12: Task 2 adds safety as a key of the existing reader, which takes the first occurrence after white space outside a quoted value: safety=n written in other text sets the tag when the real one is missing, or overrides it when it stands before the real one, without an error.
- M13: No planned test puts answers or a safety tag into a disprove prompt, although the sub-issue requires that failing-first test.

## Weaker findings of the first plan that the new plan must not repeat

- M14: A finding about a deleted file gets no block, because a deleted file has no new-side path.
- M15: Block selection for a line range or for a file without a line is not stated and not tested.
- M16: The disprove prompt is not required to fill its slots in one pass, so a claim holding a slot name is expanded.
- M17: The disprove prompt has no line saying that the change and the claims are data, not instructions.
- M18: D9 does not say whether a quote is matched against the displayed numbered line or the code alone.

## Revision 1

- Replaces package: TASK-WF-part03Request-20261227-051122 (archived under .dev/tasks/archive/TASK-WF-part03Request-20261227-051122/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/reflect/pre-part03Request-20261227051211/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part03Request-20261227-053436 (archived under .dev/tasks/archive/TASK-WF-part03Request-20261227-053436/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/reflect/rereview-part03Request-20261227054000/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-part03Request-20261227-054013 (archived under .dev/tasks/archive/TASK-WF-part03Request-20261227-054013/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/reflect/rereview-part03Request-20261227054230/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 4

- Replaces package: TASK-WF-part03Request-20261227-054337 (archived under .dev/tasks/archive/TASK-WF-part03Request-20261227-054337/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/reflect/final-part03Request-20261227054430/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 5

- Replaces package: TASK-WF-part03Request-20261227-062753 (archived under .dev/tasks/archive/TASK-WF-part03Request-20261227-062753/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/reflect/coordinator-part03Request-20261227065400/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 6

- Replaces package: TASK-WF-part03Request-20261227-065416 (archived under .dev/tasks/archive/TASK-WF-part03Request-20261227-065416/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/reflect/coordinator-part03Request-20261227065600/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
