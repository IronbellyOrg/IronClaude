```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.83
citations_total: 31
citations_revalidated: 31
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: the corrected plan for the worker-question fixes was reviewed before any code was written.
What each answer does: No answer needed.
Risks: as written, the plan could count a non-answer as an answer or miss a real one. Eight points are repaired before building.

## Verdict: FAIL (8 blocking, 4 medium, 0 note)

| id | grade | claim | evidence | fix |
|---|---|---|---|---|
| S-01 | Blocking (Decision) | Task 1 criterion 3 expects both asks to stay listed, but in the order Write, person reply, Bash ask only the Bash ask remains. | .dev/tasks/to-do/TASK-WF-issueSummary-20261224-193623/TASK-WF-issueSummary-20261224-193623.md:36-37; src/superclaude/cli/sweep/asks.py:609-613; tests/sweep/test_asks.py:1530-1536 | State the expected result for each order. |
| S-02 | Blocking (Decision) | The combined check with issue 1685 reads the history of `origin/integration`, not of the tested commit, so it can claim coverage the test run did not have. | .dev/tasks/to-do/TASK-WF-issueSummary-20261224-193623/TASK-WF-issueSummary-20261224-193623.md:122; .dev/tasks/to-do/TASK-WF-issueSummary-20261224-193623/source.md:70 | Record the tested commit and prove from its own history that it holds the 1685 change. |
| S-03 | Blocking (Decision) | A whole Read can end with an empty numbered line after the exit trailer, so "its last line is the trailer" can reject real reads. | .dev/tasks/to-do/TASK-WF-issueSummary-20261224-193623/TASK-WF-issueSummary-20261224-193623.md:91; /home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/18463093-73b4-43af-8e19-1244bc3ea652.jsonl:2204 | Say "last non-blank line" and add the empty line to the test's record shape. |
| S-04 | Blocking (Decision) | The recorded no-output text `(Bash completed with no output)` is not empty and matches neither the waiting nor the sent pattern, so it counts as an answer. | .dev/tasks/to-do/TASK-WF-issueSummary-20261224-193623/TASK-WF-issueSummary-20261224-193623.md:69-71; src/superclaude/cli/sweep/asks.py:272-275; src/superclaude/cli/sweep/asks.py:358-362; /home/coder/.claude/projects/-home-coder-workspaces-Coder/7c1fa634-2b82-4c8d-8478-db376a53a5af.jsonl:3257 | Treat that exact text as empty; test it for an ask and for a resume. |
| S-05 | Blocking (Decision) | A late check reply may answer a question sent after the reply arrived but before the job's notice was read, because the latest waiting question wins. | .dev/tasks/to-do/TASK-WF-issueSummary-20261224-193623/TASK-WF-issueSummary-20261224-193623.md:93; src/superclaude/cli/sweep/asks.py:464-468 | Use the questions waiting when the job's own start result arrived. |
| S-06 | Blocking (Decision) | Suppressing a check reply with the same words as a resumed answer keeps a really answered second question open. | .dev/tasks/to-do/TASK-WF-issueSummary-20261224-193623/TASK-WF-issueSummary-20261224-193623.md:112; src/superclaude/cli/sweep/asks.py:461-468 | Drop the suppression. State as a limit that a local scan (66 asks that returned an answer, 46 later check results with a reply) found none delivered twice. |
| S-07 | Blocking (Missing) | `has_human_reply` still counts a job notice as a person's reply, so backward reading of a long transcript can stop there, before an open question file, and report coverage as known. | src/superclaude/cli/sweep/asks.py:830-836; src/superclaude/cli/sweep/probes.py:1125; src/superclaude/cli/sweep/probes.py:1174-1175; .dev/tasks/to-do/TASK-WF-issueSummary-20261224-193623/TASK-WF-issueSummary-20261224-193623.md:30 | Use `_ends_exchange` in `has_human_reply` and add a test. |
| S-08 | Blocking (Missing) | A background ask that times out is expected to end in failure (inferred, not observed), so its message id is never noted and a later resume answers nothing. | .dev/tasks/to-do/TASK-WF-issueSummary-20261224-193623/TASK-WF-issueSummary-20261224-193623.md:91; .dev/tasks/to-do/TASK-WF-issueSummary-20261224-193623/TASK-WF-issueSummary-20261224-193623.md:110; .dev/tasks/to-do/TASK-WF-issueSummary-20261224-193623/artifacts/codegraph-grounding.md:29 | Take the id from any whole read of that ask's output, whatever the exit code; test a timed-out ask followed by a successful resume. |
| S-09 | Medium | No test covers a job still running (no exit trailer) or the placeholder for an empty file. | .dev/tasks/to-do/TASK-WF-issueSummary-20261224-193623/TASK-WF-issueSummary-20261224-193623.md:91; .dev/tasks/to-do/TASK-WF-issueSummary-20261224-193623/TASK-WF-issueSummary-20261224-193623.md:99 | Add both cases; the question must stay open. |
| S-10 | Medium | The saved question record still gets duplicates when the printed copy is read first, or when a question file and its shell ask fall in different reads. | src/superclaude/cli/asks/decision_ingest.py:816-817; src/superclaude/cli/asks/decision_ingest.py:825; src/superclaude/cli/asks/decision_ingest.py:907-908 | Name both as limits and keep the code's shortcut note accurate. |
| S-11 | Medium | Dropping the repeated-reply guard (S-06) rests only on a log scan, while the source says a resumed reply must not close a second question. | .dev/tasks/to-do/TASK-WF-issueSummary-20261224-193623/source.md:76; src/superclaude/cli/sweep/asks.py:462-468 | Record one live observation (ask, answer, resume, check) if a free one is available. |
| S-12 | Medium | The two-question test sends the second question after the job's notice, so the old notice-time rule passes it too. | .dev/tasks/to-do/TASK-WF-issueSummary-20261224-193623/TASK-WF-issueSummary-20261224-193623.md:93; .dev/tasks/to-do/TASK-WF-issueSummary-20261224-193623/TASK-WF-issueSummary-20261224-193623.md:100 | Send it between the job's start result and its notice; name "check started before the question" as a limit. |


