# Batch 43 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `tests/skills/api_error_coordinator_sim.py`: [wiring] `run` has `on_sweep` callable defaulting None (line 712); test helper imported by test_api_error_detection_run.py:22.

## Keep (verified legitimate)
- `tests/run_ledger/test_store.py`: pytest testpaths pyproject.toml:103; tests/ci_support/timings.json:2624
- `tests/skills/__init__.py`: package marker; tests/skills/test_api_error_detection_run.py:22
- `tests/skills/api_error_fake_worker.py`: tests/skills/test_api_error_recovery_run.py:30
- `tests/skills/iteration_clickup/__init__.py`: package marker for relative imports; tests/skills/iteration_clickup/kit.py:12
- `tests/skills/iteration_clickup/conftest.py`: pytest auto-loads it (pyproject.toml:103); autouse network and token guard
- `tests/skills/iteration_clickup/fake_clickup.py`: tests/skills/iteration_clickup/test_clickup_api.py:5
- `tests/skills/iteration_clickup/kit.py`: tests/skills/iteration_clickup/test_flow.py:8
- `tests/skills/iteration_clickup/loader.py`: tests/skills/iteration_clickup/kit.py:13
- `tests/skills/iteration_clickup/planrun.py`: tests/skills/iteration_clickup/kit.py:12
- `tests/skills/iteration_clickup/test_clickup_api.py`: pyproject.toml:103; tests/ci_support/timings.json:2628
- `tests/skills/iteration_clickup/test_config.py`: pyproject.toml:103; tests/ci_support/timings.json:2632
- `tests/skills/iteration_clickup/test_flow.py`: pyproject.toml:103; tests/ci_support/timings.json:2636
- `tests/skills/iteration_clickup/test_gh_read.py`: pyproject.toml:103; tests/ci_support/timings.json:2640
- `tests/skills/iteration_clickup/test_items.py`: pyproject.toml:103; tests/ci_support/timings.json:2644
- `tests/skills/iteration_clickup/test_plan.py`: pyproject.toml:103; tests/ci_support/timings.json:2648
- `tests/skills/iteration_clickup/test_preview_iteration4.py`: pyproject.toml:103; tests/ci_support/timings.json:2652
- `tests/skills/iteration_clickup/test_rollover.py`: pyproject.toml:103; tests/ci_support/timings.json:2656
- `tests/skills/iteration_clickup/world.py`: tests/skills/iteration_clickup/kit.py:12
- `tests/skills/iteration_plan/__init__.py`: package marker for relative imports; tests/skills/iteration_plan/test_replay_fixture.py:20
- `tests/skills/iteration_plan/conftest.py`: pytest auto-loads it; tests/skills/iteration_plan/test_approved_guard.py:13
- `tests/skills/iteration_plan/replay_data.py`: tests/skills/iteration_plan/test_replay_fixture.py:20
- `tests/skills/iteration_plan/snapworld.py`: tests/skills/iteration_plan/test_apply.py:27
- `tests/skills/iteration_plan/test_apply.py`: pyproject.toml:103; tests/skills/iteration_plan/conftest.py:112
- `tests/skills/iteration_plan/test_approved_guard.py`: pyproject.toml:103; tests/ci_support/timings.json:2664
- `tests/skills/iteration_plan/test_assign.py`: pyproject.toml:103; tests/ci_support/timings.json:2668
- `tests/skills/iteration_plan/test_blocked_by_read.py`: pyproject.toml:103; tests/ci_support/timings.json:2672
- `tests/skills/iteration_plan/test_board_rows.py`: pyproject.toml:103; tests/ci_support/timings.json:2676
- `tests/skills/iteration_plan/test_brief.py`: pyproject.toml:103; tests/skills/iteration_plan/test_rulings.py:21
- `tests/skills/iteration_plan/test_checks_cards_buckets_links.py`: pyproject.toml:103; tests/skills/iteration_plan/test_pull_and_refresh.py:21
- `tests/skills/iteration_plan/test_config.py`: pyproject.toml:103; tests/ci_support/timings.json:2688
- `tests/skills/iteration_plan/test_driver.py`: pyproject.toml:103; tests/ci_support/timings.json:2692
- `tests/skills/iteration_plan/test_external_blockers.py`: pyproject.toml:103; tests/ci_support/timings.json:2696
- `tests/skills/iteration_plan/test_gh.py`: pyproject.toml:103; tests/ci_support/timings.json:2700
- `tests/skills/iteration_plan/test_handoffs.py`: pyproject.toml:103; tests/ci_support/timings.json:2704
- `tests/skills/iteration_plan/test_intake.py`: pyproject.toml:103; tests/skills/iteration_plan/test_replay_fixture.py:24
- `tests/skills/iteration_plan/test_keys.py`: pyproject.toml:103; tests/ci_support/timings.json:2712
- `tests/skills/iteration_plan/test_live_smoke.py`: pyproject.toml:103; timings.json:2716; opt-in, skipped without ITERPLAN_LIVE_CONFIG
- `tests/skills/iteration_plan/test_map.py`: pyproject.toml:103; tests/skills/iteration_plan/test_handoffs.py:8
- `tests/skills/iteration_plan/test_names_match_watcher.py`: pyproject.toml:103; tests/ci_support/timings.json:2724
- `tests/skills/iteration_plan/test_never_overwrite.py`: pyproject.toml:103; tests/skills/iteration_plan/test_release_order.py:36
- `tests/skills/iteration_plan/test_ongoing_live.py`: pyproject.toml:103; tests/skills/iteration_plan/conftest.py:119
- `tests/skills/iteration_plan/test_pull_and_refresh.py`: pyproject.toml:103; tests/ci_support/timings.json:2736
- `tests/skills/iteration_plan/test_release_order.py`: pyproject.toml:103; tests/ci_support/timings.json:2740
- `tests/skills/iteration_plan/test_render.py`: pyproject.toml:103; tests/ci_support/timings.json:2744
- `tests/skills/iteration_plan/test_render_status.py`: pyproject.toml:103; tests/ci_support/timings.json:2748
- `tests/skills/iteration_plan/test_replay_fixture.py`: pyproject.toml:103; tests/skills/iteration_plan/test_untrusted_sites.py:144
- `tests/skills/iteration_plan/test_review_loop.py`: pyproject.toml:103; tests/skills/iteration_plan/test_rulings.py:23
- `tests/skills/iteration_plan/test_rulings.py`: pyproject.toml:103; tests/ci_support/timings.json:2760
- `tests/skills/iteration_plan/test_select.py`: pyproject.toml:103; tests/skills/iteration_plan/test_assign.py:8

## Add to .gitignore
- none

## Remaining / Not Audited
- none. Only file heads were read; `timings.json` line numbers come from the batch index and were not rechecked. No tests were run.

## Summary
- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
