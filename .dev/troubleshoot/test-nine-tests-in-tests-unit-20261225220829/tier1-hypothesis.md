# Hypothesis: the research-runner tests leave a temporary copy of `models` in Python's loaded-module table, and the proxy script then reuses that copy, which has no model data file beside it

**Agent**: root-cause-analyst
**Tier**: 1
**Cause class**: Test infrastructure (test isolation: shared process state leaked between test files)
**Claim class**: `runtime_behavior`
**Evidence class**: `runtime_repro` (captured by the parent, not by the worker)
**Verdict direction**: `AFFIRM`
**Consistency with docs**: aligned

(Persisted by the parent from the worker's returned card. The worker had no clock, so no timestamp line is carried.)

## Claim

The frozen research runner's loader registers every file it loads in `sys.modules` (Python's table of already-loaded modules) under the bare file name and never removes it. Tests in `tests/skills/test_issue_research_runner.py` drive it against a temporary folder that holds a copy of `models.py` but no `ccsession-models.json`, so the table entry `models` ends up pointing at that copy. When the nine tests later run the proxy script, its `import models` reuses that entry. The copy looks for the data file beside itself, finds none, and returns the built-in minimum list (producer row P1).

## Evidence

| # | Kind | Source | Content |
|---|------|--------|---------|
| E1 | `source_citation` | `.dev/issues/1104/research/run.py:82-89`, `:581` | `sys.modules[spec.name] = module  # dataclasses look their module up by name`, with no removal. Line 581 loads `ctx.root / "src/superclaude/skills/ccsession-tag/models.py"`, so the registered name is `models`. |
| E2 | `source_citation` | `tests/skills/test_issue_research_runner.py:640-650` | Fixture `ready` copies only `issue-judge-t2.md` and `models.py` into `tmp_path/root`, with no JSON file. |
| E3 | `source_citation` | `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:212`, `:227`; `src/superclaude/skills/ccsession-tag/models.py:63`, `:239-243` | `import models as model_data`, then `model_data.load()`. `BUNDLED = Path(__file__).resolve().parent / "ccsession-models.json"`. P1 is `return _MINIMAL, "built-in minimum"` at line 243. |
| E4 | `executed_reproducer` | `tier1-observation.md`, runs 1 and 2 | The three-test command gives `2 failed, 1 passed` in 2.25 s. The probe shows `sys.modules["models"].__file__` under a pytest temporary folder from `test_the_panel_judges_the_union_and_combines_the_kinds` on, never restored. |

- behaviour-definition: observed in this run (import reuses `sys.modules` entries; `spec_from_file_location` neither registers nor removes).
- Producer citation: P1, `src/superclaude/skills/ccsession-tag/models.py:243`, surviving=yes, the only producer.

## Proposed Fix

Put the `models` entry back after every test in the planting file. In `tests/skills/test_issue_research_runner.py`, turn the existing always-on fixture `default_config_dir` (line 35) into one that also remembers `sys.modules.get("models")` before the test, yields, then restores it (or removes the entry if there was none). `tests/skills/test_issue_research_jev.py:24` already imports that fixture by name, so both files are covered by one edit.

- `tests/skills/test_issue_research_runner.py`: one fixture changed. The frozen `run.py` and the proxy are untouched.
- Other planters: none found. A search of `tests/**/*.py` shows only this file calls `runner.load_module` (lines 98 and 1158) or copies `models.py` (line 647). `tests/skills/test_model_alias_policy.py:64` uses `runpy.run_path`, which registers nothing.
- Module-level `score.py` load (line 1158): it does not matter for this symptom. It registers the name `score`, not `models`, and nothing in the nine tests imports `score`.
- Proof: the run 2 command should give 3 passed, and the nine tests should pass in a full `uv run pytest`.

## Confidence

Self-reported confidence: 0.9

- Evidence grounding: 1.0. Every cited line was read in this run.
- Runtime check: 1.0. Parent-captured reproducer (run 2) plus the per-test probe log (run 1).
- Symptom coverage: 0.5. It explains the nine tests but not the tenth failure.
- Reproducibility fit: 1.0. They fail only when the planting file runs first in the same process and pass alone.
- Fix directness: 1.0. It removes the leak where it is created; the fix itself has not been run.
- Domain coherence: 1.0. This is ordinary Python import caching.

## Risks

- A runner test that relies on `models` staying registered across tests would break. None found: `seat_request` reloads on every call.
- Restoring only `models` leaves the other leaked names (`fetch_candidates`, `score`, the check script's name) in place. They are harmless today but are the same trap.
- If the fixture is given a new name instead of being folded into `default_config_dir`, the second file will not pick it up unless its import list is edited too.

## If I'm wrong, it's probably because...

A second planter outside `tests/skills` (for example something run in a child test or a plugin) also replaces `models`, so cleaning this one file would not be enough.

## Falsification standard

After the fixture change, rerun the run 2 command: if either session test still fails while the probe shows `sys.modules["models"].__file__` is the repository file at that test's start, this hypothesis is wrong.

## Evidence classification

- **Claim class**: `runtime_behavior`. The claim depends on test order and process-wide import state.
- **Evidence class**: `runtime_repro`. The 2.25 s reproducer and the probe log were supplied by the parent.
- **Runtime check performed?**: yes, by the parent. The worker ran nothing (read-only).
- **If REFUTE verdict, coverage statement**: Not applicable (AFFIRM).

## Alternatives considered

- Make the proxy load its sibling by file path instead of `import models`: rejected because it changes shipped code, and must keep honouring `CCSESSION_DIR`, to cure a test-only leak.
- Pin `models` in the two victim files (an always-on version of the workaround at `tests/unit/test_ccsession_tiers.py:4738` and `:4953`): it works, but it needs two files and leaves the leak in place for any future importer.
- Missing downloaded cache as the cause: rejected because the tests pass alone under the same cache state.

## Grounding gaps

- The worker did not open `probe-run-67s.log`, `repro-min-before.log` or `tenth-alone.log`; it relied on `tier1-observation.md`, which summarises them.
- The tenth failing test (`tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message`) runs before the planting file and passes alone. This card does not explain it.
- Only two of the nine tests were reproduced in run 2; the other seven were not run individually after the planting test.
- The search for other planters covered `tests/**/*.py` only, not plugins or scripts outside `tests/`.
- All five documents in `doc-context.md` are marked `unknown` for currency.
