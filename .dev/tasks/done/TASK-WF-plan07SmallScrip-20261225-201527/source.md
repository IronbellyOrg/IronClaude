# Sub-issue 07 of issue 1775: Three small scripts do their job in common settings

## In plain words

Background: Three small scripts fail in common settings: a reminder never reaches the model, a launcher fails on old versions of bash, and a check starts Python for commands that cannot hold a question.

What each answer does: No answer needed.

Risks: The old-bash fault cannot be shown on a current machine, so that part is checked by reading the text and by a run on current bash only.

## Issue text

Parent: issue 1775 (the audit follow-up on the hook scripts). Deliverable D7 of `.dev/issues/1775/design-spec.md`. Hook paths are under `src/superclaude/hooks/scripts/` unless a full path is shown.

- **Delivers:** the reminder is seen, the launcher starts on old bash, and plain Orca task commands start no Python.
- **Findings:** C-0703, C-0709, C-0748 (FR-13, FR-14, FR-15).
- **Files:** `sc-recommend-phase0.sh`, `src/superclaude/scripts/ic`, `ask-format-check.sh`, `tests/skills/test_sc_recommend_routing_contract.py`, `tests/hooks/test_ask_format_check.py`, and one small new test file for `ic` (placed under `tests/hooks/`, it needs no extra permission). None of these scripts has a plugin copy.
- **Extra files:**
  - `tests/skills/test_sc_recommend_routing_contract.py`: holds the existing test of the reminder.
- **What changes:**
  - The reminder text is wrapped with `jq` as `hookSpecificOutput.additionalContext`, and the header comment is corrected.
  - `ic` uses `${claude_args[@]+"${claude_args[@]}"}` in both start lines.
  - In the ask check, the condition at `ask-format-check.sh:271-274` skips Python only when the parsed text holds no quote and no backslash, no `ask` that does not follow a `t`, and no `--question`. The raw test at line 132 stays unchanged.
- **Failing-first tests:**
  - The reminder output parses as JSON, names `PreToolUse`, and is under 10,000 characters.
  - `orca orchestration task-list --json` and `orca orchestration task-create --title x`, with a fake `superclaude` on the path, do not call it.
  - For `ic`, a text test requires the safe form. Bash 4.4 and later does not show the fault, so the pull request says it was not run on old bash. A second test runs `ic` against a fake `claude` and checks the exact arguments with none and with two forwarded.
- **Tests that must pass before and after:** `ask` after a space, tab, line break or quote starts the checker. Any command with `--question` starts it. `task-show --ques"tion" 'x'` still starts it. Every command that holds an `orchestration ask` gets the same result from the ask check.
- **Acceptance check:** the named test files pass with no edit to an existing expected verdict.
- **Needs first:** nothing. Tell issue 1697 first, because it also names the reminder script. **Parallel with:** all except D12. **Estimate:** 2.5 hours.
- **Stop and ask:** none.

## Rules that apply to this sub-issue

- No change may make a guard refuse less. If one seems needed, stop and ask.
- Each test of new behaviour is run and seen to fail before the fix.
- Tests start hook scripts only with a temporary home folder and made-up input.
- No test is deleted, loosened or skipped to let a change through.
- Only the files named above change. A further file needs a new line under "Extra files" first.
- No installed hook and no real settings file is touched, and nothing under `.claude/` is staged.
- `make sync-dev`, `make verify-sync`, `make lint` and the named tests must pass before the commit.
- The pull request lists one outcome per finding number, the tests run with before and after results, and every verdict that changed. Its body names this sub-issue on one line with "Refs".

## Revision 1

- Replaces package: TASK-WF-plan07SmallScrip-20261225-195313 (archived under .dev/tasks/archive/TASK-WF-plan07SmallScrip-20261225-195313/)
- Review report: .dev/reflect/pre-plan07SmallScrip-20261225195911/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan07SmallScrip-20261225-200801 (archived under .dev/tasks/archive/TASK-WF-plan07SmallScrip-20261225-200801/)
- Review report: .dev/reflect/rereview-plan07SmallScrip-20261225-2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-plan07SmallScrip-20261225-201234 (archived under .dev/tasks/archive/TASK-WF-plan07SmallScrip-20261225-201234/)
- Review report: .dev/reflect/rereview-plan07SmallScrip-20261225-3/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
