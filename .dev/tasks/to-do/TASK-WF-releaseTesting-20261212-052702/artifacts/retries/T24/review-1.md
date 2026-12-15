# T24 review: tests/cli/test_cli_registration.py (uncommitted diff /tmp/rt-diffs/t24.diff)

Verdict: PASS
Blocking findings: none. Medium findings: none. Notes: 2 (below).

## What I checked

1. Roster against the real CLI. `uv run superclaude --help` lists 19 commands. A direct import of `superclaude.cli.main` gives
   `len(main.commands) == 19` and the sorted names equal the 19 in `EXPECTED_TOP_LEVEL_COMMANDS`. No command is hidden
   (`c.hidden` is False for all). Every registration in `src/superclaude/cli/main.py` is either a `@main.command()` decorator
   (install, install-skill, mcp, update, doctor, version) or an unconditional `main.add_command(...)` at module level
   (lines 559-608: eval, swarm, recommend, init-lite, reflect, issue-watch, issue-pipeline, sweep, contract, asks, review,
   observe, estimate). Nothing is conditional, and a grep of `src/superclaude` found no other `main.add_command` and no
   entry-point plugin loading, so a plain import of `main` sees the full set. The previous set held 9 names; the new one
   holds 19, so exactly ten were added (asks, contract, estimate, issue-pipeline, issue-watch, observe, review, reflect,
   swarm, sweep).
2. Equality assertion. `_assert_top_level_roster` computes `missing = EXPECTED - actual` and `extra = actual - EXPECTED`, and
   fails if either is non-empty. Both directions are covered, and the message names both lists.
   `test_top_level_commands_equal_expected_roster` runs it on the real `main.commands`.
3. Monkeypatched-copy tests.
   - `test_roster_check_fails_on_unlisted_added_command` does `copy.copy(main)`, gives the clone its own `commands` dict,
     adds `zz-unlisted` to the clone, asserts the name is not in the real `main.commands`, and expects the failure message
     to name it as extra.
   - `test_roster_check_fails_on_removed_command` works on `dict(main.commands)` and deletes `version`.
   - Neither touches the real group. I ran the file twice in one interpreter (two `pytest.main` calls) and the roster was
     unchanged afterwards: same 19 command objects (identity compared).
   - Order independence: I ran the removed, added and real-roster tests in reversed order with explicit node ids and with `-k`,
     and all passed. `-p no:randomly` is moot, since no random-order plugin is installed (plugins: anyio, superclaude).
4. Mutations, on a copy in `/tmp/tmp.hAdD9dogl0` (my own mktemp dir). The real file was not edited.
   - Dropped `"version"` from the set: the real-roster test failed with `extra ... ['version']`.
   - Added `"zz-fake"` to the set: the real-roster test failed with `missing ['zz-fake']`.
   - Both failures also tripped the other tests that read the set (the removed-command test and the help smoke), as expected.
5. `--help` smoke additions. The smoke loop iterates `EXPECTED_TOP_LEVEL_COMMANDS - {"eval"}`, so it now covers 18
   commands. All ten new ones exit 0, and each takes about 1-2 ms in-process. The whole file runs in about 0.5 s
   (`10 passed`), and the smoke test itself takes 0.02 s.
6. Tooling: `uv run pytest tests/cli/test_cli_registration.py -q` gives 10 passed.
   `uv run ruff check` gives All checks passed. `uv run ruff format --check` says the file is already formatted.

## Acceptance criteria

- Set lists all 19 top-level commands and the test asserts equality with `main.commands`: met.
- File passes: met.
- Test fails when an unlisted command is added, shown on a copy and never on the real `main`: met.

## Notes (non-blocking)

- Note 1: The module docstring (lines 13-15) still says the roster covers "every pre-existing top-level command ... after the
  `eval` group landed", and the smoke test docstring says "pre-existing commands". Both are now slightly stale, because the
  roster is the full set. Cosmetic only.
- Note 2: The added/removed-command tests exercise the helper on a dict, not the real-roster test itself. That is fine, and
  the mutation runs above show the real-roster test does fail, but the in-repo suite has no direct proof of that
  beyond the helper tests. Not worth changing.

Other files that mention `main.commands` (tests/asks, tests/swarm, tests/observe, tests/cli/test_issue_pipeline_registered.py,
test_contract_keep.py, test_estimate_registered.py) were not run or changed by me and are outside this diff.
