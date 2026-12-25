# Batch 45 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

(none)

## Keep (verified legitimate)

- `tests/skills/iteration_clickup/__init__.py` — empty package marker that makes the relative imports work (referenced by: tests/skills/iteration_clickup/kit.py:12; loaded by the `__init__.py` convention)
- `tests/skills/iteration_clickup/conftest.py` — automatic guard that removes the real ClickUp token and blocks real network connections (loaded by the pytest `conftest.py` convention, pyproject.toml:103)
- `tests/skills/iteration_clickup/fake_clickup.py` — fake ClickUp transport for the client tests (referenced by: tests/skills/iteration_clickup/test_clickup_api.py:5)
- `tests/skills/iteration_clickup/kit.py` — shared helpers for the end-to-end flow tests (referenced by: tests/skills/iteration_clickup/test_flow.py:8)
- `tests/skills/iteration_clickup/loader.py` — imports the ClickUp skill's scripts for the tests (referenced by: tests/skills/iteration_clickup/test_config.py:7); its constant `RECORDED` (line 17) points at a fixtures folder that does not exist and nothing in the folder uses it
- `tests/skills/iteration_clickup/planrun.py` — builds made-up planning run folders (referenced by: tests/skills/iteration_clickup/test_plan.py:5)
- `tests/skills/iteration_clickup/test_clickup_api.py` — tests the skill's `lib/clickup_api.py`, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_clickup/test_config.py` — tests the skill's `lib/config.py` team file loader, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_clickup/test_flow.py` — end-to-end tests of the `iterclick.py` driver, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_clickup/test_gh_read.py` — tests the skill's `lib/gh_read.py` GitHub reader, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_clickup/test_items.py` — tests `lib/items.py` and four skill templates, all of which exist (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_clickup/test_plan.py` — tests the skill's `lib/plan.py`, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_clickup/test_preview_iteration4.py` — replay of an Iteration 4 shaped plan against the files in `fixtures/preview/`, which exist (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_clickup/test_rollover.py` — tests the skill's `lib/rollover.py`, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_clickup/world.py` — stateful fake ClickUp and fake GitHub reader (referenced by: tests/skills/iteration_clickup/test_flow.py:7)
- `tests/skills/iteration_plan/__init__.py` — empty package marker (referenced by: tests/skills/test_iteration_plan_return_contract.py:24; loaded by the `__init__.py` convention)
- `tests/skills/iteration_plan/conftest.py` — shared fixtures and the fake `gh` transport (pytest `conftest.py` convention; also imported at tests/skills/iteration_plan/test_gh.py:9)
- `tests/skills/iteration_plan/replay_data.py` — generated data for the replay test (referenced by: tests/skills/iteration_plan/test_replay_fixture.py:20)
- `tests/skills/iteration_plan/snapworld.py` — scripted GitHub and run folder builder (referenced by: tests/skills/iteration_plan/test_select.py:7)
- `tests/skills/iteration_plan/test_apply.py` — tests the planning skill's `lib/apply.py`, which exists (pytest discovery; also imported at tests/skills/iteration_plan/test_never_overwrite.py:14)
- `tests/skills/iteration_plan/test_approved_guard.py` — tests the guarded Approved write in `lib/gh.py` and `lib/live.py`, both exist (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_assign.py` — tests the skill's `lib/assignment.py`, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_blocked_by_read.py` — tests the blocked-by read in `lib/snapshot.py`, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_board_rows.py` — tests board row reading in `lib/snapshot.py`, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_brief.py` — tests the skill's `lib/brief.py`, which exists (pytest discovery; also imported at tests/skills/iteration_plan/test_rulings.py:21)
- `tests/skills/iteration_plan/test_checks_cards_buckets_links.py` — tests the skill's `lib/cards.py`, which exists (pytest discovery; also imported at tests/skills/iteration_plan/test_pull_and_refresh.py:21)
- `tests/skills/iteration_plan/test_config.py` — tests the skill's `lib/config.py`, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_driver.py` — tests the `iterplan.py` driver, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_external_blockers.py` — tests `lib/keys.py`, `live.py`, `planrecord.py` and `workmap.py`, all exist (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_gh.py` — tests the skill's `lib/gh.py`, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_handoffs.py` — tests the skill's `lib/handoffs.py`, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_intake.py` — tests the intake step of `iterplan.py` (pytest discovery; also imported at tests/skills/test_iteration_plan_return_contract.py:24)
- `tests/skills/iteration_plan/test_keys.py` — tests the skill's `lib/keys.py`, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_live_smoke.py` — opt-in test against the real GitHub, skipped unless `ITERPLAN_LIVE_CONFIG` is set; its target `iterplan.py` exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_map.py` — tests `lib/workmap.py` and `lib/mapcheck.py`, both exist (pytest discovery; also imported at tests/skills/iteration_plan/test_handoffs.py:8)
- `tests/skills/iteration_plan/test_names_match_watcher.py` — compares the skill's `data/release-pieces.json` with the issue watcher's names; both exist (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_never_overwrite.py` — tests `lib/writeplan.py` and apply never overwriting a set value; targets exist (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_ongoing_live.py` — tests the skill's `lib/live.py`, which exists (pytest discovery; also imported at tests/skills/iteration_plan/test_brief.py:13)
- `tests/skills/iteration_plan/test_pull_and_refresh.py` — tests the pull and carry-over steps (`lib/cards.py`, `state.py`), which exist (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_release_order.py` — tests the release order rules in `lib/writeplan.py`, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_render.py` — tests the skill's `lib/render.py`, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_render_status.py` — tests the status text from `lib/closeout.py` and `lib/render.py`, both exist (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_replay_fixture.py` — offline replay of the whole driver using `fixtures/recorded/iteration4-shape.json`, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_review_loop.py` — tests the plan review in `lib/qa.py`, which exists (pytest discovery; also imported at tests/skills/iteration_plan/test_brief.py:14)
- `tests/skills/iteration_plan/test_rulings.py` — tests the skill's `lib/rulings.py`, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_select.py` — tests the skill's `lib/selection.py`, which exists (pytest discovery; also imported at tests/skills/iteration_plan/test_assign.py:8)
- `tests/skills/iteration_plan/test_shared_code_import.py` — checks the driver runs from any working directory; `iterplan.py` exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_state.py` — tests `lib/state.py` and `lib/workers.py`, both exist (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_tables.py` — tests the skill's `lib/tables.py`, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/skills/iteration_plan/test_untrusted_names.py` — tests that names from GitHub are cleaned by `lib/render.py` before the coordinator reads them (pytest discovery; imports tests/skills/iteration_plan/test_map.py:15)

## Add to .gitignore

(none)

## Remaining / Not Audited

- None. Method note: the first 25-40 lines of all 48 non-empty files were read; the two `__init__.py` files are empty. Every imported skill module was confirmed on disk under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` and `src/superclaude/skills/sc-iteration-plan-protocol/scripts/`. No test was run.
- Wiring check: pattern `Optional\[Callable|Callable(\[[^=]*\])? \| None|^[A-Z_]*_(REGISTRY|DISPATCH|HANDLERS|ROUTER|BUILDERS)\b` in `tests/skills/iteration_*/*.py` gave 0 matches, and neither folder is a provider directory, so no file gets the `[wiring]` flag.
- Outside-reference check: pattern `fake_clickup|iteration_clickup/(kit|world|planrun|loader)|replay_data|snapworld` in `src/`, `docs/`, `scripts/`, `plugins/` gave 0 matches; the helper modules are used only by tests. `.dev/` was not searched.

## Summary

- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
