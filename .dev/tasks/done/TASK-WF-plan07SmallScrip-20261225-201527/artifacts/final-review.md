review: FINAL of the archive gate, fresh reviewer, 2026-12-25

pass

Final review of the 1822 package (`TASK-WF-plan07SmallScrip-20261225-201527`): no blocking defect at the end state. Paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1775`; `art/` stands for `.dev/tasks/to-do/TASK-WF-plan07SmallScrip-20261225-201527/artifacts/`.

**Task 1**
- T1.AC1 met: `tests/skills/test_sc_recommend_routing_contract.py:433`; `tests/hooks/test_ask_format_check.py:730`, `:736`, `:762`, `:769`; `tests/hooks/test_ic_launcher_args.py:24`, `:45`. Lint: `art/t4-sync.log:461` ("All checks passed!", whole repo, end state).
- T1.AC2 met: `art/t1-red.log:177-182`, exactly 5 failures (reminder as JSON, two plain task commands, changed verdict, `ic` text test).
- T1.AC3 met: `art/t1-red.log:121-129` and `:131-134` pass; earlier tests pass (for example `:90`); `:182` reads "5 failed, 120 passed".
- T1.AC4 met: `git diff HEAD --numstat` gives 54 added, 0 removed and 25 added, 0 removed for the two existing test files; `tests/hooks/test_ic_launcher_args.py:1` is new (untracked).
- T1.AC5 met: `tests/hooks/test_ask_format_check.py:144`, `tests/skills/test_sc_recommend_routing_contract.py:442`, `tests/hooks/test_ic_launcher_args.py:59` (each a temporary HOME).

**Task 2**
- T2.AC1 met: `art/t2-tests.log:45` (28 passed), new test at `:37`; again at `art/t4-acceptance.log:37`.
- T2.AC2 met: `art/t4-acceptance.log:34-36` (the non-matching payloads and the not-JSON input print nothing).
- T2.AC3 met: `src/superclaude/hooks/scripts/sc-recommend-phase0.sh:40-104`; the diff changes only the comment (lines 12-13, 39) and the command on line 40, no line between the tags.
- T2.AC4 met: `art/t2-hook-installer-tests.log:74` (57 passed); the file has no diff.
- T2.AC5 met: `src/superclaude/hooks/hooks.json:140`, unchanged.

**Task 3**
- T3.AC1 met: `art/t3-tests.log:70` (53 passed: 5 new, 48 in `tests/cli/test_ic_launcher.py`, which has no diff).
- T3.AC2 met: `art/t3-tests.log:11-14`; `art/t4-acceptance.log:131-134`.
- T3.AC3 met: `src/superclaude/scripts/ic:128` and `:130`; numstat 2 added, 2 removed.
- T3.AC4 met: `src/superclaude/cli/ic.py:13`, unchanged.

**Task 4**
- T4.AC1 met: `art/t4-ask-tests.log:109` (92 passed); `art/t4-acceptance.log:118-119`.
- T4.AC2 met: `art/t1-red.log:90`, `:128-129` and `art/t4-acceptance.log:90`, `:128-129`.
- T4.AC3 met: the only hunk is at `src/superclaude/hooks/scripts/ask-format-check.sh:268-275`; lines 116-150 have no change.
- T4.AC4 met: `art/t4-sync.log:10` (sync-dev exit 0), `:456-458` (verify-sync, 0 errors, PASS), `:461-462` (lint, exit 0); `art/t4-acceptance.log:351` (334 passed, all seven named files present).
- T4.AC5 met: `git status --porcelain` shows exactly the six named files under `src/` and `tests/`, nothing under `plugins/`.
- T4.AC6 met: `src/superclaude/hooks/hooks.json:130`, unchanged.

**Constraints at the end state:** all that are due hold.
- The raw test at `src/superclaude/hooks/scripts/ask-format-check.sh:130-135` is unchanged.
- The new condition at `:275` skips only what the plan allows: no quote, no backslash, no `--question`, and `ask` only after `t`.
- Both hooks still end with exit 0 (`src/superclaude/hooks/scripts/sc-recommend-phase0.sh:106`).
- The two existing test files have zero removed lines; `hooks.json`, `cli/ic.py` and `tests/cli/test_ic_launcher.py` have no diff.

**Saved prompts:** line 1 of each `prompt-1-1.md` equals the ledger start sha (T1 `0be05d42`, T2 `f5f26be0`, T3 `5be7ff40`, T4 `76726691`). In all four, the opening line, the seven slot labels in order, and every line from "Do not trust the implementer's report." to the end are byte-identical to the template at `/home/coder/.claude/skills/sc-implement-protocol/refs/qa.md:322-351`. No notes files and no superseded-prompts folder exist.

**Issues:** none.

**Notes (not issues):**
- `art/t2-hook-installer-tests.log` and `art/t4-acceptance.log` were run by the coordinator, not the worker, as `art/t2-run-note.md:4` and `art/t4-run-note.md:5` say.
- No separate log of the Task 1 ruff run exists; the end-state lint at `art/t4-sync.log:461` covers it.

**Not checked:**
- I ran no test, so every pass rests on the saved logs.
- Nothing was run on bash older than 4.4, and no live Claude Code session showed the reminder reaching the model (both are written limits in the plan).
- The full `make test` run, the commit and the pull request text are not yet due.
- Delivery: the launch-level guard (the hook that keeps this session from messaging other agents) refused my SendMessage to team-lead, so this result is returned only as this final message.
