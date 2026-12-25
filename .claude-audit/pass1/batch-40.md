# Batch 40 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

(none)

## Keep (verified legitimate)

- `tests/observe/test_cancel.py` — test that quitting leaves no Orca call running; imports `superclaude.cli.observe.adapter` and `collector`, both exist (pytest discovery: pyproject.toml:103-104)
- `tests/observe/test_collector.py` — collector tests; target `src/superclaude/cli/observe/collector.py` exists (pytest discovery; also imported by tests/observe/test_progress_read.py:20)
- `tests/observe/test_commands.py` — observe command and key-loop tests; target `observe/commands.py` exists (pytest discovery; also imported by tests/observe/test_styled_capture.py:17)
- `tests/observe/test_decision_adapter.py` — tests of the read-only decision-ledger adapter; targets `observe/decision_adapter.py` and `asks/decision_record.py` exist (pytest discovery)
- `tests/observe/test_deep_nesting.py` — tests that deeply nested Orca replies fail safely; targets `observe/adapter.py`, `export.py`, `view.py` exist (pytest discovery)
- `tests/observe/test_export.py` — text record, atomic writer and state folder tests; target `observe/export.py` exists (pytest discovery)
- `tests/observe/test_fixtures.py` — tests of the fixture loader and shared test support; target `observe/parse.py` exists (pytest discovery)
- `tests/observe/test_golden_contract.py` — contract tests over four golden samples; imports `tests/observe/record_golden.py` and `observe/parse.py`, both exist (pytest discovery)
- `tests/observe/test_height_budget.py` — test that the questions screen fits the terminal height; imports helpers from `tests/observe/test_render.py`, which exists (pytest discovery)
- `tests/observe/test_inspector_scroll.py` — inspector scroll-bound tests; targets `observe/render.py` and `view.py` exist (pytest discovery)
- `tests/observe/test_keys_spike.py` — real pseudo-terminal test of the key reader; runs `tests/observe/spike_child.py` (exists), target `observe/keys.py` exists (pytest discovery; tests/observe/spike_child.py:2)
- `tests/observe/test_linkoff_screen_reference.py` — byte-identical screen check against `tests/observe/golden_questions_linkoff.json`, which exists (pytest discovery)
- `tests/observe/test_live_screen_pty.py` — live screen test on a pseudo-terminal; runs `tests/observe/live_child.py`, which exists (pytest discovery; tests/observe/live_child.py:3)
- `tests/observe/test_parse.py` — parser and merge tests; target `observe/parse.py` exists (pytest discovery)
- `tests/observe/test_progress_floor.py` — two regression tests for the progress band (issue 1099); target `observe/render.py` exists (pytest discovery)
- `tests/observe/test_progress_read.py` — tests of reading the `progress` object of the sweep file; targets `observe/sweepfile.py` and `view.py` exist (pytest discovery)
- `tests/observe/test_progress_render.py` — progress band line-builder tests; target `observe/render.py` exists (pytest discovery; also imported by tests/observe/test_progress_floor.py:9)
- `tests/observe/test_progress_screen.py` — progress band on-screen layout tests; targets exist (pytest discovery; also imported by tests/observe/test_progress_floor.py:10)
- `tests/observe/test_progress_view.py` — progress band in the view and snapshot; targets `observe/export.py`, `sweepfile.py`, `view.py` exist (pytest discovery)
- `tests/observe/test_question_cap.py` — test of the 100-row bound of the message read; targets `observe/parse.py`, `view.py` exist (pytest discovery)
- `tests/observe/test_question_quiet_scope.py` — test that the message read consumes nothing; target `observe/adapter.py` exists (pytest discovery)
- `tests/observe/test_questions.py` — question retention tests; target `observe/questions.py` exists (pytest discovery)
- `tests/observe/test_registration.py` — test that `superclaude observe` is registered in the CLI; targets `cli/main.py` and `observe/commands.py` exist (pytest discovery)
- `tests/observe/test_render.py` — screen renderer tests; target `observe/render.py` exists (pytest discovery; also imported by tests/observe/test_height_budget.py:12)
- `tests/observe/test_sanitize.py` — sanitizer tests against terminal escape injection; target `observe/sanitize.py` exists (pytest discovery)
- `tests/observe/test_scale_grid.py` — render tests over nine size cells at three widths; targets `observe/collector.py`, `view.py` exist (pytest discovery)
- `tests/observe/test_session.py` — session transition tests; target `observe/view.py` exists (pytest discovery)
- `tests/observe/test_snapshot_schema.py` — snapshot version 1 schema test; targets `observe/export.py`, `parse.py` exist (pytest discovery)
- `tests/observe/test_styled_capture.py` — one-shot styled output tests; target `observe/commands.py` exists (pytest discovery)
- `tests/observe/test_sweep_dir_worktree.py` — tests of finding the sweep folder from a worktree; targets `observe/sweepfile.py` and `cli/sweep/scope.py` exist (pytest discovery)
- `tests/observe/test_sweep_group_render.py` — sweep group rendering tests; targets `observe/view.py`, `sweepfile.py` exist (pytest discovery)
- `tests/observe/test_sweep_items.py` — collapsible sweep item tests; targets exist (pytest discovery; also imported by tests/observe/test_sweep_group_render.py:22)
- `tests/observe/test_sweep_join.py` — tests joining sweep rows to observer rows; targets exist (pytest discovery; also imported by tests/observe/test_sweep_group_render.py:23)
- `tests/observe/test_sweep_labels.py` — sweep line age and stale label tests; targets `observe/view.py`, `export.py` exist (pytest discovery)
- `tests/observe/test_sweepfile.py` — sweep-file reader tests; target `observe/sweepfile.py` exists (pytest discovery; also imported by tests/observe/test_progress_read.py:21)
- `tests/observe/test_terminal.py` — terminal policy tests; target `observe/terminal.py` exists (pytest discovery)
- `tests/observe/test_theme.py` — colour role tests; target `observe/theme.py` exists (pytest discovery)
- `tests/observe/test_view.py` — view model tests; target `observe/view.py` exists (pytest discovery)
- `tests/org_rulesets/__init__.py` — empty package marker for the test folder (loaded by convention: `__init__.py`)
- `tests/org_rulesets/conftest.py` — shared fixtures that load `scripts/apply_org_rulesets.py`, which exists (loaded by convention: `conftest.py`; tests/org_rulesets/conftest.py:20)
- `tests/org_rulesets/test_apply.py` — dry-run and apply tests against a fake GitHub; target `scripts/apply_org_rulesets.py` exists (pytest discovery)
- `tests/org_rulesets/test_checks.py` — tests of the repo read and the 90-day direct-push check; target script exists (pytest discovery)
- `tests/org_rulesets/test_cli.py` — argument parsing and exit code tests; target script exists (pytest discovery)
- `tests/org_rulesets/test_page.py` — checks `docs/developer-guide/branch-protection-multi-repo.md` (exists); one test skips itself because `.dev/issues/838/issue-summary.md` is absent (pytest discovery)
- `tests/org_rulesets/test_render.py` — ruleset rendering tests against `.github/rulesets/protect-*.json`, which exist (pytest discovery)
- `tests/org_rulesets/test_runner.py` — tests of the allowlisted command runner; target script exists (pytest discovery)
- `tests/paid/__init__.py` — one-line docstring package marker for the paid suite (loaded by convention; package imported at tests/conftest.py:15)
- `tests/paid/budget.py` — cost and call caps and the two switches of the paid suite (referenced by: tests/conftest.py:15, tests/paid/harness.py:44)
- `tests/paid/harness.py` — mechanics of the paid real-session suite (referenced by: tests/asks/test_sentinel_pins.py:57, docs/developer-guide/paid-tests.md:79)
- `tests/paid/overlay.py` — copies edited files into the scratch worktree for the paid suite (referenced by: tests/paid/harness.py:43)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: I read the first 25 to 30 lines of all 50 files. `tests/org_rulesets/__init__.py` is empty. I did not run any test.

## Summary

- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0

Wiring check: pattern `Callable` searched in `tests/observe`, `tests/org_rulesets`, `tests/paid`. Only `tests/paid/harness.py` matches (lines 179, 682, 733, 791), and every one of those parameters has a real default or none, not `None`, so no file gets the wiring flag. Pattern for registry-style dictionary names (`_REGISTRY`, `_DISPATCH`, `_HANDLERS`, `_ROUTER`, `_BUILDERS`) gave 0 matches in the same three folders.
