## In plain words

Background: the one full test run after Tasks 3 to 8, and the two faults it found in this work, which were fixed afterwards.
What each answer does: No answer needed.
Risks: the two fixes were made after the per-task reviews and were not reviewed by a separate reader; the nine other failures passed when run alone, which points to load on the machine but does not prove it.

## The full run

Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest -q -p no:cacheprovider`, in the worktree, before the two fixes below.

Outcome line:

```text
11 failed, 52429 passed, 93 skipped, 10 xfailed, 45 warnings in 3924.54s (1:05:24)
```

The failures it listed:

```text
FAILED tests/evidence/test_capture.py::test_the_command_line_imports_without_the_linux_only_parts
FAILED tests/skills/test_worker_contract.py::test_every_write_verb_hit_is_classified
FAILED tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases
FAILED tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids
FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[compact-override]
FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[individual]
FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[member-models]
FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[ordinary]
FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[restricted]
FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[show-all]
FAILED tests/unit/test_ccsession_tiers.py::test_show_all_window_map_names_the_ids_the_picker_shows
```

The full log (959 lines) is not kept in the repository; its sha256 was ba327257cff563855a77537484b32c09be91309cc8c43d98302558f0e23f6fa7.

## The two failures this work caused, and their fixes

Both fixes were made after the per-task reviews of Tasks 3 and 7 and were not reviewed by a separate reader.

- `tests/evidence/test_capture.py::test_the_command_line_imports_without_the_linux_only_parts`: Task 3 made `pipeline/preflight.py` import `pipeline/models.py` when the module loads, and `models.py` needs `fcntl`, which that test takes away. Fix: `preflight.py` imports it inside `preflight_main`, only when `--smoke-results` is given.
- `tests/skills/test_worker_contract.py::test_every_write_verb_hit_is_classified`: Task 7's agent text holds one line that names a read of a comment on the fork, and that test wants every such line listed. Fix: one new `read-only` entry for that line in `WRITE_VERB_CLASSIFICATION` of `tests/skills/test_worker_contract.py`. That test file is named by no task of the plan.

After the fixes: `uv run pytest tests/evidence/test_capture.py tests/skills/test_worker_contract.py tests/review/decide/test_preflight.py tests/review/decide/test_quick_pipeline.py tests/review/decide/test_models_writer.py tests/review/decide/test_decide_arm.py tests/review/decide/test_layers.py` gave `2008 passed, 1 warning in 32.84s`; `make lint` gave `All checks passed!`; `make verify-sync` gave `All components in sync.`

## The nine other failures

All nine are in `tests/unit/test_ccsession_tag.py` and `tests/unit/test_ccsession_tiers.py`, which Tasks 3 to 8 did not change, and each starts a local stand-in server. Run alone afterwards (the two files with `-k 'shim_curates_models or native_picker_uses_current or colliding_tier_model_names or show_all_window_map'`), they gave `11 passed, 881 deselected, 1 warning in 20.93s`. The full run was not repeated.
