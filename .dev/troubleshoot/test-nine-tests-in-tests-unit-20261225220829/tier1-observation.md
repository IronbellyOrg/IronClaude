# Tier 1 observation (captured by the parent, 2026-12-25, head 60d761082)

## Captured run 1: probe over the planting file plus one of the nine (67 s)
Command (same shell, worktree root): `PYTHONPATH=/tmp/ic1903probe uv run pytest -p ic1903_probe -p no:cacheprovider -q --tb=line tests/skills/test_issue_research_runner.py tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases`
Result: `1 failed, 106 passed, 1 warning in 67.44s`; failed test: tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases.
Probe (copy: probe-plugin.py.txt; its log: probe-run-67s.log) records `sys.modules["models"]` after every test:
- after collection: the repository file src/superclaude/skills/ccsession-tag/models.py, BUNDLED = the repository ccsession-models.json;
- first change: after tests/skills/test_issue_research_runner.py::test_probe_passes_and_records_what_served (a new module object, still the repository file);
- from tests/skills/test_issue_research_runner.py::test_the_panel_judges_the_union_and_combines_the_kinds on: a module object whose `__file__` is `/tmp/pytest-of-coder/pytest-1763/<test folder>/root/src/superclaude/skills/ccsession-tag/models.py`, BUNDLED under the same temporary folder (the fixture copies models.py only, not ccsession-models.json);
- the entry is never put back; the last value at the end of the file is a temporary copy.

## Captured run 2: smallest reproduction (2.25 s)
Command: `uv run pytest -p no:cacheprovider -q --tb=line "tests/skills/test_issue_research_runner.py::test_the_panel_judges_the_union_and_combines_the_kinds" tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases "tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids"`
Result (repro-min-before.log): `2 failed, 1 passed, 1 warning in 2.25s`; both session tests fail.

## Captured run 3: unit folder without the two session files
`uv run pytest tests/unit --ignore=tests/unit/test_ccsession_tag.py --ignore=tests/unit/test_ccsession_tiers.py`: 387 passed, 2 skipped in 7.79 s; the probe saw no `models` module loaded.

## Captured run 4: collection only, whole suite
54241 tests collected in 89 s; one import of `models` (by tests/unit/test_ccsession_tag.py), the repository file.

## Captured run 5: the tenth test alone
See tenth-alone.log in this folder (result line quoted in REPORT.md).

## Captured run 6: the three files together, all nine reproduced (9 min 53 s)
Command: `uv run pytest -p no:cacheprovider -q --tb=line tests/skills/test_issue_research_runner.py tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py`
Result (repro-three-files-before.log): `9 failed, 999 passed, 1 warning in 593.94s (0:09:53)`, exit 1. The nine failed tests are the same nine names as in the prior full run: tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases; tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows with the cases ordinary, show-all, member-models, restricted, compact-override, individual; tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids; tests/unit/test_ccsession_tiers.py::test_show_all_window_map_names_the_ids_the_picker_shows. One failure line in the log: `tests/unit/test_ccsession_tiers.py:3017: AssertionError: assert ('claude-gw-foo-bar' in set())` (the proxy's curated set is empty of the bundled names).

## Captured run 7: the two session test files alone (the passing comparison)
Command: `uv run pytest -p no:cacheprovider -q --tb=line tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py`
Output (control-two-files-alone.log, last lines): `902 passed, 1 warning in 508.90s (0:08:28)` and `exit=0`.

## Prior artifact (not re-run)
/tmp/ic1671/impl/make-test-clean.log lines 2077-2087: 10 failed, 53749 passed in 1:16:43.

## Source lines read
- .dev/issues/1104/research/run.py:82-89 `load_module`: `spec_from_file_location(path.stem...)`, then `sys.modules[spec.name] = module`, never removed.
- .dev/issues/1104/research/run.py:581 `seat_request`: `load_module(ctx.root / "src/superclaude/skills/ccsession-tag/models.py")`, so the registered name is `models`.
- tests/skills/test_issue_research_runner.py:640-650 fixture `ready`: root is a temporary folder with a copy of models.py only.
- src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:212 `import models as model_data` reuses `sys.modules["models"]`; :227 `model_data.load()`.
- src/superclaude/skills/ccsession-tag/models.py:63 BUNDLED beside the module file; :233-244 `load()` returns `_MINIMAL` when neither cache nor BUNDLED reads.
- .dev/issues/1104/research/freeze.json exists (the research scripts are frozen by hash; not opened in full).

## Captured run 8: failing arm with the source probe
Command: PYTHONPATH=/tmp/ic1903probe IC1903_LOG=<this folder>/source-probe-failing.log uv run pytest -p ic1903_src -p no:cacheprovider -q --tb=line "tests/skills/test_issue_research_runner.py::test_the_panel_judges_the_union_and_combines_the_kinds" tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases "tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids"
Output: source-probe-failing.log (probe lines), source-probe-failing.stdout.log (pytest output: 2 failed, 1 passed, exit=1). Both session tool tests: registered copy is the pytest temporary file, bundled_exists=False, load_source='built-in minimum'.

## Captured run 9: reference arm with the source probe
Command: the same without the runner test.
Output: source-probe-reference.log, source-probe-reference.stdout.log (2 passed, exit=0). Registered copy is the repository file, bundled_exists=True, load_source='bundled'.
Probe copy: source-probe-plugin.py.txt. Its models_count field is not evidence (wrong key).
