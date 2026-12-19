# Changed files against the allowed list (Task 29)

Listing taken with `git status --short -uall`, `git diff --name-only` and `git diff --cached --name-only` (a read-only helper, `/tmp/sc-implement-review/changed29.py`, ran the three commands and compared the paths with the 35-path allowed list of Task 29, parsed from the plan). Nothing is staged yet: `git diff --cached --name-only` printed no path. The submit step reruns this listing after staging.

| Group | Paths |
|---|---|
| On the allowed list | 35 of 35 (every path of the list changed; Task 23 built no file scan, so `src/superclaude/cli/sweep/probes.py` is not changed and the list has no 36th path) |
| The task package and other `.dev/tasks` paths | 230 (this package, and the archived earlier plan `.dev/tasks/archive/TASK-WF-designSpec-20261217-221551/`) |
| Working files that are never staged | 95 (under `.dev/issues/` and `.dev/brainstorms/`) |
| Under `.claude/` | none changed or staged (`make sync-dev` wrote the gitignored copy only) |
| **Outside all of the above** | **5 paths, explained below** |

## The five paths outside the allowed list

Each is an edit forced by a change the plan requires. Each is a one-purpose edit; the reasons are kept in `./artifacts/allowed-list-differences.md`.

1. `tests/skills/test_issue_protocol.py` (Task 14): the pinned sha256 of the whole launch prompt moved to the new digest, as the pin test requires after the one-sentence change of Task 14. The path was accepted by the Ruling recorded on the ledger line `T14: Ruling:` (the coordinator's relay of the owner's words of 2026-12-18 03:18 UTC).
2. `tests/sweep/test_report.py` (Task 20): the exact `asks[]` item of one existing report test needs the four new keys; one new test of the four keys was added in the same file.
3. `tests/cli/test_install_hooks.py` (Task 25): three installer tests (five cases) hard-code the `Stop` registration list, and a fake source folder lists the hook scripts; both needed the new hook.
4. `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` (Task 29): the release-testing coverage test requires every shipped hook script in one `covers` cell of the catalogue. Row G16 gained `hook:ask-format-check.sh` and its source path.
5. `docs/testing/release/G16-guard-hooks.md` (Task 29): the step file of row G16 gained the matching `#### hook: ask-format-check.sh` entry and the updated hook counts.

Paths 2 to 5 were accepted after the second review by the ledger line `T29: Ruling:` (the coordinator's relay of the owner's words of 2026-12-18 03:18 UTC), which also accepts the three `make test` failures below. They are the same kind of difference as path 1: an edit that the plan's own change forces, with no other way to keep the test green except to drop a requirement.

## Gate outputs (all in this folder)

| Gate | Result | File |
|---|---|---|
| `make sync-dev` | exit 0 | `sync-dev.txt` |
| `make lint` | exit 0 | `lint.txt` |
| `make verify-sync` | exit 0, "All components in sync" | `verify-sync.txt` |
| `uv run python src/superclaude/cli/pragmatic_helper.py --check` | exit 0 | `pragmatic-helper-check.txt` |
| `make test`, first run | exit 2: 41,251 passed, 5 failed, 86 skipped, 8 xfailed | `test-summary-first-run.txt` |
| `make test`, second run (after the last edits of this work) | exit 2: 41,253 passed, 3 failed, 86 skipped, 8 xfailed | `test-summary.txt` (the non-passing lines; the full log is `.dev/issues/1298/gates-test-full-2.txt`, a working file that is never staged) |

The first run had five failures. Two tests of `tests/skills/test_release_testing_coverage.py` failed because of this change (paths 4 and 5 above); after the two edits they pass in the second full run (`test-rerun-of-the-five.txt` and `test-rerun-release-testing.txt` hold the targeted reruns that came first).

The three failures that remain in the second run do not come from this change, and none of them can pass in this environment:
- `tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval` and `::test_ruff_passes_on_real_adapter_module` run `python -m ruff` and the venv has no `ruff` module (`No module named ruff`).
- `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` runs `git add .claude/settings.local.json` in a throwaway repository under `/tmp`, and that call exits 1 on this machine.

Evidence that they do not come from this change: `test-base-tree-three.txt` runs the same three tests on a clean export of the start commit (`git archive HEAD`, none of this work) and all three fail there with the same messages. Installing `ruff` into the venv was not done (an install needs an approval this run does not hold).

So `make test` does not exit 0 in this environment, before or after this work; the difference between the start commit and this tree is nil for the test gate (the same three tests fail, and 41,253 others pass).
