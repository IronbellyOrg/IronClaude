Sub-issue 1873 (part 1 of 12 of issue 1671): build the record formats, the candidate list, the seeded case draw, the trimming rule and the case checker of the find-then-disprove review experiment, test-first, only under .dev/eval-workspaces/exp-find-then-disprove/; also add the specification there as SPEC.md (a copy of .dev/brainstorms/20261225-134601-exp-find-then-disprove/merged-requirements.md) and the design as DESIGN.md (a copy of .dev/brainstorms/20261225-134601-exp-find-then-disprove/design-spec.md) so later sub-issues can link to tracked files. Scope and acceptance: @.dev/issues/1671/sub-issues/01-formats-draw-checker.md ; rules: sections 3.1 (FR-01 to FR-09, FR-32), 4 and deliverable 1 of @.dev/brainstorms/20261225-134601-exp-find-then-disprove/merged-requirements.md ; layout: sections 2 to 4 of @.dev/brainstorms/20261225-134601-exp-find-then-disprove/design-spec.md . No model call, no network, no change outside that folder and .dev/tasks, under 1,500 changed lines, no model name written into code.

## Scope of this plan

The coordinator ruled (message msg_a933ac4fba58) that sub-issue 1873 is delivered as two change requests. This plan covers the FIRST:

- In this plan: SPEC.md and DESIGN.md; the readers and writers of the five versioned record formats (case list, finding, repeat row, label, check record); the reading of added and shown lines of a saved diff; the case checker for one saved case and for the whole case list, with its command; the failing-first tests of the sub-issue that belong to formats and checker.
- Not in this plan, and left for the second change request with its own plan: the candidate list built from the finished task ledgers, the seeded draw, the trimming rule, and their tests (the two failing-first tests about the draw and about a criterion that cites a file under artifacts/, and the acceptance check that the same seed gives byte-identical output).

## How the 1,500-line limit is counted

The coordinator ruled (message msg_2d2d8b87df47) that the limit counts code, tests, data and documents, and does not count the task records under `.dev/tasks/`. The specification was changed to say so before it is copied (NFR-02, decision 4 and the opening of section 6). The plan must state its measured count under that rule. The two copied documents are 648 lines (481 and 167).

## This plan replaces a plan that failed its review

The first plan (package TASK-WF-subIssue1873Part-20261225-150827) failed review with nine blocking findings. The new plan must meet each of these:

- B1. One named task must require `make test`, `make lint` and `make verify-sync` to be run and shown (sub-issue acceptance check; specification NFR-03). The saved record holds only the command, the exit code and the closing summary lines of each, never a full log. The plan must say what happens when one of them fails in a file this change did not touch.
- B2. The ban on model names applies to code and tests (`ftd/` and `tests/`) only. SPEC.md is a byte copy of a document that names models and must stay a byte copy.
- B3. The scope and size check must be one that can pass in this checkout, which already holds untracked folders outside the allowed paths (`.dev/brainstorms/`, `.dev/decisions/`, `.dev/issues/1671/`, `.dev/reflect/`). It measures the change itself, and the count is taken again from the commit when the change is submitted.
- B4. The checker and its tests use the case layout of the design: `cases/case-list.jsonl`, `cases/pilot/<id>/` and `cases/scored/<id>/`.
- B5. The 130-line limit and the 24 KB limit of a case each have their own refusal code and their own failing-first test.
- B6. The size budget must leave room: with the counting rule above, documents plus code and tests stay under 1,500, and the plan gives the numbers.
- B7. The documented checker command must be run once as documented and its output saved, and the plan must say how the command finds the `ftd` package when started by path. Code and tests still start no process.
- B8. The checker refuses a case whose text matches the existing secret patterns (specification, risk table: "The checker applies the existing secret patterns to every case"). The plan names the one existing pattern set it uses. The test input is built at run time so that no tracked file holds a token-shaped string.
- B9. The stored review outcome is spelled as in the specification and the design: `blocks`, `does not block`, `cannot-verify`.

The new plan must also not repeat these weaker points of the first plan:

- A reader, not only a writer, refuses a record with a missing required field.
- No sentence may say that sub-issue 1874 builds on this plan's diff reader; the design gives that sub-issue its own `ftd/numbered_diff.py`.
- The task that creates `formats.py` must not claim it already provides all five formats when later tasks add four of them.
- The rule on which functions may open files must name the checker functions that read case files.
- The finished-set check needs negative tests for a wrong pilot mix and for a number of scored cases other than 30 (specification FR-01).

Limits found by the review's fault probe that the new plan must respect:

- A planted case with an empty list of accepted places, or an empty wrong-result sentence, must be refused.
- A case list that holds only its header must be refused, not reported as zero cases passing.
- SPEC.md and DESIGN.md are pinned by their sha256 in a test, so that a silent later edit fails.
