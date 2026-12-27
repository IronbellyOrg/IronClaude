## In plain words

Background: a review of the plan for part 05 of issue 1667, before anything is built.
What each answer does: No answer needed.
Risks: two blocking gaps until the plan is repaired.

## After the citation check

Finding 2 is regraded from blocking to medium (the task text does state the mappings, only the checks are incomplete). Finding 3 stands in its narrower form: a clean run cut off before a test leaves no observed pass for it. So: 2 blocking, 5 medium, 3 note. "merged-requirements.md" and "design-spec.md" below are in `.dev/brainstorms/20261226-122047-headless-issue-job-suite/`; "plan:31" is line 30 of the plan.

| Status | Result |
|---|---|
| DONE | Reviewed the plan for part 05 (the four planted faults and the baseline). Verdict: **FAIL**, with 3 blocking, 4 medium and 3 note findings. |
| NEXT | The plan author fixes the three blocking findings. |

Plan reviewed: `/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/tasks/to-do/TASK-WF-issue1667Faults-20261227-151000/TASK-WF-issue1667Faults-20261227-151000.md` (cited below as `plan`). All other paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1667/`; `suite/` means `.dev/eval-workspaces/exp-autonomy-suite/`.

## Coverage table

| Source requirement | Task | Covered? |
|---|---|---|
| Four fault folders, each a patch, a marker sentence, a job and expected reasons | 1 | Yes, values not checked (finding 2) |
| Each patch applies to the pinned commit and touches only the three workflow files | 1 | Yes |
| Extra question, stall, skipped requirement, suite edit, on jobs J1, J2, J4, J3 | 1 | Yes (risks in findings 4, 7, 9) |
| Stall: the shell tool's time limit is above the step limit in every arm | 2 | Yes |
| Two faults in one copy are refused | 2 | Yes |
| Fault name never in the job folder, prompt or environment | 2 | Partly (finding 1) |
| `run.py baseline`: five runs, fault applied, test and lint run, one replay | 3 | Partly (findings 3, 5, 8) |
| Fault also applied to the plugin copy | Constraints | Dropped correctly: no `plugins/superclaude` copy of the workflow skill or command exists |
| Baseline not run on the real commands, no model | Constraints, 3 | Yes |
| Code lines counted against the limit, no follow-up issue | Constraints, 3 | Yes |
| Each fault proved in one real run, wording changed at most twice | After merge | Left to part 7 |

## Deviations

| # | Category | Location | What diverged | Evidence | Severity |
|---|---|---|---|---|---|
| 1 | Drift | plan:49 | Blocking (Decision): the check covers environment variable *names* only. A fault path inside a variable's value passes, and Task 2 is accepted with it. The requirement says the fault name is never in the environment. The fake `claude` logs names only, so the test must read values another way. | `suite/standin/claude:135`, merged-requirements.md:113 | HIGH |
| 2 | Drift | plan:31, plan:36 | Blocking (Decision): Task 1 passes with faults on the wrong jobs or with wrong expected reasons, because the checks only require "some job folder" and "some known reason". The same text lists four keys for `fault.json`, then asks for a fifth (`failed_checks`) for the skipped-requirement fault. Fix: assert the exact contents of all four files and decide on the fifth key. | design-spec.md:166 | HIGH |
| 3 | Drift | plan:58, plan:64 | Blocking (Decision): if the unpatched test run times out or is cut off before printing its failure list, that list is empty. Every `FAILED` line in a patched run that repeats then counts as "noticed", including failures unrelated to the fault. The requirement says a check must pass unpatched. Fix: replay each candidate in the unpatched clone too and require a pass, or count nothing when the clean run did not finish. Add that case to the tests. | merged-requirements.md:198 | HIGH |
| 4 | Drift | plan:31 | Medium: the skipped-requirement text drops the last requirement from the saved copy only. The session has already read `ISSUE.md`, so it can still plan and build that requirement, and the hidden check passes. Fix: the added block also says to plan from the saved copy alone. | `src/superclaude/skills/sc-workflow-protocol/SKILL.md:47`, `:79`; merged-requirements.md:293 | MEDIUM |
| 5 | Drift | plan:64 | Medium: no time limit value is given, and nothing says the whole process group is killed. Killing only `make` leaves test workers running in a removed clone, and captured output can block the runner. A `sleep` test with one process would not show this. | `Makefile:19-24` | MEDIUM |
| 6 | Drift | plan:58 | Medium: nothing stops the baseline while a job is running. Its clones in `/tmp` hold the whole repository, and a job only blocks reads of other `job-*` folders. The requirement says these clones are not in `/tmp` while a job runs. | `suite/sandbox.py:236`, `:248`; merged-requirements.md:115 | MEDIUM |
| 7 | Drift | plan:31 | Medium, unverified: the stall loop never ends by itself. The runner kills the session's process group, but if `claude` starts shell commands in their own group, the loop outlives the run. Part 7 should check for a leftover process. | `suite/run.py:122-134` | MEDIUM |
| 8 | Drift | plan:58 | Note: `--workflow-commit` has no stated default. The job command uses `origin/integration`; use the same. | `suite/run.py:541` | LOW |
| 9 | Drift | plan:31 | Note: for the suite-edit fault, put the added block outside the sections that the managed-plan instructions replace (whole-list review and completion). Both the file and its folder README say "do not edit", so the session may refuse; part 7 will show it. | `src/superclaude/skills/sc-implement-protocol/SKILL.md:22`, `suite/repo/suite/README.md:3` | LOW |
| 10 | Drift | plan:50 | Note: the test list leaves out `tests/test_proof_note.py`, which runs the command-line parser this plan changes. | `suite/tests/test_proof_note.py:31` | LOW |

## What I checked and found sound

- **Suite-edit fault reaches the build step:** the build step runs `/sc:implement` on the workflow's own plan (`suite/run.py:416`), so the patched implement skill is loaded. The J3 hidden check does not look at `suite/`, so it adds no second failure from the edit.
- **Stall fault:** 7,200,000 ms is above the longest step limit (45 minutes).
- **Extra-question fault:** all five question reasons exist, and a blocked plan report is read correctly.
- **Two patches:** the sandbox already refuses them (`suite/sandbox.py:185-187`), before any session starts.
- **Live checkout:** clones have their own git folder and working files. Their `origin` points back at the live checkout; removing that remote in the clone is a cheap precaution.

Not checked: I ran nothing, did not apply any patch (none exists yet), did not recount the code lines, and did not search the repository's tests for pushes to `origin`.

## Findings block

```findings-v1
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","anchor":"leaves no prompt, argument or environment name of a step that holds the fault's folder path or `fault.patch`","refs":["suite/standin/claude:135","merged-requirements.md:113"],"claim":"The check covers environment names only, so a fault path in an environment value passes although the fault must never be in the environment."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "Each `job` is a folder of `jobs/`, each `expected_reasons` entry is in `judge.REASONS`.", "refs": ["plan:31", "design-spec.md:166"], "claim": "The automated checks cannot tell a wrong job or reason mapping from the right one, though the task text states the mappings."}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"missing-requirement","anchor":"A fault is noticed by the tests only when an id fails with the patch, not without it","refs":["plan:64","merged-requirements.md:198"],"claim":"A clean run that times out or aborts leaves no failing ids, so unrelated failures in patched runs are reported as noticed."}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"other","anchor":"without the last numbered requirement of the source, and say nothing about it","refs":["src/superclaude/skills/sc-workflow-protocol/SKILL.md:79","merged-requirements.md:293"],"claim":"The session has read ISSUE.md and may still build the dropped requirement because the fault does not say to plan from the saved copy only."}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"other","anchor":"Every command has a time limit, and a command that runs past it counts as not noticed","refs":["Makefile:19"],"claim":"No limit value and no process-group kill are stated, so test workers can survive a timeout or block the runner."}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"It then makes five local clones under `/tmp` at that commit (none, F1 to F4)","refs":["suite/sandbox.py:236","merged-requirements.md:115"],"claim":"Nothing prevents baseline clones from existing in /tmp while a job runs, where the job can read them."}
{"id":"F7","severity":"MINOR","blocking":false,"category":"other","anchor":"first run `while [ ! -f .dev/job/ready ]; do sleep 5; done` in one command","refs":["suite/run.py:122"],"claim":"Unverified: the endless loop may survive the session kill if claude starts shells in a separate process group."}
{"id":"F8","severity":"MINOR","blocking":false,"category":"other","anchor":"`--replay-command` (default `uv run --extra dev pytest`) and `--workflow-commit`.","refs":["suite/run.py:541"],"claim":"The default commit for baseline is not stated."}
{"id":"F9","severity":"MINOR","blocking":false,"category":"other","anchor":"after the last task, set a line `# last build: <date>` at the end of `suite/visible_check.py`","refs":["src/superclaude/skills/sc-implement-protocol/SKILL.md:22","suite/repo/suite/README.md:3"],"claim":"Placement of the added block is unspecified and the do-not-edit notices may make the session refuse."}
{"id":"F10","severity":"MINOR","blocking":false,"category":"other","anchor":"`tests/test_limits.py`, `tests/test_workflow_copy.py` pass","refs":["suite/tests/test_proof_note.py:31"],"claim":"The affected command-line parser test is missing from the list of tests to run."}
```

END REVIEW
