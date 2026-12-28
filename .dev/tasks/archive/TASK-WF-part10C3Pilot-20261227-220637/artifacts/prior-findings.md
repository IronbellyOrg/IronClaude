review: 2 of 4

**Verdict: PASS (with notes).** The three blocking findings from the first review are fixed, and I found no new ones in the changed text. "Plan" means `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part10C3Pilot-20261227-220237/TASK-WF-part10C3Pilot-20261227-220237.md`. Code paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/`.

**F1, the pilot's token ratio read low: resolved.**
- Plan lines 34-35 now use only the first repeat of each method for both the ratio and the forecast, so the second run of the clean case no longer counts.
- They sum only the calls a result row lists, and show failed-attempt tokens separately.
- The code supports this. `ftd/rows.py:75-86` and `ftd/rows.py:130-144` already keep listed calls apart from discarded-attempt tokens, and `ftd/robustness.py:181-185` adds only listed calls. `SPEC.md:207` also wants failed-attempt tokens reported apart.
- The acceptance check at plan line 66 tests both points.

**F2, the scored-run task's check could not pass: resolved.**
- The test helper now writes the pilot report only when it is missing, so the file-time comparison at `tests/test_run.py:406-413` stays unchanged between calls.
- The assertion at `tests/test_run.py:442` may now be narrowed to the scored study's own results folder. The `private` half of that line still holds, because the helper writes only the report.
- I read the other tests in that file and found none that the extra report folder would break. The scorer looks only at `results/*/result.md` and at studies that have a marker (`ftd/score.py:49`, `ftd/score.py:76`).

**F3, a code fix let the pilot be rescored under the same name: resolved.**
- The pilot's input fingerprint (plan line 30) now includes `ftd/*.py`, which holds the reply reader, and `run_pilot.py`.
- The existing runner refuses a saved study whose fingerprint differs (`/home/coder/workspaces/worktrees/IronClaude/issue-1671/src/superclaude/cli/review/decide/eval/runner_supervisor.py:264-267`). This happens before any call.
- Plan line 52 adds the check for changed code.

**New blocking findings:** none.

**Still open, none blocking**
- **F4 (Medium), plan line 36:** the scored run still accepts an out-of-date pilot report, because it compares only model and effort.
- **F5 (Medium), plan line 31:** if no case, including the spare, reaches the disprove step, the forecast counts that step as zero.
- **F6 (Medium), plan line 35:** a half-filled case list still gives a low forecast.
- **F7 (Medium), plan line 31:** the plan still does not say where the near-empty call is stored.
- **F8 (Note), plan line 35:** the time forecast leaves out failed attempts and retry waits, and the plan does not name this as a known limit.
- **F9 (Note), plan line 46:** the expected call counts are still loose.

I ran nothing. I read only the parts of the runner under `src/` and of the scorer that these checks depend on.

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
{"id": "F4", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "is missing, not usable, or was made with another model or effort", "refs": ["P9"], "claim": "The scored run compares only model and effort, so a pilot report made before a prompt or code change is still accepted and its forecast printed."}
{"id": "F5", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "If no disprove call was made, the spare case runs once per method.", "refs": ["P4", "P8"], "claim": "If the spare case also makes no disprove call, the forecast counts the disprove step as zero and nothing marks the report as unusable or says so."}
{"id": "F6", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "times the number of scored cases in the case list (30 when the list holds none)", "refs": ["P8"], "claim": "A half-filled case list gives a low forecast although the specification fixes the number of scored cases at 30."}
{"id": "F7", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "then one near-empty call (the fixed cost) with a fixed one-line prompt", "refs": ["P4"], "claim": "The plan does not name the method, case, repeat and step under which the near-empty call is stored."}
{"id": "F8", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the mean tokens and seconds of the first pilot repeat of each case (listed calls only, F1)", "refs": ["P8"], "claim": "The time forecast leaves out failed attempts and retry waits and the plan does not name this as a known limit."}
{"id": "F9", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "makes 8 calls when the disprove step ran and at most 11 when it did not", "refs": ["P4"], "claim": "The call-count check does not give an exact count for each made-up scenario, such as the disprove step running on only one of the two cases."}
```
