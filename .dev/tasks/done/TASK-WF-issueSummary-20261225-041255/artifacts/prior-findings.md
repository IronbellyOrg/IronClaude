```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.75
citations_total: 16
citations_revalidated: 16
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is a review, made before any code is written, of the plan for issue 1758 (a late reply to a status check closes the wrong waiting question in the question reader `src/superclaude/cli/sweep/asks.py`). The plan was compared with the issue summary it was built from. Two reviewers on different models read it, their two cards were debated and merged, and every quoted line was read again.
What each answer does: No answer needed. The review found no blocking defect. It found two real but non-blocking weaknesses (Medium) and one wording fault (Note); the plan generator repairs the two Medium ones in its own next step.
Risks: The merge-order protection for this run lives in the coordinator's brief to the worker, not in the plan. A session that had only the plan would open a pull request without checking whether pull request 1761 (the fix for issue 1685, the Decide routing bug) has merged. The repair of finding F1 closes this.

## Verdict

PASS (with notes). Coverage of the one written requirement is 1/1. Of nine requirement rows (one written, eight read out of the prose), eight are delivered by a task; the ninth is the merge-order row, finding F1.

Paths below are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1758`. "Plan" is `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/TASK-WF-issueSummary-20261225-034258.md`; "spec" is `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/source.md`.

## Findings

| Finding | Grade | Plan location | What is wrong | Evidence |
|---|---|---|---|---|
| F1 | Medium: no plan step checks the merge of issue 1685 before the commit | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/TASK-WF-issueSummary-20261225-034258.md:19` | The issue says to pick the work up after issue 1685 merges. The plan only says "if that change merges first, the same edits apply to the merged code", and the run of all of `tests/sweep` and `tests/asks` it promises has no owning task. Not blocking: the coordinator's brief to the executor orders "Plan and build now" and a check of pull request 1761 before the commit. Remedy: add a step that repeats that before-commit check and test run. No start gate. | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/source.md:29` "The issue's sequencing instruction still matters"; `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/source.md:40` "An explicit prerequisite in the issue's pick-up note" |
| F2 | Medium: the fallback in Task 2 is dead text that invites a wrong implementation | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/TASK-WF-issueSummary-20261225-034258.md:46` | "fall back to the current `waiting` only when no copy exists" can never apply when the copy is taken as described. Written as `copy or current`, an empty saved list would count as missing and a late reply would close a newer question. No planned test catches that. Remedy: drop the fallback or test the empty case. | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/source.md:27` "Save the eligible waiting questions when the assistant records the command invocation" |
| F3 | Note: wrong description of neighbouring tests | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/TASK-WF-issueSummary-20261225-034258.md:31` | Task 1 says the two background wordings are parametrized "as the neighbouring tests do"; the neighbouring test varies whether a job notice exists. The requested parametrization still works. | plan line 31 |

Reviewer 2 graded F1 as blocking. The debate did not keep that grade: its own advocate withdrew it once the coordinator's brief was known, and both sides settled on Medium.

## Coverage

| Requirement | Source | Matched tasks | Result |
|---|---|---|---|
| REQ-1758001 | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/source.md:50` "A test with the order above fails before the change and passes after it" | Task 1, Task 2 | covered (exact id match) |

- coverage_pct (written requirements): 1.0000
- coverage_pct_union (written plus inferred, by word match): 0.4444
- Delivered in substance, by reading: 8 of 9

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "The fix must preserve the rule that doubtful evidence leaves a question open." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/source.md:13` | none by word match; delivered by Task 3 |
| INF-002 | "Save the eligible waiting questions when the assistant records the command invocation, and retain that list when the command later reports that it is running in the background." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/source.md:27` | Task 2 (containment 0.6429) |
| INF-003 | "Add a regression test for this order: an older waiting question, a check invocation, a newer question's send receipt, the check's background result, then a whole read of its finished reply." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/source.md:27` | Task 1 (containment 0.9444) |
| INF-004 | "The reply must settle the older question and leave the newer question open, while doubtful replies must leave questions open." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/source.md:27` | Task 3 (containment 0.6000); first half also Task 1 and Task 2 |
| INF-005 | "The issue asks for the regression to fail before the fix and pass afterward, with the existing question-reader tests passing too." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/source.md:27` | none by word match; delivered by Task 1 and Task 2 |
| INF-006 | "The issue's sequencing instruction still matters: the earlier question fix for issue 1700 is merged through pull request 1753, but the Decide trial routing bug in issue 1685 remains open and its implementation merge was not found." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/source.md:29` | none; no task delivers it (finding F1) |
| INF-007 | "Verify that this consumer retains the correct question identity after the fix." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/source.md:37` | none by word match; delivered by Task 4 |
| INF-008 | "It is a relevant consumer check, not a reason to expand the implementation beyond this bug." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/source.md:38` | none by word match; delivered by Task 4 and Task 2 |

## How the review ran

- Tier 2 was forced by the sparse labelling of the spec (one written requirement id, eight inferred rows) and by the share of rows with no word match (0.5556, above 0.20).
- Reviewers: reviewer 1 (analyzer, pinned to claude-sonnet-5-6) and reviewer 2 (qa, pinned to claude-haiku-5-5). Both self-reports differ from the pin (reviewer 1 reported a gateway alias, reviewer 2 reported "OpenAI GPT"), so no claim of verified model independence is made.
- Blind calibration: card 1 scored 0.80, card 2 scored 0.70.
- Debate: two rounds plus an invariant probe; all nine points agreed; no high-severity open item. One recorded limit outside this plan: a reply returned through a resumed wait and then a check can still close another question (`src/superclaude/cli/sweep/asks.py:521`).
- Not checked by anyone: no test was run, and the content of pull request 1761 was only looked at by one debate advocate.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 16` = 0.00

## Recommendations

### Recommendation R-001: Add the before-commit merge check to the plan

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/TASK-WF-issueSummary-20261225-034258.md
- **Change:** Give one task a step, before the commit, that checks whether pull request 1761 has merged and, if it has, merges the development branch in and runs `uv run pytest tests/sweep tests/asks`; if it has not, the executor reports ready and waits.
- **Verifier:** Re-read the plan: a task's acceptance criteria name the check and the two test folders.
- **Linked deviation(s):** F1
- **Priority:** P1

### Recommendation R-002: Remove the fallback from Task 2

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/TASK-WF-issueSummary-20261225-034258.md
- **Change:** Delete "fall back to the current `waiting` only when no copy exists" at line 46, or add an acceptance criterion with a test in which the check starts while no question waits and a later question stays open.
- **Verifier:** Re-read plan line 46; `uv run pytest tests/sweep/test_asks.py` after implementation.
- **Linked deviation(s):** F2
- **Priority:** P1

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The issue says to start after issue 1685 merges; no plan task checks that, and the promised run of tests/sweep and tests/asks after a merge has no owning task. Not blocking, because the coordinator's brief to the executor decides the order for this run (\"Plan and build now. Before your commit, check whether 1761 has merged: if yes, merge origin/integration and run tests/sweep and tests/asks with both changes in; if not, report that you are ready and wait for the coordinator's word rather than opening a pull request that will conflict.\"). Remedy: add to the plan a step that repeats that before-commit check and test run; no start gate.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/TASK-WF-issueSummary-20261225-034258.md","line_start":19,"line_end":23,"quote":"if that change merges first, the same edits apply to the merged code"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/source.md","line_start":29,"line_end":29,"quote":"The issue's sequencing instruction still matters"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/source.md","line_start":40,"line_end":40,"quote":"An explicit prerequisite in the issue's pick-up note"}]}
{"id":"F2","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 2's fallback to the current list can never run (confirmed by a second reader); coded as `copy or current`, it would treat an empty saved list as missing and settle a newer question, and no planned test catches that. Drop the fallback or test the empty case.","refs":["REQ-1758001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/TASK-WF-issueSummary-20261225-034258.md","line_start":46,"line_end":46,"quote":"fall back to the current `waiting` only when no copy exists"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/source.md","line_start":27,"line_end":27,"quote":"Save the eligible waiting questions when the assistant records the command invocation"}]}
{"id":"F3","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 1 says neighbouring tests are parametrized over BACKGROUND and MOVED; they are not (the next test varies whether a job notice exists). The requested parametrization still works.","refs":["REQ-1758001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-034258/TASK-WF-issueSummary-20261225-034258.md","line_start":31,"line_end":31,"quote":"as the neighbouring tests do"}]}
```
