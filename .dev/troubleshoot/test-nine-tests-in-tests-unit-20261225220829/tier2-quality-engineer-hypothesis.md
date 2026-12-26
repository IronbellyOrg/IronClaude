# Hypothesis: the research-runner tests leave a temporary copy of `models` in Python's table of loaded modules; restoring that one name in the file's always-on fixture is the right and complete fix, and it needs one small regression check beside it

**Agent**: quality-engineer
**Tier**: 2
**Cause class**: Test infrastructure (test isolation: process-wide state leaked between test files)
**Claim class**: `runtime_behavior`
**Evidence class**: `runtime_repro` (captured by the parent; the worker ran nothing)
**Verdict direction**: `AFFIRM`
**Consistency with docs**: aligned
runs-in=SAME-ENV

(Persisted by the parent from the worker's returned card. The worker had no clock, so no timestamp line is carried.)

## Claim

I agree with the Tier 1 card and extend it. The frozen runner's loader registers each file it loads in `sys.modules` (Python's table of loaded modules) under the bare file name and never removes it. The runner tests point it at a temporary folder holding `models.py` without its data file, so later the proxy script's `import models` gets that copy and falls back to the built-in minimum list (producer row P1, `src/superclaude/skills/ccsession-tag/models.py:243`, surviving=yes). Restoring only the name `models` after every test in the planting file is the correct scope; a restore of every changed entry would be less safe, not more.

## Evidence

| # | Kind | Source | Content |
|---|------|--------|---------|
| E1 | `source_citation` | `.dev/issues/1104/research/run.py:82-89`, `:581` | `sys.modules[spec.name] = module`, no removal. Line 581 loads `ctx.root / "src/superclaude/skills/ccsession-tag/models.py"`, so the name is `models`. |
| E2 | `source_citation` | `tests/skills/test_issue_research_runner.py:35-38`, `:640-650` | The always-on fixture `default_config_dir` only clears one environment variable. The fixture `ready` copies `models.py` into a temporary root with no JSON file. |
| E3 | `source_citation` | `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:212`, `:227`; `src/superclaude/skills/ccsession-tag/models.py:63`, `:239-243` | `import models as model_data`, then `model_data.load()`. The data file is looked up beside the module file. P1 is the fallback return. |
| E4 | `source_citation` | `tests/skills/test_issue_research_jev.py:24` | `default_config_dir,  # noqa: F401` is imported by name, so the second file gets the same always-on fixture. Its tests use `probe`, `ready` and `measured` (lines 26-32), which reach the planting path. |
| E5 | `source_citation` | `tests/unit/test_ccsession_tiers.py:4737-4738`, `:4953` | `# Another test file may leave a temporary copy of models in sys.modules.` then `monkeypatch.setitem(sys.modules, "models", models)`. Two tests were already patched one by one for this same leak. |
| E6 | `executed_reproducer` | `tier1-observation.md`, runs 1, 2 and 4 | Run 2: `2 failed, 1 passed` in 2.25 s. Run 1: the entry becomes a pytest temporary path from `test_the_panel_judges_the_union_and_combines_the_kinds` on (row M1). Run 4: at collection the entry is the repository file, imported by `tests/unit/test_ccsession_tag.py`. |

- behaviour-definition: observed in this run.
- Search for other planters of `models`: none found. One pattern over every `*.py` in the worktree (bare `import models`, `sys.modules["models"]`, a loader call naming `"models"`) hit four lines: the proxy line 212, the two victim files (`tests/unit/test_ccsession_tag.py:35`, `tests/unit/test_ccsession_tiers.py:36`), and `.dev/issues/392/e2e/run.py:25`, which no file under `tests/` references. `src/superclaude/pytest_plugin.py` has no match for `sys.modules` or `models`. `tests/skills/test_model_alias_policy.py:64` uses `runpy.run_path`. No `conftest.py` under `tests/` registers `models`.

## Proposed Fix

Change one fixture and add one test, both in `tests/skills/test_issue_research_runner.py`.

- Fixture (lines 35-38): keep the name `default_config_dir` so the second file's import still picks it up. After the existing `monkeypatch.delenv` line add `before = sys.modules.get("models")`, then `yield`, then put it back: `sys.modules["models"] = before` if there was one, otherwise `sys.modules.pop("models", None)`. Add a one-line comment saying why.
- Regression check (end of the same file): a new test `test_no_runner_test_leaves_a_copy_of_models_behind` asserting that `sys.modules.get("models")` is either absent or has `__file__` equal to `ROOT / "src/superclaude/skills/ccsession-tag/models.py"`.
- Proof: the run 2 command gives 3 passed, and the nine tests pass in a full `uv run pytest`.

Answers to the lens questions:

- Is the fixture the right place? Yes. It is function-scoped and always-on, so it is set up before `ready`, `ctx` and `panel` and torn down after them. Neither research test file has a wider-scoped fixture that could plant outside it.
- Does it put back the right object? Yes. In a full run the saved value is the object the two victim files imported at collection (run 4). The proxy then shares that object with the victims, exactly as when they run alone.
- Module-level `score.py` load (line 1158) and the other planted names (`fetch_candidates`, `score`, `comment_scan`, from `run.py:94`, `:1766`, `:2370`, `:2392` and `finish.py:285`): not part of this fault. A search of `tests/` for a bare import of any of them found none. A fixture cannot undo a collection-time load anyway.
- Snapshot and restore every changed entry? No. It would also evict modules a test imported normally for the first time. They would be imported again later as second copies, and class identity checks would then fail in unrelated tests.
- Harden the two victim files? Not needed once the source is clean. The two existing per-test pins can stay.

## Confidence

Self-reported confidence: 0.9

- Evidence grounding: 1.0. Every cited line was read in this run.
- Runtime check: 1.0. Parent-captured reproducer (run 2) and per-test probe (run 1). The fix itself has not been run.
- Symptom coverage: 0.5. It covers the nine tests, not the tenth failure.
- Reproducibility fit: 1.0. They fail only after the planting file in the same process.
- Fix directness: 1.0. It removes the leak at the only place that creates it.
- Domain coherence: 1.0. This is ordinary import caching.

## Risks

- If someone renames the fixture or drops the "unused" import at `tests/skills/test_issue_research_jev.py:24`, the second file loses the cleanup silently.
- The new check passes without proving anything when it runs before or apart from the planting tests. That happens under the parallel split described in `tests/conftest.py:97`. It only bites in a one-process run, which is where the fault occurs.
- The other leaked names stay in the table. They are harmless today, but a future test importing `score` or `fetch_candidates` by bare name would hit the same trap.

## If I'm wrong, it's probably because...

Something that runs between the planting file and the two victim files, which a static search cannot see, replaces `models` again (a generated or child-loaded script), so cleaning this one file is not enough.

## Falsification standard

After the change, rerun the run 2 command. If either session test still fails while the probe shows `sys.modules["models"].__file__` is the repository file at that test's start, this hypothesis is wrong.

## Evidence classification

- **Claim class**: `runtime_behavior`. It depends on test order and process-wide import state.
- **Evidence class**: `runtime_repro`. Supplied by the parent in `tier1-observation.md`.
- **Runtime check performed?**: yes, by the parent; the worker is read-only.
- **If REFUTE verdict, coverage statement**: Not applicable (AFFIRM).

## Alternatives considered

- Pin `models` in the always-on fixtures of the two victim files (`tests/unit/test_ccsession_tag.py:43`, `tests/unit/test_ccsession_tiers.py:112`): it works and guards against any future planter, but needs two files and leaves the leak in place.
- Restore a fixed list of all four planted names: harmless, but nothing fails on the other three today, so it is extra scope.
- Load the sibling by file path in the proxy: rejected, because it changes shipped code to cure a test-only leak.

## Grounding gaps

- The worker did not open `probe-run-67s.log`, `repro-min-before.log` or `tenth-alone.log`; it relied on `tier1-observation.md`.
- It did not trace `probe`, `measure` or `measured` down to `seat_request` line by line for the second file. Run 1 shows `probe` replaces the entry, which is enough for the fixture to matter there.
- That an imported always-on fixture applies in the importing file is standard pytest behaviour, not observed in this run.
- The tenth failing test is not explained by this card.
- Only two of the nine tests were reproduced in run 2.
- All five documents in `doc-context.md` are marked `unknown` for currency.
