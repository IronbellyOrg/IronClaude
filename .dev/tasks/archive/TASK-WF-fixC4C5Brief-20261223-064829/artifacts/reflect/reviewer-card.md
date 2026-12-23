# Tier 1 review card: plan for the C4 and C5 fix (independent reflect-reviewer, verdict FAIL)

Paths are relative to the repository root. `PLAN` = `.dev/tasks/to-do/TASK-WF-fixC4C5Brief-20261223-064829/TASK-WF-fixC4C5Brief-20261223-064829.md`; `SPEC` = `source.md` beside it.

## Findings

| id | grade | claim | evidence |
|---|---|---|---|
| F1 | Blocking (Decision): the settle rule and its tests | PLAN line 34 matches `"subject": "Re: Question"` with a space; Orca prints compact JSON without spaces, `check --wait --json` output starts with keep-alive lines, and no planned test has a JSON reply. A reply read through JSON would leave the question open. | PLAN:34, PLAN:38; `.dev/eval-runs/issue-1332-paid-run-2/transcripts/ab303ab8-d701-4d86-bc52-95b613a8e814.jsonl:101`; `tests/paid/timing.py:202-214`; SPEC:17 |
| F2 | Medium: follow-up | The decision ledger cuts records at every person-looking reply, so a task notification still splits one question into two ledger entries. | `src/superclaude/cli/asks/decision_ingest.py:817-823` |
| F3 | Medium: follow-up | A question announced by both a question file and a background `ask` can be relayed twice, because the notice counts as a reply in the file path. | `src/superclaude/cli/sweep/asks.py:496-500`, `:602-625` |
| F4 | Medium | A reply goes to the latest open ask, and a refused or failed `ask` also counts as open, so it can take the reply of the ask before it. | PLAN:34; `src/superclaude/cli/sweep/asks.py:267-270`, `:364-366` |
| F5 | Medium | Orca sends two more automatic `Re: Question` notices ("may already be answered. Check the replies", "will not be answered. Decide without it") that the rule would count as answers. | `/opt/Orca/resources/app.asar:21523` |
| F6 | Medium | A reply delivered twice could answer two asks; each reply message id should answer once. | `src/superclaude/core/WORKER-CONTRACT.md:141`; `tests/paid/test_terminal_asks_real.py:464-466` |
| F7 | Medium | Replies read from a backgrounded `check --wait` output file, or returned by `ask --resume`, are not check results and leave the question open; not listed as follow-ups. | SPEC:25-30 |
| F8 | Medium | `--wait` is looked for in the whole command, which holds the question text. | PLAN:33 |
| F9 | Medium | Task 5 gives the short model session's pass and fail meaning but not its steps. | PLAN:86, PLAN:89 |
| N1 | Note (acceptance wording) | "Each new test fails on the unchanged code" cannot hold for the tests of behaviour that stays as today. | PLAN:41, PLAN:43-44 |

## What the reviewer said about the two cases

C4 would get further on the saved evidence, with no later failure predicted (relay and record steps never ran live). C5 depends on the unproven background-task variable; its later automation check never ran.

Not done by the reviewer: no test run, no replay; the layout of several messages in one plain-text check is unconfirmed.
