# Notes for the pull request text: issue 1775, part 01 remainder

Refs IronbellyOrg/IronClaude#1775 (parts 01 and 02)

No closing word (Fixes, Closes, Resolves) is used with the issue number, because the issue has more parts.

## What this part is

The Orca program is installed as `orca` on some machines and as `orca-ide` on others. The last text places that named only `orca` now name both. Only message text, comments, documents and tests of text changed. No condition of any guard changed and no refusal verdict changed: every call that was refused is still refused, and every call that was allowed is still allowed.

## What changed in each of the nine files

1. `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`: line 53, the list of words a worker's completion message may not hold, gains `orca-ide` right after `orca`.
2. `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh` (the hook that refuses creating an Orca worktree without an agent): the first line of its refusal text names `orca worktree create` (or `orca-ide worktree create`); the second line, the `Use:` line, says the same words hold after `orca-ide` where that is the program name; the header comment states the rule for both names. The condition line and the scanner are byte for byte unchanged.
3. `plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh`: a byte copy of the changed script (checked with `cmp`, exit 0; both files are executable).
4. `src/superclaude/hooks/scripts/worker-stop-guard.sh` (the guard that runs when a worker session tries to stop): its limit comment, the one that starts with `shortcut:`, also names an `orca` that answers its pages slowly as a case that leaves no call for `orca-ide`. Comment only.
5. `docs/user-guide/freshness-hooks.md`: the worktree hook entry names both program names; the stop guard entry says script version 4 and that the guard asks the program found as `orca` first and, when that is absent or shows no open task, as `orca-ide`.
6. `docs/designs/sc-issue-launch-level-hook.md`: line 178, rule Escape, writes the program word as `orca` or `orca-ide`, as the guard's own case does.
7. `tests/hooks/test_require_orca_worktree_agent.py`: the expected refusal text `BLOCK_MESSAGE` holds the two new lines.
8. `tests/issue_pipeline/test_brief.py`: one new test, `test_the_report_line_names_both_orca_program_names`, asserts that the `Report:` line of a built brief holds `none of the words orca, orca-ide, tmux,`.
9. `tests/hooks/test_worker_stop_guard_identity.py`: `test_script_states_the_limit_of_asking_orca_first` also looks for the words `answers its pages slowly`; `test_neither_showing_an_open_task_keeps_the_result_of_orca` gains the line `assert calls[IDE] == [ARGS_FIRST]`.

## Tests, before and after

- Before any text changed (three test files, `./artifacts/t1-red.md`): 99 failed, 291 passed. The 99 are the three tests that compare with `BLOCK_MESSAGE` (30, 52 and 1 cases), the 15 cases of the new brief test and `test_script_states_the_limit_of_asking_orca_first`. The added assert on the second program passed at once, because that behaviour exists since part 02.
- After the changes (five test files, `./artifacts/t2-green.md`): 438 passed.
- `make sync-dev`, `make verify-sync` and `make lint` exit 0, and the format check reports no file to change (`./artifacts/t3-checks.md`).

## The one changed expected text

`BLOCK_MESSAGE` in `tests/hooks/test_require_orca_worktree_agent.py` is the only existing expected value that changed. It is a pin of the refusal text, not of a verdict. No entry of the `BLOCKED` and `ALLOWED` tables of that file changed, and no refusal verdict changed.

## Versions

The worktree hook has no version line, so none was raised. The stop guard stays at version 4: only a comment changed there.

## The plugin copy

The plugin copy is a byte copy of the source script. The test that pins it, `test_require_orca_worktree_agent_script_is_packaged_listed_and_mirrored` in the test file under `tests/cli/`, is run by the coordinator, because the building session's launch guard refuses every shell command that holds that file's name.

## When a machine gets the new scripts

A machine gets the new hook scripts only when its hooks are installed again. That is a person's step; nothing in this change installs anything.

## A follow-up of part 02 fixed here

Line 97 of `docs/user-guide/freshness-hooks.md` still said stop guard script version 3 and named only `orca`. It was a follow-up of part 02 and is fixed here on the coordinator's rule: "If part 02 touches those files anyway, fix those lines there and say so in the pull request text".

## Not changed, listed as follow-up (no issue created)

- Old release records under `docs/testing/` quote the former refusal text; they are records of past runs.
- Five other places name only `orca worktree create`: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` line 296, `docs/developer-guide/technical-architecture.md` line 83, `src/superclaude/core/CLAUDE.md` line 62, `src/superclaude/skills/ccsession-tag/README.md` line 429, `src/superclaude/cli/install_hooks.py` line 81.
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` has no sentence of forbidden message words; nothing is added there.

## Build record

- The evidence files were saved with the owner name the plan Constraints quote, `TASK-WF-part01RemainderS-20261226-230048` (the first, archived package). The owner is only the name of the git-ignored folder that keeps the raw output.
