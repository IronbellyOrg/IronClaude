# Codegraph grounding (workflow run for TASK-WF-remediationSourc-20261221-002142)

## Run state

- index_state: fresh (codegraph_status: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-21T00:23:00Z (the status call of this run; the time is the session clock at the call, not a separate date command)
- worktree_root: the checkout this package lives in
- projectPath: the same path, passed on every call
- access: mcp (lookup tools listed)
- tokens: none for this run; the earlier impact run noted `graph:unresolved` for test rows kept at definition-line level

## Resolved symbols

- `_problems` (function): tests/cli/test_pragmatic_helper.py:51, signature `(text: str) -> list[str]`; the one definition with that exact name
- `build_helper` (function): src/superclaude/cli/pragmatic_helper.py:38
- `_assert_helper_delivery` (function): tests/hooks/test_pragmatic_subagent.py:57, signature `(result: subprocess.CompletedProcess[str]) -> None`
- Files named by the source and read in this run: src/superclaude/output-styles/pragmatic.md, src/superclaude/output-styles/pragmatic-helper.md, src/superclaude/cli/pragmatic_helper.py, tests/cli/test_pragmatic_helper.py, tests/commands/test_pragmatic_plain_english.py, tests/hooks/test_pragmatic_subagent.py, src/superclaude/cli/sweep/ask_format.py

## Dependents

- `_problems`: three direct callers, all tests in tests/cli/test_pragmatic_helper.py (`test_checked_in_helper_is_fit_to_ship` line 75, `test_one_changed_character_in_the_paragraph_is_caught` line 90, `test_padding_past_the_cap_is_caught` line 101); no production dependents; call sites were not confirmed (rows are definition-line leads; the caller names are real test functions read in this run)
- `build_helper`: callers `main` (src/superclaude/cli/pragmatic_helper.py:72) and four tests in tests/cli/test_pragmatic_helper.py (lines 83, 127, 132, 151); the fix does not change it
- `_assert_helper_delivery`: used by `test_hook_sends_the_helper_style_inline` and by `test_the_assertions_fail_when_the_hook_reads_the_full_style` in tests/hooks/test_pragmatic_subagent.py (read in this run); the second test expects an `AssertionError`, which the existing length check still raises for the full style

## Pre-check

Checked by Read, Grep and the codegraph rows above (advisory; it changes neither the plan nor its status):

- Files the tasks name all exist: src/superclaude/output-styles/pragmatic.md, src/superclaude/output-styles/pragmatic-helper.md, src/superclaude/cli/pragmatic_helper.py, src/superclaude/cli/sweep/ask_format.py, tests/cli/test_pragmatic_helper.py, tests/commands/test_pragmatic_plain_english.py, tests/hooks/test_pragmatic_subagent.py.
- Symbols resolve: `_problems` (tests/cli/test_pragmatic_helper.py:51), `_assert_helper_delivery` (tests/hooks/test_pragmatic_subagent.py:57), `build_helper` (src/superclaude/cli/pragmatic_helper.py:38), `_text` and `_in_order` (tests/commands/test_pragmatic_plain_english.py, read lines 60-70).
- Quoted text in the tasks matches the live files: every trim old text and the line 132 sentence were matched byte for byte against pragmatic.md by a read-only script in the troubleshoot run (each occurs once); the line 316 text occurs once in pragmatic.md and once in the helper.
- Dependents named by a task: `_problems` callers (Task 4 changes `_problems`; its three callers are listed in the task body); `_assert_helper_delivery` callers (Task 6 names the one that expects an AssertionError).
- Dependents no task names: `test_hook_sends_the_helper_style_inline` (calls `_assert_helper_delivery`; it only gains the new assertion and passes once Task 2 is done) and `main` and four tests of `build_helper` (it is not changed).
- Count: 6 tasks, 4 phases, 0 missing files, 0 unresolved symbols, 2 unnamed dependents (both unaffected).
