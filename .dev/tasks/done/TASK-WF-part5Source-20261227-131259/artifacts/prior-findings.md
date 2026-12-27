## In plain words

Background: review of the part 5 plan of issue 1790 before it is built.
What each answer does: No answer needed.
Risks: one required item of the description has no written check.

# Pre-execution review (Tier 1, quick)

Verdict: FAIL. Blocking 1, Medium 3, Note 2.

## Deviations

| Id | Label | Grade | Finding |
|---|---|---|---|
| F1 | HIGH | Blocking (Missing): | source.md:20 requires the pull request to note the ignored leftover file; no description criterion asks for it (TASK-WF-part5Source-20261227-131107.md:49-51). Fix: add the note to Task 2's description criteria. |
| F2 | MEDIUM | Medium: | Changing only the last assertion (TASK-WF-part5Source-20261227-131107.md:28) leaves the variable set at tests/skills/test_release_testing_step_files.py:521 unused, so lint fails. Fix: delete that line too. |
| F3 | MEDIUM | Medium: | .dev/issues/1790/criteria.md:3 allows only fixed, not a defect or a named follow-up; known notes are none of these (.dev/issues/1790/pr-body.md:57-67). Fix: the description says this criterion is not met as written, quoting the owner: "No follow up issues are to be filed anymore". |
| F4 | MEDIUM | Medium: | "fixed (with the commit)" (.dev/issues/1790/criteria.md:3) needs commits for C-1509; TASK-WF-part5Source-20261227-131107.md:51 says only "fixed". Fix: name the merged pull requests of parts 1 to 4 and this part's commit. |
| F5 | LOW | Note: | docs/testing/release/G17-session-ccsession.md:5 calls the files "(history)"; the copies are not. |
| F6 | LOW | Note: | Opening the pull request is outside the plan (.dev/issues/1790/criteria.md:9). |
