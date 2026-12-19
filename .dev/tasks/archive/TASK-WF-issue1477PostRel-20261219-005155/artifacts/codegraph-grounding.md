# Codegraph grounding

## Run state

- index_state: not checked (the codegraph status tool was not listed in this session)
- token: graph:unlisted
- access: none; Grep, Glob and Read were used for every lookup (the permanent floor)

## Resolved symbols

- `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py`: `_name_status` (line 910) is the only place `cmd_drift` (line 924) gets its changed paths.
- `src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md`: Profile bullet at line 12.
- `src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md`: Step 1 item 1 and "Guard against silent drift".
- `tests/skills/test_post_release_contract.py`: `test_scanners_are_bound_to_a_read_only_profile_from_the_installed_folder_only` (line 454).

## Dependents

- `_name_status`: called only from `cmd_drift` (`resolve.py:976`); tests in `tests/skills/test_post_release_anchor.py` (`_drift_repo` line 437, `_drift` line 452) and `tests/skills/test_post_release_resolve.py`.
- `fan-out-pattern.md`: read by `tests/skills/test_post_release_contract.py` (lines 455, 479, 918, 994) and `tests/skills/test_release_prep_runs_post_release.py:383`; listed in `tests/unit/test_cli_install.py:217`. None reads the removed lines except the asserts Task 2 deletes.
- `additive-diff.md`: read by `tests/skills/test_post_release_contract.py` (`_ADDITIVE`, line 24; asserts "`<prev_base>..<this_ref>`" at line 925).
- No copy of the skill exists under `plugins/superclaude/`.

## Pre-check

All named files exist; symbols resolve; no unlisted dependents found (Grep, 2026-12-19).
