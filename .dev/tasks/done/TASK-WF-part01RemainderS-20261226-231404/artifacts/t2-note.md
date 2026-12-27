# Task 2: the template, the worktree hook text with its plugin copy, and the stop guard comment

## Checks run after the changes

- `cmp src/superclaude/hooks/scripts/require-orca-worktree-agent.sh plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh`: exit 0 (the two files are byte for byte the same).
- `test -x` on the source script: exit 0. `test -x` on the plugin copy: exit 0. Both are executable.
- `bash -n src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`: exit 0.
- `bash -n src/superclaude/hooks/scripts/worker-stop-guard.sh`: exit 0.
- Line 10 of the stop guard reads `# worker-stop-guard-version: 4`.
- The five test files of the acceptance criterion: `438 passed`, saved as `./artifacts/t2-green.md`.

## The test the coordinator runs

The test `test_require_orca_worktree_agent_script_is_packaged_listed_and_mirrored`, in the test file under `tests/cli/` that pins the plugin copy, was not run by the builder: the launch guard of the building session refuses every shell command that holds that file's name. The coordinator runs it. Byte equality of the two scripts is shown by the `cmp` result above.

## Where the worktree hook changed (old-side line numbers, the file before this task)

- Lines 4 and 5 (header): now three lines; the hook blocks `orca worktree create` or `orca-ide worktree create` without `--agent`.
- Line 30 (header): the command word is `orca` or `orca-ide` (or a path ending in either).
- Line 37 (header, the not-blocked examples of lines 35 to 37): one sentence added, the same examples hold when the program name is `orca-ide`.
- Lines 352 and 353 (the refusal text): the two lines given in Task 1.
- Line 349, `[ "$WORD" = "orca" ] || exit 0`, is unchanged, and so is the scanner (old lines 74 to 340). The header grew by two lines, so line 349 now stands at line 351 of the new file.

The diff is saved as `./artifacts/t2-hook-diff.md`.

## Where the stop guard changed (old-side line numbers)

- Line 151 only, inside the comment block of lines 146 to 153: it is now two lines and names an `orca` that answers its pages slowly as a second case that leaves no call for `orca-ide`. The words `answers its pages slowly` stand on one comment line; the line that holds `shortcut:` still holds `orca-ide`.

## The template

- `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, line 53: the word `orca-ide, ` was added after `orca, ` in the list of words. Nothing else changed.

## Notes

- The evidence was saved with the owner name the plan Constraints quote, `TASK-WF-part01RemainderS-20261226-230048`.
- No file under `.claude/` was written by this task; the development copies are refreshed in Task 3 by `make sync-dev`.
