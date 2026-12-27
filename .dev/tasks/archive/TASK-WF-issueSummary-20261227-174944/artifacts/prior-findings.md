---
mode: pre
tier: 2
status: partial
---

# Plan review, issue 1778 part 2

## In plain words

Background: two read-only reviewers (haiku as QA, opus as analyzer) checked the part 2 plan against the code.
What each answer does: No answer needed.
Risks: F1 would let an old zone-less approval allow a write to GitHub that is refused today.

Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261227-174326/TASK-WF-issueSummary-20261227-174326.md`. Seven findings in scope, all seven have a task. The QA reviewer found nothing; the analyzer found six.

## Findings

| # | Grade | Label | Task | Evidence | Fix |
|---|---|---|---|---|---|
| F1 | Blocking (Safety): reading a stored zone-less approval time as UTC can pass an approval check that stops the run today | HIGH | 2 | scripts/lib/apply.py `check_approved`, refs/apply.md:7 | `check_approved` refuses a stored zone-less time with `E-ITER-APPROVAL-REFUSED` and writes nothing; the test expects that refusal |
| F2 | Blocking (Decision): a deleted issue answers 410, not 404, so half of C-0730 stays | HIGH | 5 | scripts/lib/gh.py `api_json_optional`, scripts/lib/qareads.py:85 | treat 410 like 404 for this read, add a test, change the criterion to "other than 404 or 410" |
| F3 | Blocking (Missing): REQ-1778004 asks that tests, lint and sync pass and only allowed files changed; the plan only asks to record results | HIGH | 7 | source.md:79 | require every command to pass and record the changed-file check with a reason per file outside the list |
| F4 | Medium: share 0 on a person who is not active, and unknown load or launch, work today and would now be refused, against the constraint that valid team files stay valid | MEDIUM | 3 | scripts/lib/assignment.py:104-121 | limit the share rule to active people and say the unknown load and launch refusals are on purpose |
| F5 | Medium: the plan does not say whether the card field `gate` is checked | MEDIUM | 6 | scripts/lib/cards.py:362-406 | name the fields, include the first word of `gate`, test it |
| F6 | Medium: the exit code 2 and 3 texts and the `E-ITER-GH-READ` text no longer fit | MEDIUM | 1 | scripts/iterplan.py:10-11, data/error-codes.json | update the header, the error entry and its SKILL.md row |

## Outside the plan's scope (not graded)

- `scripts/lib/closeout.py` fills its result block name by name, the same fault as C-0729.
- `scripts/lib/apply.py` `_prereqs` still fails on a missing prerequisite; it fails safely.
- A repository key with no slash rules is accepted by the team file and refused at `pull`.

## Findings block

```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "safety", "anchor": "make `_time` in `apply.py` read a zone-less time as UTC", "refs": ["REQ-1778002"], "claim": "A stored zone-less approval could pass the read-after-approval check and allow a GitHub write."}
{"id": "F2", "severity": "CRITICAL", "blocking": true, "category": "missing-requirement", "anchor": "A failed read other than 404 still raises `E-ITER-GH-READ`.", "refs": ["REQ-1778002"], "claim": "A deleted prerequisite issue answers 410 and still stops the whole plan review."}
{"id": "F3", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "anchor": "It records the results of `uv run pytest tests/skills -q -k iteration`", "refs": ["REQ-1778004"], "claim": "A recorded failure or an unlisted changed file would satisfy the plan."}
{"id": "F4", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "a `share` or `project_number` that is not a positive whole number", "refs": [], "claim": "A team file that works today could be refused."}
{"id": "F5", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "for the fields with a closed word list, a value outside it", "refs": [], "claim": "A mistyped gate ruling could be stored and the story no longer held out."}
{"id": "F6", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "raises `GhError` `E-ITER-GH-READ` with exit 3", "refs": [], "claim": "The exit code and error texts would describe three failed tries that did not happen."}
```
