# Hypothesis: the leak is created in one place (the research-runner tests), so the durable repair is one restore step in that file's existing always-on fixture; the product script and the two victim files stay as they are

**Agent**: refactoring-expert (troubleshoot-analyst lens)
**Tier**: 2
**Cause class**: Test infrastructure (test isolation: process-wide state leaked between test files)
**Claim class**: `runtime_behavior`
**Evidence class**: `runtime_repro` (captured by the parent; the worker ran nothing)
**Verdict direction**: `AFFIRM` (agrees with Tier 1 on cause and repair place, and settles the three-way choice)
**Consistency with docs**: aligned
runs-in=SAME-ENV

(Persisted by the parent from the worker's returned card. The worker had no clock, so no timestamp line is carried.)

## Claim

Tier 1 is right. The frozen research runner registers each file it loads in `sys.modules` (Python's table of already-loaded modules) under the bare file name and never removes it. The runner tests point it at a temporary folder holding `models.py` without its data file. The proxy script, when run inside the test process, reuses that foreign entry and gets the built-in minimum model list (producer row P1). The test structure is brittle in exactly one spot: the planting file has no teardown for the table entry, and that is where the repair belongs.

## Evidence

| # | Kind | Source | Content |
|---|------|--------|---------|
| E1 | `source_citation` | `.dev/issues/1104/research/run.py:82-89`, `:581` | `sys.modules[spec.name] = module`, with no removal. Line 581 loads `ctx.root / "src/superclaude/skills/ccsession-tag/models.py"`, so the name is `models`. |
| E2 | `source_citation` | `tests/skills/test_issue_research_runner.py:35-38`, `:640-650` | The always-on fixture `default_config_dir` only clears one environment variable. The fixture `ready` copies `models.py` into `tmp_path/root` without `ccsession-models.json`. No fixture in the file has a wider scope than one test (search for `scope=`: no hits). |
| E3 | `source_citation` | `tests/skills/test_issue_research_jev.py:19-35` | It imports `default_config_dir` by name (line 24), plus `ready`, `measure` and `probe`. One edit to that fixture covers both files. |
| E4 | `source_citation` | `tests/unit/test_ccsession_tiers.py:2983-2985`, `:4738`, `:4953` | A victim reads `models.load()` from its own import, then runs the proxy with `runpy.run_path`, which reads the table entry: two different objects after the leak. The two existing workarounds pin the table entry to the test's own `models` object, so they rely on the proxy reusing whatever is in the table. |
| E5 | `source_citation` | `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:209-212`; `src/superclaude/skills/ccsession-tag/models.py:63`, `:233-243` | The proxy inserts `CCSESSION_DIR` or its own folder at the front of the search path, then `import models as model_data`. `BUNDLED` sits beside the module file. P1 is `return _MINIMAL, "built-in minimum"` at line 243. |
| E6 | `executed_reproducer` | `tier1-observation.md`, runs 1 and 2 (parent-captured) | `2 failed, 1 passed` in 2.25 s. The probe shows the entry becomes a pytest temporary path after `test_the_panel_judges_the_union_and_combines_the_kinds` and is never restored (row M1). |

- behaviour-definition: observed in this run (an `import` reuses a `sys.modules` entry; `spec_from_file_location` neither registers nor removes).
- Producer citation: P1, `src/superclaude/skills/ccsession-tag/models.py:243`, surviving=yes, the only producer.

## Proposed Fix

Change one fixture in `tests/skills/test_issue_research_runner.py` (line 35): `default_config_dir` remembers the `models` entry, yields, then puts it back or removes it if there was none.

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

Keep the fixture name, because the second file imports it by that name. No other file changes.

Verdict on the three candidate places:

- (1) Planting file: chosen. One fixture, two files covered, and the original module object comes back, not just the right file. That matters because run 1 showed the entry is replaced by a new object even when the runner loads the repository's own file.
- (2) Always-on pin in both victim files: rejected as over-building. It needs two more edits and hides the leak from the next test that imports `models`.
- The pins at lines 4738 and 4953 stay. They are harmless, and removing them is a second-file edit with no gain.
- (3) Proxy change: rejected. In a real standalone run the process is new, so a stale `models` entry cannot exist; the condition only arises when tests run the script in-process. Deleting table entries in shipped code to suit tests adds a side effect and puts the `CCSESSION_DIR` choice of folder at risk.
- Restoring every changed table entry: rejected. It would also drop standard-library modules first imported during a test, which can create duplicate module objects. One name is enough for this symptom.

Proof: the run 2 command should give 3 passed, and the nine tests should pass in a full one-process `uv run pytest`.

## Confidence

Self-reported confidence: 0.85

- Evidence grounding: 1.0. Every cited line was read in this run.
- Runtime check: 1.0. Parent-captured reproducer and probe log; the fix itself has not been run.
- Symptom coverage: 0.5. It covers the nine tests, not the tenth failure.
- Reproducibility fit: 1.0. They fail only after the planting file in the same process.
- Fix directness: 1.0. It is teardown at the point of creation.
- Domain coherence: 1.0. Ordinary import caching and fixture teardown.

## Risks

- A future test file that drives the runner's `seat_request` without importing `default_config_dir` would plant the entry again. The nine tests would then fail loudly in a local full run, but not in CI, which splits files across processes (`docs/developer-guide/test-suite-and-ci.md`).
- The other leaked names (`fetch_candidates`, `score`, the check script) stay in the table. Nothing imports them by bare name today.
- If someone renames the fixture, `tests/skills/test_issue_research_jev.py:24` breaks at import, which is loud.

## If I'm wrong, it's probably because...

Some of the nine tests get the foreign module by another route (for example a second planter outside `tests/`), so restoring after the runner tests would not be enough for them.

## Falsification standard

After the fixture change, rerun the run 2 command with the probe. If a session test still fails while `sys.modules["models"].__file__` is the repository file at that test's start, this card is wrong.

## Evidence classification

- **Claim class**: `runtime_behavior`. It depends on test order and process-wide import state.
- **Evidence class**: `runtime_repro`. The reproducer and probe log came from the parent.
- **Runtime check performed?**: yes by the parent, no by the worker (read-only).
- **If REFUTE verdict, coverage statement**: Not applicable (AFFIRM).

## Alternatives considered

- Always-on pin in the two victim files: it works, but it treats the symptom in two places and leaves the leak.
- Proxy drops a foreign `models` entry before importing: a shipped-code change for a test-only condition.
- A new guard test asserting the table is clean: it would depend on test order, and the nine tests already act as the guard in a full local run.

## Grounding gaps

- The fix was not run, and only two of the nine tests were reproduced after the planting test.
- The worker did not open `probe-run-67s.log`; it relied on `tier1-observation.md`.
- The search for other planters covered `tests/` only.
- The tenth failing test is not explained here.
- All five documents in `doc-context.md` are marked `unknown` for currency.
