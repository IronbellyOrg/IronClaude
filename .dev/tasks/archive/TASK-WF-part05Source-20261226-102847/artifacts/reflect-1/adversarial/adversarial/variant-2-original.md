persona: qa
model_class: haiku
model: claude-haiku-5-5
model_observed: gpt-6.1-sol

# Plan review card

mode: pre
tier: 2
reviewer: 2
persona: qa, coverage and acceptance checks
verdict: FAIL
self_reported_confidence: 0.95

## In plain words

Background: This review checks whether the plan delivers the source requirements and whether its completion checks work.
What each answer does: No answer needed.
Risks: One completion check rejects a test the same task requires. Two further gaps weaken the recorded verification.

| Status | Result |
|---|---|
| DONE | Read the complete brief, source, plan, coverage matrix, and relevant implementation and test files. |
| NEXT | Correct the conflicting search check and address the two verification gaps before execution. |

## Evidence and consequences

### Blocking (Decision): The removed-function check rejects the required test (F1)

The key-handling task requires a regression test that checks that the module no longer has the attribute named `prompt_for_api_key`, the old key-prompting function. Its acceptance criterion also requires a recursive text search for that name across both source and tests to print nothing.

A direct absence assertion necessarily contains the searched name. The search therefore rejects a correct regression test, even after the implementation and its old callers have been removed. Narrow the search to function definitions and calls in product code, while allowing the test to name the removed attribute.

Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md:137` and `:166`.

### Medium: The broader acceptance run has no task-owned result check (F2)

The source requires the folder-wide selection of MCP, gateway, and codegraph tests to pass. The plan sends that command to the coordinator, but no task requires examining its returned result or saving its passing evidence. The final task-owned passing record instead covers six named files.

The command is present, so this is not a missing execution instruction. The gap is completion ownership: the task records can be complete without establishing whether that separately returned acceptance result passed. Give an existing task responsibility for checking and recording it.

Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/source.md:128`; `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md:28` and `:182`.

### Medium: The coverage extraction omits two explicit requirements (F3)

The source explicitly requires using the existing user-entry reader for gateway matching and placing all the listed new tests in the new honest-results test file. Neither obligation has its own coverage row. The gateway-matching row quotes only the address-and-transport condition, while the test rows quote individual assertions without their required file location.

The plan does deliver both obligations. This is a coverage-record defect, not missing implementation work: the reported coverage does not account for every requirement-bearing span. Add the omitted obligations and map them to the existing tasks.

Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/source.md:38` and `:137`; `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/artifacts/reflect-1/artifacts/inferred-requirements.md:13` and `:53-70`.

## Checks completed and limits

All 18 source-listed tests have corresponding task instructions. I also checked the proof-failure branch, gateway failure handling, exact-name lookup, process-start errors, existing dry-run assertions, deliberate test changes, guide scope, and changelog conditions.

No commands or tests were run, and no files were changed. An initial lookup for the coverage file at the package-level artifacts directory failed; the subsequent file search located and resolved it under the review’s nested artifacts directory. Runtime behaviour remains unverified.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Blocking (Decision): Task 5's recursive name search rejects the direct absence assertion its required regression test needs, so a correct implementation cannot satisfy the check without disguising the test's attribute name.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md","line_start":137,"line_end":137},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md","line_start":166,"line_end":166}]}
{"id":"F2","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: The folder-wide acceptance run is delegated, but no task checks or records its returned passing result; the final passing record covers only six files.","refs":["INF-047"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/source.md","line_start":128,"line_end":128},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md","line_start":28,"line_end":28},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md","line_start":179,"line_end":182}]}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: Coverage extraction omits the required existing user-entry reader and the required new-file location for all listed tests. The plan delivers both, but the coverage record does not account for these explicit obligations.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/source.md","line_start":38,"line_end":38},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/source.md","line_start":137,"line_end":137},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/artifacts/reflect-1/artifacts/inferred-requirements.md","line_start":13,"line_end":17},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/artifacts/reflect-1/artifacts/inferred-requirements.md","line_start":53,"line_end":70},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md","line_start":62,"line_end":72},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md","line_start":133,"line_end":142}]}
```

reviewer_model_self_report: claude-fable-5-2
