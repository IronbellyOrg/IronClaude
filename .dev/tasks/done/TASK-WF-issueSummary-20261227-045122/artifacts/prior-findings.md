## In plain words

Background: the approved plan for issue 1576 holds two requirements that cannot both be met, found while building task 2.
What each answer does: No answer needed here; the coordinator asked for this plan revision (message msg_71e291d49cb7, 2026-12-27).
Risks: the revision widens the changed-file list by one test file; nothing else changes.

---
finding_counts:
  blocking: 1
  label_high: 0
  medium: 0
  note: 0
---

# Plan review for revision

Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261227-030935/TASK-WF-issueSummary-20261227-030935.md`
Verdict: FAIL

## Findings

### R1

Blocking (Decision): Task 2 cannot be completed as written.

The plan requires the new Wave 0 bullet of SKILL.md to name `gh pr create` (plan lines 62, 80, 81). It also requires every existing test file to stay unchanged (Constraints, plan line 22; Task 2 acceptance criteria, line 86; Task 3 acceptance criteria, line 103) and limits the changed files to four (line 22; line 126 repeats "four files"). The existing test `tests/skills/test_worker_contract.py::test_every_write_verb_hit_is_classified` fails for every skill line that names that command unless the line is listed, word for word, in `WRITE_VERB_CLASSIFICATION` in that same file (lines 3355-3362 and 3439). Evidence: with the bullet added and the test file unchanged, the run reports 1 failed, 4604 passed (`artifacts/t2-test-1.md` of the plan's package); with one 8-line entry added, 4606 passed (`artifacts/t2-test-2.md`).

Required fix (coordinator decision, not the owner's own words): allow exactly one classification entry for the new line in `tests/skills/test_worker_contract.py`, as a fifth changed file, classified as the neighbouring pr-submit lines are (`never-worker`), with no other line of that list changed, and write the reason into the plan: the test exists so that every skill line naming the create command is classified, and rewording the line so the test no longer sees it would dodge that check. Change only the places that state the four-file limit or "every existing test file unchanged". Keep the bullet's wording requirements. Keep the total limit of fewer than 150 changed lines. Task 2's body states that the entry is added.
