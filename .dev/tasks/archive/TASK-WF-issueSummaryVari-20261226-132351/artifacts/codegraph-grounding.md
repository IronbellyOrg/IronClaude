# Codegraph grounding: TASK-WF-issueSummaryVari-20261226-132351

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-26T12:52:30Z)
- checked_at: 2026-12-26T13:23:51Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1930
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1930
- access mode: MCP tools (`codegraph_status`, `codegraph_callers`), then Grep and Read of each site
- graph tokens: none

## Resolved symbols

All in `src/superclaude/cli/review/handoff/safety.py` (read in full, 197 lines, head 311c111e6):

- `MAX_PASSES = 3` (line 28), `KEY_DENY_WORDS` (lines 30-37), `EXTRA_PATTERNS` (lines 41-63, six entries)
- `_PATTERNS` (lines 67-69): the shared list without `private_key`, flag `True`, then `EXTRA_PATTERNS`, flag `False`
- `_value_part` (line 94), `_is_placeholder` (line 102), `_find_spans` (line 107, reads the module global `_PATTERNS`), `_cut` (line 123)
- `_redact` (line 136): today's cleaner, up to `MAX_PASSES` scans, then `UNSCANNABLE_MARKER` when spans remain
- `redact_text` (line 152, calls `_redact` at line 156), `_walk` (line 159, calls `_redact` at line 161), `scan_json_line` (line 183, calls `_redact` at line 195)
- Shared lists: `_SECRET_PATTERNS` and `_PLACEHOLDER_PATTERNS` (lines 52-62) in `src/superclaude/cli/audit/credential_scanner.py`

## Dependents

- Callers of `_redact` in `safety.py` (codegraph, 3 found, each call site read): `redact_text`, `_walk`, `scan_json_line`. No file outside `safety.py` calls `safety._redact` (Grep over `src/` and `tests/`; `assemble.py` and `publish.py` have their own functions of that name).
- Callers of `redact_text` in product code (codegraph 35 rows, the product rows confirmed by Grep and Read): `accept.py:246` (`has_secret`), `assemble.py:54`, `engine.py:314` and `:355`, `eval/runner.py:116` and `:1157`, `facts.py:122`, `intake.py:381` and `:387`, `publish.py:120` and `:669`, `handoff_cmd.py:195`, `:209` and `:580`. `scan_json_line`: `intake.py:393`. `has_secret`: `handoff_cmd.py:1350`.
- Readers of `safety._PATTERNS`: `src/superclaude/cli/review/handoff/policy.py:68` (pattern names in the policy record); `tests/review/test_review_handoff_no_secret_files.py:35` (the guard test over the raw text of the handoff test files); `tests/review/test_review_handoff_safety.py:64` (name set) and `:160` (adds a "stuck" pattern by `monkeypatch`, which works only because `_find_spans` reads the global `_PATTERNS`); `tests/review/test_review_handoff_policy.py:93-102` (replaces `_PATTERNS` by `monkeypatch`).
- Tests that count scans of today's cleaner: `tests/review/test_review_handoff_safety.py:157-167` (`MAX_PASSES + 1` calls of `_find_spans`). It keeps its count when today's cleaner runs again only after the last pass replaced something.
- Not a caller of this module: a script under `.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/size-probe.py` imports `redact_text`; it is evidence of another task and is not run by any test.

## Pre-check

Advisory, 2026-12-26, no new readiness check.

- Files named by the tasks: all exist (`safety.py`, `policy.py`, the six test files under `tests/review/`, `tests/skills/test_handoff_protocol_skill.py`, the three brief files, `freeze.py`, `eval/runner.py`, `handoff_cmd.py`, and the caller files of Task 3).
- Symbols and lines confirmed by Grep and Read at head 311c111e6: the test functions at `test_review_handoff_accept.py:394`, `test_review_handoff_cmd.py:334`, `test_review_handoff_eval_runner.py:682` and `:704`, `test_review_handoff_publish.py:269`, `test_review_handoff_intake.py:389`, `test_review_handoff_safety.py:63`, `:106`, `:157` and `:238`, `test_handoff_protocol_skill.py:489`; the brief lines 49, 41 and 39; `policy.py:65-74`.
- Dependents of the touched symbols that no task names: none in product code. The three internal callers of `_redact` and the three readers of `_PATTERNS` that must see the new pattern are all named in Task 2 or Task 1.
- Related test folders against the in-memory design (`tests/review`, `tests/audit`, `tests/skills/test_closeout_protocol.py`, `tests/skills/test_handoff_protocol_skill.py`; the pattern list `_PATTERNS` untouched, the last pass and the widened key word list installed): 5388 passed, 3 skipped, 0 failed, in 727 seconds. In the 727,253 cleaner calls of that run the last pass found no match and no call had fewer hits than today's cleaner, so no existing test text holds one of the new forms. The edits of `policy.py:68` and of the guard test loop were not part of that run.
- Count: 4 tasks checked, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
