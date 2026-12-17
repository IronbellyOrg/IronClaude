# Draft notes

Leave a list empty (write "None") when there is nothing to report. The orchestrator asks the user one question only when either list has an item.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). -->

- Codebase pass (Read at HEAD 0dd726d18): `src/superclaude/cli/sweep/models.py:29-42` — `report_folders` resolves a relative folder against the worker's worktree (the docstring names the WC-16 `--report-dir .dev/tdd/auth-1/` example), the pattern Step 1 follows.
- Codebase pass (Read at HEAD 0dd726d18): `src/superclaude/cli/sweep/probes.py:49-60` — `ALLOWED_ORCA` holds exactly 10 read-only call templates (7 verbs, NFR-014), cited as the constraint the fix must not change.
- Codebase pass (Grep + Read at HEAD 0dd726d18): `_publish` is defined at `src/superclaude/cli/sweep/commands.py:153` and called once at `commands.py:275` — the sweep package's single writing function (the description named it without a file).
- Codebase pass (Read at HEAD 0dd726d18): `src/superclaude/cli/sweep/probes.py:1414-1415` — the `outside root` check at lines 1414 (condition) and 1415 (assignment) is what records cause 1's unscanned source.
- Codebase pass (ls tests/sweep/): the folder also holds `conftest.py`, `fixtures/`, `test_report.py`, `test_readonly.py`, `test_cli_registration.py`, `test_git_config_hole.py` beyond the three named test files.
- Command `git rev-parse HEAD`: 0dd726d181a15e4cb2c0cf9e4b9fb0ed0f91cfe6 — confirms the checkout still matches the 0dd726d18 cited in the description.
- Codebase pass: `probes.py:1157-1161` does read `page.hasMore` and sets `state.truncated`, it just never follows the cursor — the "cursor is flagged but not followed" wording in the body.
- Assumption: the severity in Impact Assessment (medium) mirrors the Priority reasoning; the description gives no explicit severity.
- Assumption: Related Issues keeps #706 in the list with its relation marked UNVERIFIED, per the description, while rule 3 asked only for #590, #706, #757, #534 and #339.

## Contradictions

<!-- Each place where the description disagrees with the code, one per line, with path:line evidence. -->

- None
