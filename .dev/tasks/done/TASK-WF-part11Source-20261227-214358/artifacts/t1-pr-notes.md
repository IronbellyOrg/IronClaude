# Part 11: notes for the pull request

Refs IronbellyOrg/IronClaude#1775 (part 11)

## What and why

`src/superclaude/scripts/clean_command_names.py` was a one-time tool that could not run: it looked for a `plugin.json` file that is not where it looked, and nothing ran it. The owner decided to delete it. Its line in `src/superclaude/scripts/README.md` and its entry in the packaged-files list of `tests/unit/test_cli_install.py` are removed, and one test now keeps the file from coming back.

## Findings

- C-0775 (the tool can never run): closed by deleting the file.
- C-0776 (its name pattern covers the whole file): closed by deleting the file.
- C-1237 (stale one-time tool): closed by deleting the file. The plugin copy it also names was already removed by issue 1786.
- C-0232 (shipped with no run path): closed by deleting the file.

## Reference search

Command: `git grep -nIE 'clean_command_names|clean-command-names|clean_command' -- . ':(exclude).dev'`

- Before (`reference-search-before.md`): five lines: the README line, the file's own usage text, the packaged-files list, and two unrelated names (`src/superclaude/cli/dev_archive/cli.py:564`, `tests/worktree_cleanup/test_runner.py:1353`).
- After (`t1-search.md`): the two unrelated names and the new test.

## Tests and checks

- Before the deletion (`t1-red.md`): 1 failed (the new test), 87 passed.
- After (`t1-green.md`): 88 passed.
- `make lint` and the format check pass (`t1-checks.md`).
- `make verify-sync` fails in this checkout on two leftover generated files that are not part of this change (`.claude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md`, `.claude/skills/sc-coordinator-protocol/templates/entry.md`). It passes on a fresh copy of the tracked files (`t1-checks.md`).

No guard, hook or check changed, so no verdict of any guard changed. A script outside this repository that called the deleted file would no longer find it.
