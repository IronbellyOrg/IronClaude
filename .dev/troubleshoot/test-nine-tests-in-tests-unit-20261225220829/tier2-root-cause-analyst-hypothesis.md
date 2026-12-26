# Hypothesis: the research-runner tests overwrite the loaded-module entry `models` with a temporary copy that has no data file beside it, and the nine tests then run the proxy in the same process, where its `import models` picks up that copy

**Agent**: root-cause-analyst
**Tier**: 2
**Cause class**: Test infrastructure (test isolation: process-wide state leaked between test files)
**Claim class**: `runtime_behavior`
**Evidence class**: `runtime_repro` (captured by the parent; the worker ran nothing)
**Verdict direction**: `AFFIRM` (the worker tried to refute the Tier 1 card and could not)
**Consistency with docs**: aligned
runs-in=SAME-ENV

(Persisted by the parent from the worker's returned card. The worker had no clock, so no timestamp line is carried.)

## Claim

The frozen research runner's loader writes every file it loads into `sys.modules` (Python's table of already-loaded modules) under the bare file name and never removes it. Tests in `tests/skills/test_issue_research_runner.py` point it at a temporary folder holding a copy of `models.py` with no `ccsession-models.json`, so the entry `models` ends up being that copy. All nine failing tests run the proxy script inside the pytest process with `runpy.run_path`, so its `import models` reuses that entry. The copy finds neither a downloaded list nor a data file beside itself and returns the built-in minimum (producer row P1).

## Evidence

| # | Kind | Source | Content |
|---|------|--------|---------|
| E1 | `source_citation` | `.dev/issues/1104/research/run.py:87`, `:581` | `sys.modules[spec.name] = module` is an unconditional overwrite with no removal. Line 581 loads `ctx.root / "src/superclaude/skills/ccsession-tag/models.py"`, so the name is `models`. |
| E2 | `source_citation` | `tests/skills/test_issue_research_runner.py:641-650` | Fixture `ready` copies `models.py` into `tmp_path/root` and no JSON file. |
| E3 | `source_citation` | `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:212`, `:227`; `src/superclaude/skills/ccsession-tag/models.py:63`, `:233-243` | `import models as model_data`, then `model_data.load()`. `BUNDLED` sits beside the module's own file. P1 is line 243, `return _MINIMAL, "built-in minimum"`. |
| E4 | `source_citation` | `tests/unit/test_ccsession_tag.py:1061`; `tests/unit/test_ccsession_tiers.py:1634`, `:2985`, `:3010` | Every one of the nine goes through `runpy.run_path` of the proxy in the pytest process (table below). |
| E5 | `executed_reproducer` | `repro-min-before.log`; `probe-run-67s.log` lines 1, 10, 11 | The three-test command gives `2 failed, 1 passed` in 2.25 s. The probe shows the repository file at collection and a pytest temporary copy once `test_the_panel_judges_the_union_and_combines_the_kinds` has run. |

- behaviour-definition: observed in this run.
- Producer citation: P1, `src/superclaude/skills/ccsession-tag/models.py:243`, surviving=yes, the only producer.

(a) Why the planted copy wins over the one imported at collection. Pytest imports every test file before it runs any test. `import models` at `tests/unit/test_ccsession_tag.py:35` and `tests/unit/test_ccsession_tiers.py:36` therefore runs first and registers the repository file (probe log line 1). The `tests/skills` tests run later and `run.py:87` overwrites the entry. The two test files keep their own name `models` bound to the original, but the proxy's `import models` at line 212 looks the table up again at call time and gets the copy. `test_colliding_tier_model_names_get_the_shims_suffixed_ids` shows the split in one test: its own `models.load()` at line 2983 uses the good module, and the proxy at line 2985 uses the copy.

(b) Path taken by each of the nine (names from the earlier full-run log `/tmp/ic1671/impl/make-test-clean.log:2078-2086`):

| Test | Path |
|---|---|
| `test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases` | `runpy.run_path`, line 1061 |
| `test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows` (6 cases: ordinary, show-all, member-models, restricted, compact-override, individual) | `runpy.run_path`, line 1634; the rows it computes in-process are then served to a launcher subprocess |
| `test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids` | `runpy.run_path`, line 2985 |
| `test_ccsession_tiers.py::test_show_all_window_map_names_the_ids_the_picker_shows` | `runpy.run_path`, line 3010 |

None of the nine reaches the proxy only through a subprocess. The other two cases of the picker test (`non-tier`, `warmup-failure`) did not fail in the full run.

(c) Second route through environment variables: none found. `load()` returns the minimum only when both the downloaded list and `BUNDLED` fail to read. `BUNDLED` does not depend on any environment variable, so with the repository module loaded, `XDG_CACHE_HOME` and `CCSESSION_MODELS_REFRESH` cannot produce the minimum. `CCSESSION_DIR` only changes `sys.path` (proxy line 210), which is not consulted while `models` is already in the table. A search of `tests/` for direct environment writes found one, `tests/skills/test_release_protocol.py:926`, which sets `RELEASE_TEST_RECORD_SH` and restores it at 931-933. Nothing writes the three names directly.

(d) Other registrations of a module named `models`: none found. `src/superclaude/pytest_plugin.py` has no match for `models` or `sys.modules`; `tests/conftest.py` and the folder conftest files register only other names. The only bare `import models` lines in the repository's Python files are the two test files, the proxy, and `.dev/issues/392/e2e/run.py:25`, which no test references. `tests/skills/test_model_alias_policy.py:64` uses `runpy.run_path` on `models.py`, which registers nothing. `tests/skills/iteration_clickup/loader.py` removes only names starting with `lib`.

What Tier 1 missed.
- The leak is wider than the temporary copies. Probe log lines 2-10 show the entry replaced by a fresh object of the repository file after tests that use the `ctx` fixture (root is the real checkout, `tests/skills/test_issue_research_runner.py:47`). That is harmless for model data, but after it the proxy no longer uses the same object the two session test files hold.
- The probe log labels each change with the test that just finished.

## Proposed Fix

Keep Tier 1's fix: restore the `models` entry after every test in the planting file. In `tests/skills/test_issue_research_runner.py`, change the always-on fixture `default_config_dir` (line 35) to remember `sys.modules.get("models")` before the test, yield, then put it back, or remove the entry if there was none.

- `tests/skills/test_issue_research_runner.py`: one fixture changed. `run.py`, the proxy and the nine tests are untouched.
- `tests/skills/test_issue_research_jev.py:24` imports `default_config_dir` by name, so it is covered with no edit.
- The file has no module-scoped or session-scoped fixture (no `scope=` anywhere in it), so a per-test fixture sees every planting.
- Proof: the run 2 command in `tier1-observation.md` should give 3 passed, and the nine should pass in a full `uv run pytest`.

## Confidence

Self-reported confidence: 0.9

- Evidence grounding: 1.0. Every cited line was read in this run.
- Runtime check: 1.0. Parent-captured reproducer (2.25 s) and probe log.
- Symptom coverage: 0.5. All nine are explained by source, but only two were reproduced, and the tenth is not explained.
- Reproducibility fit: 1.0. One process fails, and separate processes pass.
- Fix directness: 1.0. It removes the leak at the only place that creates it; the fix itself has not been run.
- Domain coherence: 1.0. This is ordinary Python import caching.

## Risks

- If a runner test relies on `models` staying registered from one test to the next, it would break. None found: `seat_request` reloads on every call (`run.py:581`).
- The other leaked names (`fetch_candidates`, `score`, the check script) stay registered. Nothing imports them by bare name today.
- If the fixture is added under a new name instead of inside `default_config_dir`, `tests/skills/test_issue_research_jev.py` will not pick it up.

## If I'm wrong, it's probably because...

Something outside `tests/` and `src/superclaude/pytest_plugin.py` (an installed pytest plugin or a script a test runs in-process) also replaces `models`, so cleaning this one file would not be enough.

## Falsification standard

After the fixture change, rerun the run 2 command: if either session test still fails while `sys.modules["models"].__file__` is the repository file at that test's start, this hypothesis is wrong.

## Evidence classification

- **Claim class**: `runtime_behavior`. It depends on test order and process-wide import state.
- **Evidence class**: `runtime_repro`. The reproducer and probe log were supplied by the parent.
- **Runtime check performed?**: yes, by the parent. This worker is read-only.
- **If REFUTE verdict, coverage statement**: Not applicable (AFFIRM). Refutation attempts covered questions (a) to (d) above.

## Alternatives considered

- A leaked environment variable (`XDG_CACHE_HOME`, `CCSESSION_DIR`, `CCSESSION_MODELS_REFRESH`): rejected, see (c).
- A second planter of `models`: rejected for `tests/` and the pytest plugin, see (d).
- Make the proxy load its sibling by file path: rejected because it changes shipped code, and must keep honouring `CCSESSION_DIR`, to cure a test-only leak.
- Extend the existing pin at `tests/unit/test_ccsession_tiers.py:4738` and `:4953` to the two victim files' always-on fixtures: works but leaves the leak in place.

## Grounding gaps

- The tenth test most likely does not share the cause, but this is not proven. Its file never loads `models` or the proxy in-process, its name sorts before the planting file, and it passes alone in 9.81 s (`tenth-alone.log`). Its failure output from the full run was not available to the worker.
- Seven of the nine (the six picker cases and the show-all test) were matched by source reading only.
- `probe-run-67s.log` holds only the `CHANGE` lines; the environment conclusion in (c) rests on source reading and the search, not on the probe.
- `repro-three-files-before.log` was still being written when the worker looked; nothing was drawn from it.
- Installed third-party pytest plugins were not inspected.
