# Reflect report (UC-1, pre-execution) for issue 772 plan

- Mode: pre. Tier reached: 1 (single grounded pass by the orchestrating session; no reviewer fan-out).
- Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-081000/source.md` (issue summary). Driving design: `.dev/brainstorms/20261202-issue-772-stage-flow/design-spec.md`.
- Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-081000/TASK-WF-issueSummary-20261203-081000.md`
- Degraded: `calibration: inline-fallback` (no separate calibrator agent), evidence-validator replaced by the inline re-Read below, codegraph graph:partial (pending resolution), so every cite was checked with Grep and Read.
- Verdict, round 1: FAIL (one blocking finding, two Medium). Verdict, round 2 (after plan edit): see the end.

## Coverage of the source requirements

Source items 1 to 7 map to tasks: item 1 to Task 6; item 2 to Task 7; item 3 to Tasks 8 and 9; item 4 to Task 9; item 5 to Tasks 1, 2, 4, 5; item 6 to Tasks 3, 10 and the test parts of every task; item 7 to the Constraints and Task 7 acceptance. Coverage: 7 of 7 items.

## Findings

### F1 (Blocking, Decision): Task 8 quotes launch-prompt wording that is not in the file

Evidence: `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:35` says "When the plan exists, print its path, then end the message with the marker line `DECISION NEEDED: approve the plan at <path>?` and wait." The string `Waiting for approval` does not occur in that file (it occurs only in `docs/user-guide/commands.md:338` and `docs/designs/sc-issue-claim-pipeline-flag.md:232`). Two tests pin the real marker: `tests/skills/test_launch_prompt_handoff.py:337` and `tests/skills/test_issue_orca_worktree.py:1179`. Following Task 8 as written would put a wait phrase into the template that no consumer reads and break those pins.
Consequence: the executor either fails the pinned tests or ships a launch prompt whose wait line the coordinator does not recognize.

### F2 (Medium): stale line numbers for pinned tests

`tests/skills/test_worker_contract.py` pins the relaunch sentence at line 4438, not 3992 or 4273 to 4278; `tests/skills/test_issue_orca_worktree.py:1294-1303` holds the plan-stage pin `write ... result.md before you print any wait line`, which the Task 8 edit must keep true. The design spec lines drifted. Fix: name tests by their asserted text, not by line.

### F3 (Medium): Task 9 must keep two pinned phrases

`tests/skills/test_issue_protocol.py:1037-1038` requires "waits for a person" inside the `worktree` part of the `written` bullet of `claim.md` and nowhere else in that bullet. The plan-stage fix must be added without removing that phrase from the generic worktree text.

## Checks that found no defect

All 18 files named by tasks exist. `_run_record` (`cli.py:40`), `handoff_create_command` (`cli.py:191`) and `_CODE` (`handoff.py:97`) exist as the design says. "one local commit" and "also implements" occur in `commands/issue.md:16`, `SKILL.md:17`, `docs/designs/issue-watcher-status-pipelines.md:19` and `docs/designs/sc-issue-command.md:44`, all covered by Task 7. "move the Status back" occurs in `worker-brief.txt:27`, `WORKER-CONTRACT.md:395`, `docs/designs/issue-watcher-status-pipelines.md:81` and `:95`, plus tests, all covered by Task 6. `WORKER-CONTRACT.md` H2 is at line 401, so Task 5 has its anchor.

## Round 2 (after the plan edit)

F1 fixed: Task 8 now quotes the real text of `launch-prompt.md` (lines 33 to 37), keeps the pinned marker `DECISION NEEDED: approve the plan at <path>?`, and its acceptance criterion no longer names `Waiting for approval`. F2 fixed: pinned tests are named by the text they assert. F3 fixed: Task 9 keeps "waits for a person" in the worktree part of the `written` bullet. Schema gate re-run: 10 tasks, 10 acceptance blocks, no checkbox or numbered lines.

Verdict: PASS (no open blocking findings). Medium findings F2 and F3 were fixed in the plan, so no follow-up issue is proposed.
