## In plain words

Background: A check of the plan for issue 1787 (retire the old top-level folders) before anything is built.
What each answer does: No answer needed.
Risks: The check is partial (see "What was not run"), so a fault may remain unfound.

# Pre-execution review of TASK-WF-issueSummary-20261227-084135

Verdict: FAIL (3 blocking, 4 medium, 3 note). All six issue requirements map to a task.

## Findings

| ID | Grade | Finding | Evidence (plan = the plan file) |
|----|-------|---------|----------|
| F1 | Blocking (Decision) | The changed-files check reads the staged change, which does not hold the unstaged edits | plan:65, plan:86 |
| F2 | Blocking (Decision) | The test file Task 1 edits is not an allowed file or a recorded exception | plan:86 |
| F3 | Blocking (Missing) | No task runs the full suite before the change | artifacts/issue-body.md:62, plan:85 |
| F4 | Medium | The changelog calls the root plugin file installable; the search misses that line | CHANGELOG.md:1032, plan:65 |
| F5 | Medium | Nothing proves every packaged skill is still listed | plan:35 |
| F6 | Medium | The pull request only links the reference search; no placeholder check | plan:80 |
| F7 | Medium | Lines cited in deleted files resolve only at the starting commit | plan:80 |
| N1 | Note | Two users of the changed code are not named | plan:36 |
| N2 | Note | The generated-data check needs an explicit command | plan:37 |
| N3 | Note | A test comment still mentions the root copies | tests/skills/test_issue_worker_agents.py:776 |

## What was not run

The shared review panel could not be resolved (no model left for its anchor seat), so the older two-reviewer path ran (opus and haiku). The merge ran one debate round without the scoring rubric. No tests were run.
