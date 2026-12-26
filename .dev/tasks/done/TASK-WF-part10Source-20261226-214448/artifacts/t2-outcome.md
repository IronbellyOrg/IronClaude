# Task 2 outcome: the unused prompt policy module

## Audit statements

- C-1217: removed. `src/superclaude/cli/prompt_policy.py` is deleted. The saved searches before the change (`./artifacts/t2-refs-before-module.md`, `./artifacts/t2-refs-before-loader.md`, `./artifacts/t2-refs-before-constant.md`) show that nothing imported the module except its own test.
- C-0585: removed with it. The module read the policy file when it was imported and kept the text in the constant `BASH_INSPECTION_POLICY`; with the module gone, nothing reads a file at import any more.
- C-0230: settled by the same removal. The test `tests/cli/test_bash_inspection_policy.py` now reads `src/superclaude/core/BASH_INSPECTION_POLICY.md` directly (UTF-8, stripped, as the loader did). The one assertion removed is `policy == BASH_INSPECTION_POLICY`, which compared the loader with its own constant; every other assertion of the three tests stays.

## Every hit and what happened to it

- `src/superclaude/cli/prompt_policy.py:5`, `:8`, `:17`: the file is deleted.
- `tests/cli/test_bash_inspection_policy.py:8-11`, `:18`, `:20`, `:41`: updated (import removed, the text is read from the policy file).
- `PROJECT_INDEX.json:93`: the name `"prompt_policy.py"` is removed from the list `other_files`; nothing else in the file changed.
- Python hits that only name the file `BASH_INSPECTION_POLICY.md` as text (`src/superclaude/cli/install_core.py:17`, `tests/core/test_claude_md_routing_block.py:57`, `tests/hooks/test_freshness_subagent_start_policy.py:16`, `:123`, `:186`, `tests/unit/test_cli_install.py:107`, and the remaining lines of the changed test) are not uses of the deleted constant and stay.

## Checks

- Searches and small checks after the change: `./artifacts/t2-refs-after.md` (both name searches print nothing, exit code 1; the module shows as deleted; `PROJECT_INDEX.json` parses; lint passes).
- Tests: `./artifacts/t2-tests.md` (3 passed, temporary HOME).

## Not checked

- Whether a tool outside this repository reads `PROJECT_INDEX.json`.
