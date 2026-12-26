151cbb21c11a7254d1eefff3778f49aa4aa66d9f tree=617c228fa39bd101097f0990b52e31d1422a1fbf review=r1-1
Earlier blocking findings: none (first review), so there are no status lines.

All paths below are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1666/`.

AC marks:

- **T5.AC1: met.** The test file was run before the functions existed and failed for that reason.
  - Citation: `T5.AC1@.dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-145800/artifacts/t5-test-1.md:100` ("13 failed, 88 passed", every failure an `AttributeError` for a missing function or class).
  - The later passing run is at `.dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-145800/artifacts/t5-test-2.md:8` ("101 passed").
  - I recomputed the sha256 of the three raw logs and they match the artifact headers. My own rerun of the plan's test command gave 101 passed.
- **T5.AC2: met.**
  - Helper file two folders below `subagents/` is found: `T5.AC2@.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:39`, code at `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:334`.
  - A start call naming a helper id with no file raises `MissingHelper`: `T5.AC2@.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:46`, code at `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:358`.
- **T5.AC3: met.** A helper started by another helper carries that helper's id as `parent`: `T5.AC3@.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:66`, code at `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:361`.
- **T5.AC4: met.**
  - No start call gives `parent == "unlinked"`: `T5.AC4@.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:86`, code at `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:364`.
  - No reply gives `status == "no_replies"` and four zero sums: `T5.AC4@.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:93`, code at `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:374`.
- **T5.AC5: met.** The test loads the issue 1674 schema by file path with `importlib.util`, compares the keys to `USAGE_FIELDS` in order, and checks every field other than `stage`, `role` and `packet` is filled.
  - Citation: `T5.AC5@.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:100`.
  - The schema path at `.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:11` resolves to `.dev/eval-workspaces/exp-finding-followups/schema.py:27`, where `USAGE_FIELDS` is defined.
  - The mapping is at `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:381`.
- **T5.AC6: met.** The issue 1674 folder is unchanged.
  - Citation: `T5.AC6@.dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-145800/artifacts/t5-followups-unchanged.md:8` (only the `end-of-output` marker printed).
  - The base commit `c57711dc096df99de97d244d1fec6350571afdf8` is the first output line at `.dev/tasks/to-do/TASK-WF-plan01SessionRea-20261226-145800/artifacts/t1-baseline.md:8`.
  - I reran both git commands against that commit and both printed nothing.
- **T5.AC7: met.** `is_review` is true for `reflect-reviewer` and for a `general-purpose` call whose `name` holds `review`, and false for a plain lookup call.
  - Citations: `T5.AC7@.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:115`, `:116` and `:118`.
  - The code is at `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:345`.

Findings: none. No finding lines are written.

Constraint checks, all clean:
- **Scope:** `git status --short` lists only paths under the allowed folders or in the baseline.
- **Imports:** the only new import is `datetime` from the standard library (`.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:10`).
- **Calls out:** the added code makes no network or model call.
- **Message text:** the `MissingHelper` message holds the helper id only, and the test at `.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:54` checks the planted marker is absent from it.

Not checked: I did not run the new functions against real session files under `~/.claude/projects/`, because no criterion of this task asks for it. The risk is that a real start call pointing at a deleted helper file makes `helper_calls` raise `MissingHelper` for the whole session. That is what the brief specifies, but it will surface in the later real-file task.