```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 1
confidence_calibrated: 0.75
citations_total: 114
citations_revalidated: 114
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the first review, before any building, of the plan for sub-issue 1822 of issue 1775 (three small scripts: a reminder that never reaches the model, a launcher that fails on old versions of bash, and the ask check, the hook that checks the format of a question for a person, which starts Python for commands that cannot hold a question). One independent reader checked the plan against its source text and the real scripts and tests, a second agent re-graded the reader's card without context, and a third re-read every cited line.
What each answer does: No answer needed from a person on this report. The verdict is FAIL with 2 blocking findings, so the plan is repaired on a copy by the workflow's own repair route before it is offered for approval.
Risks: If the plan were built as it stands, the pull request would state that no result of the ask check changes, which is false, and one new test would run a script with the real home folder against the plan's own rule. Three weaker points leave one part of the new rule untested, one acceptance check impossible to carry out as written, and one sentence about logging too broad. No hook script was run; the Python part of the ask check was called once on one sample string.

Verdict: FAIL. Blocking 2, Medium 3, Notes 0. All 114 citations were re-read: 114 supported, 0 corrected, 0 dropped.

WARN: the source has 3 labelled ids and 28 inferred requirement sentences (`coverage_degraded: parsed-sparse`), which would normally force a second tier of reviewers. The caller passed an explicit `--depth quick`, so the review stops at Tier 1.

Paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1775/`. "Plan" is `.dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-195313/TASK-WF-plan07SmallScrip-20261225-195313.md`. "Source" is `source.md` in the same folder. "Ask check" is `src/superclaude/hooks/scripts/ask-format-check.sh`. "Python check" is `src/superclaude/cli/sweep/ask_format.py`.

## Inferred requirements (Pass 2)

The 3 labelled ids (C-0703, C-0709, C-0748) and 28 inferred rows (INF-001 to INF-028), each with its verbatim quote, source line and covering plan lines, are in `.dev/reflect/pre-plan07SmallScrip-20261225195911/artifacts/coverage-matrix.md`. All 31 rows are mapped; none was dropped by the citation check.

| Id | Verbatim quote | Source | Covered by |
|---|---|---|---|
| INF-016 | "Any command with `--question` starts it." | Source:28 | Plan:50, narrowed by Plan:28 (see D-M1) |
| INF-023 | "Tests start hook scripts only with a temporary home folder and made-up input." | Source:37 | Plan:26, Plan:60; contradicted by Plan:44 (see D-M2) |
| INF-028 | "The pull request lists one outcome per finding number, the tests run with before and after results, and every verdict that changed." | Source:42 | Plan:33; "no verdict changed" is wrong (see D-M1) |

The other 25 inferred rows are covered without a finding; see the matrix file.

## Deviations

Pre-execution mode: a "deviation" here is a place where the plan departs from its source or cannot be carried out as written. Every claim is Grounded (cited and re-read).

### Deviation D-M1: The plan says no verdict changes, but one does

- **Location:** Plan:20, Plan:28, Plan:33, Plan:103
- **Mapped tasklist item:** Constraints, Task 4
- **Spec section:** Source:23, Source:28, Source:42
- **Evidence:** Plan:103 skips Python only when the command holds no quote, no backslash, no free-standing `ask` and no `--question`, and says "In every other case it goes on as today." Today a command that holds `orchestration` and no `ask` in the command text exits at `src/superclaude/hooks/scripts/ask-format-check.sh:271-274`, also when it holds a quote, a backslash or `--question`. Such a command reaches that line when the letters `ask` stand elsewhere in the hook input (for example "task" in the description), because the raw test looks at the whole input (`src/superclaude/hooks/scripts/ask-format-check.sh:130-134`). After the change these commands go on to the Python check. Two results change. (1) A command Python cannot split (`src/superclaude/cli/sweep/ask_format.py:431-433`) gets the soft finding `unparsed` (`src/superclaude/cli/sweep/ask_format.py:497-500`) and a note; a call of the Python check on `ls orchestration # don't` returned exactly that finding (run by the orchestrator, 2026-12-25). (2) A command that holds `--question` gets the full question check; in the owner's opt-in blocking mode it could be refused (`src/superclaude/hooks/scripts/ask-format-check.sh:396-397`). Plan:20 argues only for the commands the new condition skips. Plan:33 tells the pull request to state "no verdict changed". Plan:28 says a command with `--question` and without the letters `ask` "stays so", which is false when `ask` stands elsewhere in the input.
- **Classification:** drift. Grade: Blocking (Decision).
- **Classification rationale:** Correcting this changes the named statement the pull request must carry (Plan:33) and the reason given at Plan:20; Source:42 requires "every verdict that changed". The newly checked commands are checked more strictly and the skipped commands returned no finding, so no guard refuses less.
- **Default remediation:** in Plan:20, Plan:28, Plan:33 and Plan:103 state the newly checked class (holds `orchestration`, no `ask` in the command, and a quote, a backslash or `--question`, with `ask` elsewhere in the hook input) and its two new results as changed verdicts; add one test of it to Task 1 in the group of new behaviour.

### Deviation D-M2: The new reminder test is told to run the script with the real home folder

- **Location:** Plan:44, Plan:26, Plan:60
- **Mapped tasklist item:** Task 1
- **Spec section:** Source:37
- **Evidence:** Plan:44 says to use "the way of running the script that the test at lines 394-425 uses". That test starts the script with no `env` argument (`tests/skills/test_sc_recommend_routing_contract.py:414-421`), so the script inherits the real `HOME`. Plan:60 requires "Each test that runs a script uses a temporary `HOME`". The reminder script reads nothing under the home folder, so no real data is at risk.
- **Classification:** drift. Grade: Blocking (Decision).
- **Classification rationale:** A test written as Plan:44 says fails the acceptance check at Plan:60 and breaks Source:37; correcting it changes how the named test is built.
- **Default remediation:** Plan:44 says: the same skip rule and command, with an environment that holds a temporary `HOME` and the program search path.

### Deviation D-M3: No test holds the backslash part of the new condition

- **Location:** Plan:50, Plan:103
- **Mapped tasklist item:** Task 1, Task 4
- **Spec section:** Source:23, Source:28
- **Evidence:** every command at Plan:50 that must still reach the Python check holds a quote, a free-standing `ask` or the plain text `--question`. A build that forgets the backslash rule passes all of them and would skip `task-show --ques\tion x` after `orchestration`, which shell splitting turns into `--question` (`src/superclaude/cli/sweep/ask_format.py:431`, `src/superclaude/cli/sweep/ask_format.py:436`) and which is checked today (traced by reading, not run).
- **Classification:** drift. Grade: Medium.
- **Classification rationale:** A real gap in the tests; no named decision or acceptance check rests on it.
- **Default remediation:** add that command, without quotes, to the "must pass before and after" group at Plan:50.

### Deviation D-M4: The comparison at Plan:111 cannot be made from the named log

- **Location:** Plan:111, Plan:53
- **Mapped tasklist item:** Task 4
- **Spec section:** Source:28
- **Evidence:** Plan:111 asks for "the same printed result as in `./artifacts/t1-red.log`"; that log is the output of `pytest -v` (Plan:53), which records pass or fail per test, not what the hook printed.
- **Classification:** drift. Grade: Medium.
- **Classification rationale:** The intent is clear and the tests themselves hold the printed result; only the wording of the check cannot be followed.
- **Default remediation:** say that the `GOOD` and `BAD` tests for `orchestration ask` pass in both `./artifacts/t1-red.log` and `./artifacts/t4-acceptance.log`.

### Deviation D-M5: "Nothing logged" is not always today's result

- **Location:** Plan:20
- **Mapped tasklist item:** Constraints
- **Spec section:** Source:35
- **Evidence:** Plan:20 says today's result for every skipped command is "valid, nothing found, nothing printed, nothing logged". When the `superclaude` program is missing or its run fails, the check returns the state `unavailable` (`src/superclaude/hooks/scripts/ask-format-check.sh:333`), and that state writes a log row (`src/superclaude/hooks/scripts/ask-format-check.sh:365-370`). After the change no such row is written for a skipped command. The row written when `jq` is missing comes before the changed condition (`src/superclaude/hooks/scripts/ask-format-check.sh:191-196`) and does not change. Nothing is printed or refused either way.
- **Classification:** drift. Grade: Medium.
- **Classification rationale:** A too-broad sentence in a reason; the conclusion (no guard refuses less) still holds.
- **Default remediation:** add to Plan:20 "except the `unavailable` log row when the `superclaude` program is missing or its run fails".

## What holds

- For a command with no quote, no backslash and no `--question`, shell splitting cannot fail and no token equals `--question`, so the Python check returns no finding (`src/superclaude/cli/sweep/ask_format.py:430-445`, `src/superclaude/cli/sweep/ask_format.py:495-500`).
- The four tests of new behaviour fail today, and the "must pass before and after" cases pass today (traced by reading).
- The plan's cited script line numbers are right, as are `src/superclaude/hooks/hooks.json:130`, `src/superclaude/hooks/hooks.json:140` and `src/superclaude/cli/ic.py:13`.

## Limits and what was not checked

- No hook script and no test was run. The Python check was called once, on the string `ls orchestration # don't`.
- The registration and install test files were searched, not read in full. Plan:32 (pull request 1899) and issue 1697 were not checked.
- The blind re-grade gave 0.75 against the card's own 0.85 and recommended a narrow escalation for D-M1; the one call above closed that gap. The explicit `--depth quick` keeps the review at Tier 1.

## Recommendations

### Recommendation R-001: Repair the two blocking findings on a copy of the plan

- **File:** the plan (repaired copy)
- **Change:** The default remediation of D-M1 and D-M2.
- **Verifier:** A re-review of the changed lines marks both resolved.
- **Linked deviation(s):** D-M1, D-M2
- **Priority:** P0

### Recommendation R-002: Repair the Medium findings in the one Medium pass

- **File:** the plan (repaired copy)
- **Change:** The default remediation of D-M3 to D-M5.
- **Verifier:** The final review shows none repeated.
- **Linked deviation(s):** D-M3, D-M4, D-M5
- **Priority:** P1

## Findings block

```findings-v2
{"id":"M1","severity":"MAJOR","blocking":true,"category":"unsupported-claim","lens":"reflect-pre","claim":"The plan tells the pull request to state that no verdict changed, but the new condition sends commands to the Python check that exit early today, so a command that cannot be split gets a new note and a command with --question gets the full question check.","refs":["INF-016","INF-028"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-195313/TASK-WF-plan07SmallScrip-20261225-195313.md","line_start":20,"line_end":20},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-195313/TASK-WF-plan07SmallScrip-20261225-195313.md","line_start":28,"line_end":28},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-195313/TASK-WF-plan07SmallScrip-20261225-195313.md","line_start":33,"line_end":33},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-195313/TASK-WF-plan07SmallScrip-20261225-195313.md","line_start":103,"line_end":103,"quote":"In every other case it goes on as today."},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-195313/source.md","line_start":42,"line_end":42}]}
{"id":"M2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"The new reminder test is told to run the script the way an existing test does, which passes no environment and so uses the real home folder, against the acceptance check that every test uses a temporary home.","refs":["INF-023"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-195313/TASK-WF-plan07SmallScrip-20261225-195313.md","line_start":44,"line_end":44,"quote":"the way of running the script that the test at lines 394-425 uses"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-195313/TASK-WF-plan07SmallScrip-20261225-195313.md","line_start":60,"line_end":60},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-195313/source.md","line_start":37,"line_end":37}]}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"No listed test depends on the backslash part of the new condition, so a build that forgets it passes every test and would skip a command whose --question is spelled with a backslash.","refs":["INF-008"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-195313/TASK-WF-plan07SmallScrip-20261225-195313.md","line_start":50,"line_end":50},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-195313/TASK-WF-plan07SmallScrip-20261225-195313.md","line_start":103,"line_end":103}]}
{"id":"M4","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The acceptance check that compares the printed result with the first test log cannot be made, because that log records pass or fail and not what the hook printed.","refs":["INF-018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-195313/TASK-WF-plan07SmallScrip-20261225-195313.md","line_start":111,"line_end":111},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-195313/TASK-WF-plan07SmallScrip-20261225-195313.md","line_start":53,"line_end":53}]}
{"id":"M5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The reason in the constraints says nothing is logged today for a skipped command, but a log row is written today when the check program is missing or fails.","refs":["INF-021"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-195313/TASK-WF-plan07SmallScrip-20261225-195313.md","line_start":20,"line_end":20,"quote":"nothing logged"}]}
```
