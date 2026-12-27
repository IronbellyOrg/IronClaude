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
