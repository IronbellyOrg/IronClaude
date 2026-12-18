# Codegraph grounding (workflow run for issue 1443)

## Run state

- index_state: fresh (codegraph_status: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-17T23:25:04Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1443
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1443
- access: mcp (lookup tools listed); codegraph --version 1.6.2 equals the pin
- degraded tokens: graph:ambiguous (the name `Row` is shared by unrelated classes; only the coord_watch rows are kept)

## Resolved symbols

| symbol | file | lines | note |
|---|---|---|---|
| `UNREAD_NOTES` | src/superclaude/cli/coord_watch/observation.py | 37 | tuple of unread note constants |
| `Row` | src/superclaude/cli/coord_watch/observation.py | 63-93 | frozen dataclass, `fields()` feeds the fingerprint |
| `_parse_row` | src/superclaude/cli/coord_watch/observation.py | 127-159 | builds the field dict and the validity clause `ok` |
| `_unread_rows` | src/superclaude/cli/coord_watch/observation.py | 170-198 | the unread decision |
| `observe` | src/superclaude/cli/coord_watch/observation.py | 201-274 | builds `Row` objects and `complete` (line 273) |
| `diff_fields` | src/superclaude/cli/coord_watch/observation.py | 280-283 | called once from changes.py:305 |
| `fold` | src/superclaude/cli/coord_watch/observation.py | 286-309 | baseline record |
| `WORKTREE_GONE_REASON` | src/superclaude/cli/sweep/probes.py | 2133 | the text the new local constant must equal |
| `_lifecycle` | src/superclaude/cli/sweep/classify.py | 949-954 | settled for outcome succeeded, partial, failed; unknown without an outcome; running otherwise |

## Dependents

Source: .dev/troubleshoot/bug-coord_watch-never-seeds-removed-worker-20261217222904/impact/impact.md (call sites confirmed by Read).

- `_unread_rows`: production caller `observe` (observation.py:248); transitive `ingest` in coord_watch/module.py:91. Tests: the `observe` tests of tests/coord_watch/test_observation.py (lines 80-262).
- `diff_fields`: production caller `detect` in coord_watch/changes.py (call at line 305), reached from `tick` in coord_watch/pending.py:402. Tests: tests/coord_watch/test_observation.py:291 and :322, and the `detect` tests of tests/coord_watch/test_changes.py.
- `Row`: built in `observe` (observation.py:260); read by `detect`, `_seed` and `announce` in coord_watch/changes.py and by `tick` in coord_watch/pending.py. Tests build it with keywords and no `cleaned` argument: `row()` in tests/coord_watch/test_changes.py:37 and tests/coord_watch/test_pending.py:40, so a defaulted `cleaned` field stays valid.

## Pre-check

Checked read-only on 2026-12-17 after the Wave 3 gate passed (index fresh; Grep and Read used, no new readiness check).

- Files: all 14 files named by the tasks exist (observation.py, changes.py, probes.py; tests/coord_watch/test_observation.py, test_module.py, test_changes.py, test_pending.py; tests/sweep/test_watch_contract.py, test_classify.py, test_probes_allowlist.py, test_report.py, test_relay_contract.py, test_quiet_publication.py; tests/engine/test_quiet_tick.py) and the folder tests/asks.
- Symbols: `UNREAD_NOTES` (observation.py:37), `FINGERPRINT_FIELDS` (:52), `probes.WORKTREE_GONE_REASON` (probes.py:2133), `SHOW_CAP_REASON` (sweep/models.py:110, imported by observation.py), the `NOTE_*` constants (sweep/classify.py:69-89, imported by observation.py:17-23; the `NOTE_ORIGIN_*` values are `NOTE_ORIGIN_UNAVAILABLE`, `_TRUNCATED`, `_CALL_FAILED`, `_RUN_NOT_CONFIRMED`, `_TAB_MAP`, `_NOT_PROVED`), `ASK_SOURCE_PREFIXES` (re-exported by sweep/contract.py:20), `STUCK_TICKS` (imported at tests/coord_watch/test_module.py:27).
- Test helpers: `row()` and `payload()` and `source()` in test_observation.py; `scan()` and the test `test_a_first_scan_that_is_read_but_not_complete_is_not_seeded_and_says_so` (test_module.py:311); `locations`, `missing_fields`, `delete`, `rename` (test_watch_contract.py:62-91); `make_ctx`, `sweep_input`, `run`, `by_id` and the Orca row builder (test_classify.py:137-260 and line 149).
- Dependents not named by any task: `tests/coord_watch/test_changes.py` and `test_pending.py` build `Row(...)` without `cleaned`; Task 6 lists them as files that must keep passing (no edit). `coord_watch/module.py:75-78` (`stuck_partial`) reads `unread_ticks` but is unchanged. No unnamed production dependent of `diff_fields` or `Row` was found.
- Note for the executor: the test constants come from `superclaude.cli.sweep.classify` and `superclaude.cli.sweep.models`, not from `observation.py` itself.
