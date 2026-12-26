# Fix (merged): restore the module table entry in the always-on fixture, plus one guard test

## Problem statement

<!-- Source: Base (variant-2-original) -->

Nine tests in `tests/unit/test_ccsession_tag.py` and `tests/unit/test_ccsession_tiers.py` fail in a one-process full test run and pass alone. Cause (observed, 2.25 s reproduction): `.dev/issues/1104/research/run.py:82-89` `load_module` registers every file it loads in `sys.modules` under the bare file name and never removes it. Tests in `tests/skills/test_issue_research_runner.py` (fixture `ready`, lines 640-650) make it load a temporary copy of `models.py` that has no `ccsession-models.json` beside it. The nine tests later run `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` in the test process; its `import models` (line 212) reuses the temporary copy, and `load()` returns the built-in minimum list (`models.py:243`).

## Proposed change

<!-- Source: Base (variant-2-original), modified per Change 1 -->

One file, two places: `tests/skills/test_issue_research_runner.py`.

1. The fixture at lines 35-38 (same change as Fix 1):

```python
@pytest.fixture(autouse=True)
def default_config_dir(monkeypatch):
    """The runner reads the fake home unless a test moves the settings itself."""
    monkeypatch.delenv("CLAUDE_CONFIG_DIR", raising=False)
    before = sys.modules.get("models")
    yield
    # The frozen runner registers models.py by bare name and never removes it.
    if before is None:
        sys.modules.pop("models", None)
    else:
        sys.modules["models"] = before
```

2. One new test at the end of the same file:

```python
def test_no_runner_test_leaves_a_copy_of_models_behind():
    """Issue 1903: a leaked temporary models module breaks the session tool tests."""
    leaked = sys.modules.get("models")
    path = getattr(leaked, "__file__", None)
    assert leaked is None or (
        path is not None
        and Path(path).resolve() == ROOT / "src/superclaude/skills/ccsession-tag/models.py"
    )
```

The fixture keeps its name because `tests/skills/test_issue_research_jev.py:24` imports it by name, so both files are covered.

## Evidence

<!-- Source: Base (variant-2-original) -->

- `.dev/issues/1104/research/run.py:87` `sys.modules[spec.name] = module`; `:581` loads the session tool's `models.py`.
- Captured run: `2 failed, 1 passed in 2.25s` for the planting test followed by two of the nine (repro-min-before.log).
- Probe log: the entry becomes a pytest temporary path after `test_the_panel_judges_the_union_and_combines_the_kinds` and is never restored (probe-run-67s.log). Without the restore, the entry at the end of the file is a temporary copy, so the guard test would fail when the file runs in order.

## Risks

<!-- Source: Base (variant-2-original), modified per Change 2 -->
<!-- Source: Base (variant-2-original), modified per Change 3 -->
<!-- Source: variant-1-original, Risks, merged per Change 4 -->

- The guard test proves nothing when it runs apart from the planting tests (for example alone, or on another worker in a parallel split); it then passes trivially. It passes when no module is registered under the name and when the repository's own file is; it fails for any other entry. The guard only proves something when it runs as the last test of its file, in the same process as the planting tests. Run alone, with a reordering plugin or on another worker, it passes without proving anything.
- Other names the runner registers (`score`, `fetch_candidates`, the check script) stay; nothing imports them by bare name.
- A new runner test file that forgets to import the fixture is not protected by either the fixture or the guard.

## Test plan

<!-- Source: Base (variant-2-original), modified per Change 5 -->

- The 2.25 s reproduction command gives 3 passed.
- `uv run pytest -p no:cacheprovider -q tests/skills/test_issue_research_runner.py tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py` passes, including the new guard test.
- With the restore lines removed again (checked once by hand during implementation, then put back), the guard test fails when the file runs whole. The output of that run must be saved to `guard-fails-without-restore.log` in the troubleshoot output folder.
- One full `make test` exits 0.

## Documented constraints to honor

<!-- Source: Base (variant-2-original) -->

### Restrictions / decisions that constrain the fix

- `.dev/issues/1104/research/RUNBOOK.md:91` (run.py and other frozen files) — "From here on, do not change the runner, the scorer, the manifest, the cases, the check's own files, or these settings in your Claude Code user settings file: hooks, permissions, env, outputStyle, enabledPlugins, effortLevel, alwaysThinkingEnabled. Any change needs `freeze --replace` and a rerun of every `measure` command:"
- `.dev/issues/1104/research/RUNBOOK.md:28` (run.py) — "Change this in `run.py` only together with a new freeze."
- `.dev/issues/1104/research/RUNBOOK.md:153` (commits under the research folder) — "Committing `.dev/issues/1104/research/` needs the coordinator's go. Never commit `research/data/`: it holds issue text and model replies."
- `.dev/issues/1104/research/run.py:955` (check_freeze) — "raise Stop(f\"differs from the freeze: {name}\")"
- `.dev/issues/1104/research/run.py:87` (load_module) — "sys.modules[spec.name] = module  # dataclasses look their module up by name"
- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:210` (proxy module lookup) — "0, os.environ.get(\"CCSESSION_DIR\") or os.path.dirname(os.path.abspath(__file__))"

### Re-frame signals

- The frozen research runner must not be edited, so the repair of the leak belongs in the tests that drive it (or in how the consumer loads the module), not in run.py.
- No document declares the observed behavior (a test leaving a foreign `models` module behind) as intended; the failing tests assert documented model data, so the nine tests are right and the leak is the defect.
- A proxy-side change must keep honoring CCSESSION_DIR.
