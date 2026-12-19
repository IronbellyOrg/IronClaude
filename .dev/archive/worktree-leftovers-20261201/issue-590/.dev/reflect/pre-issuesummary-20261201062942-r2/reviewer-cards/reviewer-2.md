persona: qa
model_class: opus
model_alias_slot: ANTHROPIC_DEFAULT_OPUS_MODEL=claude-gw-tier1a[1m]
agent_type: reflect-reviewer
reviewer_model_self_report: claude-gw-tier1a[1m]

# Reflect Reviewer 2 card (verbatim reviewer reply, saved by the orchestrator)

**Verdict: FAIL.** 2 blocking findings, 8 Medium findings, 4 Notes.

## 1. Findings

| # | Grade | Finding | Consequence | Citations |
|---|---|---|---|---|
| F1 | **Blocking (Decision)**. Affects starting Tasks 2, 3 and 4. | The source makes the unread-result wording depend on an owner decision. It says the requirement "needs an explicit decision rather than an assumption", budgets the wording work only "if retained", and says test_classify should change "only after the wording decision". The source's own analysis says to reconcile with the owner "before implementing anything". Task 1 records the choice as UNRESOLVED, but Task 2 depends only on Task 1 existing, not on the owner's answer. So the plan builds its own choice before the owner decides, and it has no path for the case where the wording is not kept. The matrix marks INF-002 (Task 2) and INF-005 (Task 1) as matched only because the words overlap. A sub-table inside "could not determine" may not meet the issue's wording that an unread finished result is "not be lumped into the unknown class". The JSON class and the summary counts still lump these rows together. | Tasks 2 to 4 can ship a layout the owner rejects. INF-002 and INF-005 are not really covered. Fix: add "Task 2 starts only after the owner confirms in chat" plus a branch for "wording not retained". | source.md:11, :13, :26; plan:30, :34, :40; .dev/issues/590/analysis/analyze-sweep.md:48, :50, :89 |
| F2 | **Blocking (Decision)**, broken plan check. Affects the Task 6 live run. | The command `uv run superclaude sweep run` has no `--run`. Without it, `commands.py` uses the Run bound to the terminal, or the Run ledger, which can hold several Runs. So the command cannot target `run_93bfa00cae2b` or "the largest available Run" as the task itself requires. The baseline was a single explicit Run. The acceptance check "names the Run id" (singular) can fail when the ledger supplies several Runs. "Says whether the Run is the original" passes even when an unmatched comparison was avoidable. `--root` also defaults to this worktree, not the main checkout the baseline used, and the root decides which transcript folders are read. | The live comparison can measure the wrong Run or Runs. Fix: `uv run superclaude sweep run --run <id> --root /home/coder/workspaces/IronClaude`. | plan:87, :91; commands.py:266-280; source.md:23; baseline 20261117-065633-sweep.md:2; probes.py:1544, :1701-1702 |
| F3 | Medium | Task 6 acceptance asks for "a new-run column for each count above". That list includes "5 working-rule matches overridden" and "163 transcript rows", which come from the earlier analysis and are not printed in the report. No method is given for measuring them on the new run. | Those cells will be filled in by guesswork or left empty, and the acceptance check cannot be decided. | plan:87, :90; source.md:11, :29 |
| F4 | Medium | Task 6 acceptance "No file outside this package ... was written ... no worktree or terminal was closed" names no command or check, such as git status or a worktree list before and after the run. | As written, this check cannot be run. | plan:92 |
| F5 | Medium | The source lists `tests/sweep/test_readonly.py` (read-only boundaries) for regression validation, but no task runs it, and no task runs the whole `tests/sweep/` suite. Task 4 does not run `tests/commands/test_sweep_command.py` either, the test file for the very file Task 4 edits (this agrees with T1 F3). | The read-only and command-text guards are never run. The risk of a break is low, since those tests check that sentences are present (test_sweep_command.py:162-168, :523-532). | source.md:27; plan:56, :68, :79 |
| F6 | Medium | The Goal says the bounds will be "documented without obsolete numbers". But `docs/designs/orchestrator-mode.md:304` and `:343` still say `worker-show min(D, 50)` and "one page each". The docstring Task 5 rewrites cites that design ("DESIGN 7.1"). The Task 5 grep only checks probes.py. | The Goal claim is false after the plan runs, and the design stays out of date. Either narrow the Goal or add the design doc. Scope (plan:19) excludes docs/, so narrowing the Goal is the smaller fix. | plan:15, :77; probes.py:1317; orchestrator-mode.md:299-304, :343 |
| F7 | Medium [INFERRED] | Task 3 says "add an assertion in the existing JSON test" but names neither the test nor a fixture row that carries the no-contract note. Its acceptance only requires pytest to pass, so a missing assertion goes unnoticed. The captured fixtures have outcome `succeeded` and probably no contract, so the note likely appears, but I did not confirm that. | The JSON part of the group can go untested. | plan:53, :56; test_cli_contract.py:1021-1040; fixtures captured-worker-show-*.json:131 |
| F8 | Medium | Task 2 does not say what happens when every unknown row carries the note: does the first table print `NO_RECORDS`, an empty table, or nothing? None of the acceptance checks covers this case. | The output can vary on large Runs where every unknown row is a settled worker with no contract. | plan:42, :45; report.py:328-351 |
| F9 | Medium [INFERRED] | Task 6 does not say who runs the live sweep. `/sc:sweep` is on the never-as-worker list and coordinator sweeps keep a 5-minute minimum. Task 6 calls the CLI directly from a worktree whose agent may be a dispatched worker. Owner authorization is required (plan:87), which reduces this risk. | A worker could run a sweep the worker contract keeps for the coordinator. | WORKER-CONTRACT.md:23; source.md:28; plan:22, :87 |
| F10 | Medium | The Goal promises a group for "every worker it could not read a contract for". The note is only set by `_rule_fallback` for a settled Orca row with no contract. Rows forced to unknown after another rule matched keep their own notes and do not join the group. | The Goal overstates what the group covers. | plan:15; classify.py:342, :359-367 |
| F11 | Note | Matrix rows INF-003 ("add regression checks") and INF-004 ("record before/after live counts") name Task 1 as the best task. Task 1 only lists them; the real work is in Task 3 and Task 6. | The rows point at the wrong task, though the plan does cover both. | plan:30, :53, :87 |
| F12 | Note | Requirement spans missing from the matrix: "Extend or revise only after the wording decision" (source.md:26; feeds F1); "do not reimplement the former fixed-50/single-page behavior" (source.md:30; covered by plan:20); "finishing #590 does not close the parent tracker" (source.md:32; harmless); "Explicit `--run` bypasses the newer ledger fallback" (source.md:23; feeds F2). | See each span. | see each span |
| F13 | Note | INF-007 (validate against the default-branch fixes) is met in practice: the worktree HEAD `2eba2d81f` is the source's baseline SHA. The plan just never says so. | None. | source.md:11, :34; git status at session start |
| F14 | Note | Task 2's heading `(N)` does not say whether N counts rows or distinct ids. | Cosmetic. | plan:42 |

Plan claims I checked and found correct:
- `COULD_NOT_JOIN` at report.py:40 and `NOTE_NO_CONTRACT` at classify.py:87.
- `_could_not_determine` is called only from `SECTIONS` (report.py:547-560).
- The `block`, `tables`, `crow` and `result_of` helpers exist. `block` does not stop at `###`, so test (a) can see the new subsection (test_report.py:480-489).
- test_sp16 is at :1272. The JSON key spec is at test_cli_contract.py:960-967. The no-contract tests are at test_classify.py:645-673.
- `min(D, 50)` at probes.py:1317, the bounds constants at :108-112 and `Budget` at :160-169.
- The default and explicit-cap tests at :1224 and :1242. The 101 and 250 worker tests at :1311 and :1614.
- sweep.md:14 names the classes, and the skill does not describe them.
- No existing test_report test uses the no-contract note, so moving rows into the second table breaks no current test.

## 2. Unmatched rows INF-006 to INF-018 (reviewer's reading)

INF-006 covered (plan:19, Task 1). INF-007 covered in practice, not stated (F13). INF-008 covered (plan:22; see F9). INF-009 mostly covered (Task 2 explanation, Task 3 JSON note, Task 4). INF-010 covered (plan:23). INF-012 covered (plan:20, :79). INF-014 partly covered (Task 5 and Task 1; design doc left out of date, F6). INF-015 covered because no task touches ledger.py, never stated. INF-016 covered (plan:19). INF-017 covered in intent, command broken (F2). INF-018 covered (plan:23). The Tier 1 card's "understates coverage" claim holds for the Constraints rows; its INF-002 and INF-005 matches do not hold (F1). Its view that the missing `--run` needs only a one-line fix is right on substance, but that defect blocks.

## 3. Recommended action

Before execution add: an owner-confirmation gate before Task 2 with a branch for "wording not retained" (F1); `--run <id> --root /home/coder/workspaces/IronClaude` on the Task 6 command (F2); a measurement method for the analysis-derived counts in Task 6 (F3). The Medium findings can be fixed in the same pass or left as notes.

Not checked: whether the captured fixture world really produces a row with the no-contract note (F7), and which Run the Orca terminal is bound to. No tests were run.


## Blind calibration (confidence-calibrator, sonnet slot claude-gw-tier1b, formation context stripped)

calibrator_model_class: sonnet
citation_grounding: 0.92
coverage_completeness: 0.85
deviation_classification_clarity: 0.78
risk_surface_coverage: 0.85
recommendation_actionability: 0.88
calibrated_confidence: 0.86
