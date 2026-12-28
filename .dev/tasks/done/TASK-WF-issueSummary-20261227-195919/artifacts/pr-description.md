## Summary

Part 3 of 4 of the audit clean-up of the small Python packages: the rest of `superclaude.pm_agent`.

- **Error memory lookup:** only a record with a solution is reported as a known solution; an error that was only recorded no longer is.
- **Mistake documents:** the file name made from `test_name` can no longer leave the mistakes folder. A changed name gets `~` and a short hash.
- **Behaviour change:** `ReflexionPattern()` creates no folders until it records, and timestamps and file dates are now UTC.
- **Unused code:** `ConfidenceChecker._has_existing_patterns` and `_has_clear_path` are removed. The class descriptions now say the checks read what the caller supplies.

This part removes, moves or merges no file.

Refs IronbellyOrg/IronClaude#1776

Open this with `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, base `integration`.

## Findings, one line each

Part 1 (pull request 2035):

- C-0704: fixed (89f860c99b)
- C-0707: fixed (89f860c99b)
- C-0708: fixed (89f860c99b)
- C-0004: fixed (89f860c99b)
- C-1163: fixed (89f860c99b)
- C-0737: fixed (89f860c99b)
- C-0992: not a defect; the statement itself reads "No forbidden src/superclaude read or run instruction found in the refs that were checked"
- C-1002: not a defect; the statement itself reads "No secrets were found"

Part 2 (pull request 2042):

- C-0741: fixed (ae5ee2a2fb)
- C-0742: fixed (ae5ee2a2fb)
- C-0743: fixed (ae5ee2a2fb)
- C-0744: fixed (ae5ee2a2fb)
- C-0745: fixed (ae5ee2a2fb)
- C-0746: fixed (ae5ee2a2fb)
- C-0740: not a defect since pull request 1993; `src/superclaude/execution/__init__.py:14` at 38aa6cdf41 passes `current_branch`
- C-1221: open: removal waits for the owner's decision that the old execution engine is retired
- C-1222: open: removal waits for the owner's decision that the old execution engine is retired
- C-0870: open: removal waits for the owner's decision that the old execution engine is retired

Part 3 (this pull request):

- C-0756: two unused helpers removed and the docstrings corrected (commit: pending). `SelfCheckProtocol.HALLUCINATION_RED_FLAGS` is kept, not fixed: it is public through the `superclaude` import and outside code could read it
- C-0757: fixed (commit: pending)
- C-0758: fixed (commit: pending)
- C-0871: fixed for `pm_agent` only (commit: pending)
- C-0873: fixed for `pm_agent` only (commit: pending)

Part 4 (`contracts/` and `tools/arch_lint.py`):

- C-0738: known note: planned in part 4
- C-0739: known note: planned in part 4
- C-0846: known note: planned in part 4
- C-0847: known note: planned in part 4

## Known notes

- `execution/reflection.py` and `execution/self_correction.py` still create folders on construction and use local time.
- Synthetic example rows in the memory documents still show timestamps without a zone.
- On a disk that ignores letter case, two test names differing only in case still share one mistake document, as before.
- No test checks that a `test_name` that is not text still records, beyond the number used in the file name test.
- The issue allows the outcomes "fixed", "not a defect" or "follow-up issue". The "open" and "known note" lines and the kept list are a departure: no follow-up issues are filed.

## Files outside the issue's per-file list

- `docs/user-guide/memory-system.md`: described the old lookup, folder creation, local time and raw file names.
- `docs/memory/README.md`: said the first matching row is returned.
- `docs/memory/pm_context.md`: said the first stored row is returned.
- `docs/memory/token_efficiency_validation.md`: said the first stored row is returned.
- `docs/mcp/mcp-integration-policy.md`: said the first stored row is returned.
- `docs/reference/pm-agent-autonomous-reflection.md`: said the first match is returned, possibly without a solution.

## Checks

- `uv run pytest tests/unit tests/integration -q`: 1628 passed, 1 skipped.
- `make lint` and `make sync-dev && make verify-sync` pass; `import superclaude` prints 6.5.0, the version in `pyproject.toml`.
- The new tests for unsolved records, the folders, the file names and the UTC time failed before the change and pass after it. The test for a stored line that is not an object is a regression guard: it also passes on the old code.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
