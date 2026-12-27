# Issue 1775, part 11: delete `clean_command_names.py`

Refs IronbellyOrg/IronClaude#1775 (part 11). Owner decision (via /sc:decide, 2026-12-27): delete `clean_command_names.py`.

## Problem

`src/superclaude/scripts/clean_command_names.py` is a tool that cannot run and has no user. Findings C-0775, C-0776, C-1237, C-0232.

## Reference search (2026-12-27, origin/integration 1fb9fea4f7, tracked files outside `.dev/`)

Command: `git grep -nIE 'clean_command_names|clean-command-names|clean_command' -- . ':(exclude).dev'`

| Hit | Living reference to the tool |
|---|---|
| `src/superclaude/scripts/README.md:7` | yes, its list line |
| `src/superclaude/scripts/clean_command_names.py:10` | yes, the file itself |
| `tests/unit/test_cli_install.py:156` | yes, the list of files the package must hold |
| `src/superclaude/cli/dev_archive/cli.py:564` (`clean_command`) | no, an unrelated function |
| `tests/worktree_cleanup/test_runner.py:1353` | no, an unrelated test name |

No loader runs every file of that folder; `Makefile:130-131` copies only `session-init.sh`. The installer's retire step covers commands, skills and agents only, so it needs no entry. The plugin copy named in the old sub-issue text was removed by issue 1786.

## Required change

- Delete `src/superclaude/scripts/clean_command_names.py`.
- Remove its line in `src/superclaude/scripts/README.md`.
- Remove its entry in the `"scripts"` list of `tests/unit/test_cli_install.py`.
- One test, failing first: the package's scripts folder does not hold the file.

Only these three files change. No guard, hook or check changes. The reference search afterwards shows only the two unrelated hits and the new test.
