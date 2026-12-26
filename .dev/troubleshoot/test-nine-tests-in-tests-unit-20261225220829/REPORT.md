# Troubleshoot Report

**Target**: Nine tests in tests/unit/test_ccsession_tag.py and tests/unit/test_ccsession_tiers.py fail in every full local test run but pass when the two files run alone
**Type**: test
**Tier reached**: 2
**Confidence**: 0.92
**Status**: partial
**Escalation reason**: forced_by_depth_deep
**Test is wrong**: false
**Behavior is documented**: false
**Doc context card**: .dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/doc-context.md
**Duration**: 3695
**Date**: 2026-12-25T23:10:04Z

---

> ⚠ **Diagnosability Caveat**: Your hypothesis depth was constrained by insufficient evidence. See
> Diagnosability Context and pending evidence in Next Steps below. Execution remains subject to
> capability, authorization, transport and round-cap restrictions.

> Note added 2026-12-26: the status stayed `partial` because the second evidence check dropped three statements, which are corrected in the text below (Grounding Gaps). The coordinator then chose to build the repair plan from this partial report (`.dev/tasks/done/TASK-WF-remediationSourc-20261225-233905/source.md`, line 15); the repair is in pull request 1916.

## In plain words

Background: Nine tests of the session tool (the program that names and resumes Claude sessions) fail whenever the whole test suite runs in one process, and pass when run alone. The cause is found and reproduced in 2.25 seconds: tests of a research runner leave a temporary copy of a module called `models` behind in the test process, and the nine tests then pick up that copy, which has no data file beside it.
What each answer does: Build the plan from this report: a repair plan is written for one test file (a fixture that puts the module entry back after every test, plus one guard test) and sent for approval. Run the diagnosis again first: about an hour more, for a report without the three corrected statements. Stop: nothing changes and the nine tests keep failing in full runs.
Risks: The repair touches only a test file. The guard test proves something only when it runs after the leaking tests in the same process. A tenth test that failed in the earlier full run has a different cause and is not repaired here, so a full run may still fail on that one test.

## Summary

Nine session tool tests fail in a one-process run because an earlier test file leaves a temporary copy of the `models` module registered in the process-wide module table. The research runner under `.dev/issues/1104/research/` registers every file it loads by bare name and never removes it; its tests make it load a copy of `models.py` in a temporary folder with no data file, and the proxy script run by the nine tests then imports that copy and falls back to a built-in minimum model list. The runner is frozen and must not be edited, so the repair is in the tests that drive it: the always-on fixture restores the entry after each test, and one guard test fails if the leak returns. The tenth failing test of the earlier full run does not share this cause as far as shown: it runs before the leaking file and passes alone.

## Documentation Context

- **Relevant refs**: .dev/issues/1104/research/RUNBOOK.md
- **Documented behavior**: no document declares a leaked `models` module as intended; the nine tests assert documented model data.
- **Restrictions honored**: the research runner and its other frozen files are not changed (RUNBOOK.md:91); nothing under `.dev/issues/1104/research/` is committed.
- **Restrictions overridden**: None
- **Card path**: .dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/doc-context.md

## Diagnosability Context

**Verdict**: insufficient
**Complexity classification**: trivial
**Captured-bytes (failing run)**: n/a

Existing instrumentation: none. Neither the proxy nor `models.load()` reports which copy of the module or which data source is in use. Gap: the silent fallback to the built-in minimum gives no signal. Implication: the cause could not be read from the failing output alone, so one measurement was added at the invocation site (a temporary pytest plugin outside the repository that logs the module table entry after every test); it was run in this invocation and observed the leak directly. No hard stop (complexity trivial).

(Full card: /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/diagnosability-context.md)
(Tasklist (informational): /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/diagnosability-tasklist.md)

## Diagnosis

**Root cause**: Tests of the frozen research runner leave a temporary copy of `models.py` registered as `sys.modules["models"]`; the proxy script run in-process by the nine tests imports that copy, which cannot read its data file and returns the built-in minimum list.

**Cause class**: test isolation (shared process state left behind by an earlier test)

**Detailed explanation**: `load_module` in the research runner registers each loaded file under its bare file name and never removes it (evidence 1). `seat_request` loads the session tool's `models.py` from the runner's root (evidence 2); in tests using the `ready` fixture that root is a temporary folder holding a copy of `models.py` and no `ccsession-models.json` (evidence 3). In the probe run the temporary copy first appears at `test_the_panel_judges_the_union_and_combines_the_kinds` and later records show further temporary copies (evidence 8); in the short selection that one test is enough to leave the copy behind (evidence 13). The nine tests run the proxy inside the test process; its `import models` reuses the entry (evidence 5). In the failing selection the registered copy has no bundled data file and its `load()` returns the built-in minimum for the two session tool tests that were probed (observed, evidence 13; the source line is evidence 6; by that source a downloaded copy must also be unreadable in the test's environment for the minimum to be returned), and the tests fail (evidence 9, 10). For the other seven of the nine the data source was not captured; it is inferred from their failing together in the same run (evidence 10). Run alone, the same tests see the repository's own module, whose `load()` returns the bundled data, and pass (evidence 11, 14).

The tenth test of the earlier full run (`tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message`) is listed before the nine in the earlier full run's failure summary and its file sorts before the leaking file (evidence 15), and it passes alone (evidence 12). It does not share this cause as far as shown; why it failed in that full run is not established.

## Evidence

1. `.dev/issues/1104/research/run.py:87` — `sys.modules[spec.name] = module  # dataclasses look their module up by name`
2. `.dev/issues/1104/research/run.py:581` — `models = load_module(ctx.root / "src/superclaude/skills/ccsession-tag/models.py")`
3. `tests/skills/test_issue_research_runner.py:640` — `@pytest.fixture` / `def ready(tmp_path):` copies `"src/superclaude/skills/ccsession-tag/models.py"` into the temporary root (lines 640-650); no `ccsession-models.json` is copied beside it.
4. `tests/skills/test_issue_research_runner.py:35` — `@pytest.fixture(autouse=True)` / `def default_config_dir(monkeypatch):` (lines 35-38), the always-on fixture; `tests/skills/test_issue_research_jev.py:24` imports it: `default_config_dir,  # noqa: F401`
5. `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:212` — `import models as model_data  # noqa: E402`
6. `src/superclaude/skills/ccsession-tag/models.py:243` — `return _MINIMAL, "built-in minimum"`
7. `tests/unit/test_ccsession_tiers.py:4737` — `# Another test file may leave a temporary copy of models in sys.modules.` (an existing local workaround in two tests, lines 4737-4738 and 4953)
8. Command: `uv run pytest` over `tests/skills/test_issue_research_runner.py` plus one of the nine, with the temporary probe plugin → `probe-run-67s.log` (a filtered, line-shortened copy of the probe's change records; it holds no pytest result line): from line 11 on, every recorded value (each shortened line shows the value before that test's change) is a path under `/tmp/pytest-of-coder/` ending in `/root/src/superclaude/skills/ccsession-tag/models.py`, first for `test_the_panel_judges_the_unio0`; no later record shows the repository path coming back. The last record is cut off, so the final state is not in this log; item 13 shows it for the short selection.
9. Command: `uv run pytest -p no:cacheprovider -q --tb=line "tests/skills/test_issue_research_runner.py::test_the_panel_judges_the_union_and_combines_the_kinds" tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases "tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids"` → `repro-min-before.log`: `2 failed, 1 passed, 1 warning in 2.25s`
10. Command: `uv run pytest -p no:cacheprovider -q --tb=line tests/skills/test_issue_research_runner.py tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py` → `repro-three-files-before.log`: `9 failed, 999 passed, 1 warning in 593.94s (0:09:53)`, the same nine test names as the issue.
11. Command: `uv run pytest -p no:cacheprovider -q --tb=line tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py` → `control-two-files-alone.log`: `902 passed, 1 warning in 508.90s (0:08:28)`, `exit=0`
12. Command: the tenth test alone → `tenth-alone.log`: `1 passed, 1 warning in 9.81s`
13. Command: the command of item 9 with a second temporary probe (`-p ic1903_src`, records after each test body which copy is registered and what its `load()` returns) → `source-probe-failing.log`: for both session tool tests `file=/tmp/pytest-of-coder/pytest-1819/test_the_panel_judges_the_unio0/root/src/superclaude/skills/ccsession-tag/models.py bundled_exists=False load_source='built-in minimum'`; `source-probe-failing.stdout.log`: `2 failed, 1 passed, 1 warning in 86.46s (0:01:26)`, `exit=1`.
14. Command: the same two session tool tests alone with the same probe (reference arm) → `source-probe-reference.log`: `file=/home/coder/workspaces/worktrees/IronClaude/issue-1903/src/superclaude/skills/ccsession-tag/models.py bundled_exists=True load_source='bundled'` for both; `source-probe-reference.stdout.log`: `2 passed, 1 warning in 0.86s`, `exit=0`.
15. `/tmp/ic1671/impl/make-test-clean.log:2077` — `FAILED tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message`, listed before the nine in that run's failure summary (lines 2078-2086); its file name sorts before `test_issue_research_runner.py` in the same folder.

## Evidence logs kept out of git (added 2026-12-26, after the review of pull request 1916)

This section and the note under the header were added after publication; `REPORT.md.draft` is the text as it was validated, without them.

The log files this record cites sit beside it on the work machine and are not in the pull request: `.gitignore:86` (`*.log`) keeps them out, and they were not force-added. They are listed here with line count and sha256 in the way the owner's rule for generated logs asks (chat, 2026-12-23, as relayed and recorded by the coordinator: "no files longer than 1000 lines kept out but only log files ir evidence, not code or planning docs. just generated artifacts"). All of them are in the folder `/home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/`; the full local path is that folder plus the file name. The worktree must be archived before it is removed, or these files are lost.

| File | Cited by | Lines | sha256 |
|---|---|---|---|
| `probe-run-67s.log` | evidence 8 | 24 | `f9deb55515a824dad63f5c10d913035cb4183e96f39d71cfbba1185b966ca473` |
| `repro-min-before.log` | evidence 9 | 5 | `5e1b996289e2480b5d36c191bc0b50f3a9700aaaa6260784140677681c523460` |
| `repro-three-files-before.log` | evidence 10 | 60 | `e46fbbb4cf29e93f7af993ebd0a1cc4b255fbf8733851116fbce5cd78b1e59b0` |
| `control-two-files-alone.log` | evidence 11 | 21 | `87383dd4c59fe37558e38048749ab68cf4b6bed2698b1273272200448b532324` |
| `tenth-alone.log` | evidence 12 | 10 | `7c477d5ce0fca8ddf0a6f0942c2dc4d5c2223c52b95f9ba12ed5b2f98512f264` |
| `source-probe-failing.log` | evidence 13 | 3 | `b3891761e5c8a460b8fca579632d6aac013a78cbbc8b975473abc574b058290b` |
| `source-probe-failing.stdout.log` | evidence 13 | 27 | `3dd09c6d5e35a5a28f477dc2fe015cf1fdc8c50dff2a1acc3254e36effc74caa` |
| `source-probe-reference.log` | evidence 14 | 2 | `20fd95a1c51918ea41d81e1482868399db4079314cae560f260008ce191c647f` |
| `source-probe-reference.stdout.log` | evidence 14 | 10 | `588dc863cbc09b22e1e9fd82311758d01239148b239076cabc12370cbfbaf7c5` |
| `audit.log` | Audit section | 45 | `4c788cd12a4896823bfc59ad2c7651a9012fcf56e1f903da475af72eb43ef480` |
| `guard-fails-without-restore.log` | Test to verify | 20 | `b0dbad9f0d9ecc3f5ce1f0e4dd1df583b35d09fea1b9df4fd449314d0bc8aa46` |
| `other-leak-search.log` | not cited in this report (follow-up search) | 44 | `f2a76821a12119462e1330ef119546e609f20489d20ad381720f9a8fbf3ba02f` |

`guard-fails-without-restore.log` is the one of these that is in the branch, as the copy `.dev/tasks/done/TASK-WF-remediationSourc-20261225-233905/artifacts/t4-guard-fails-without-restore.log`. The earlier run's log of evidence 15 (`/tmp/ic1671/impl/make-test-clean.log`) was never in this folder and is not listed.

The lines the "before" claims rest on, quoted from the files above (file name, line numbers, text):

- `repro-min-before.log` lines 3-5 (evidence 9):

```text
FAILED tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases
FAILED tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids
2 failed, 1 passed, 1 warning in 2.25s
```

- `repro-three-files-before.log` lines 50-60 (evidence 10):

```text
FAILED tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases
FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[ordinary]
FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[show-all]
FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[member-models]
FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[restricted]
FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[compact-override]
FAILED tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[individual]
FAILED tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids
FAILED tests/unit/test_ccsession_tiers.py::test_show_all_window_map_names_the_ids_the_picker_shows
9 failed, 999 passed, 1 warning in 593.94s (0:09:53)
exit=1
```

- `control-two-files-alone.log` lines 20-21 (evidence 11):

```text
902 passed, 1 warning in 508.90s (0:08:28)
exit=0
```

- `tenth-alone.log` line 10 (evidence 12): `1 passed, 1 warning in 9.81s`
- `source-probe-failing.log` lines 2-3 (evidence 13), and `source-probe-failing.stdout.log` lines 26-27: `2 failed, 1 passed, 1 warning in 86.46s (0:01:26)`, `exit=1`:

```text
AFTER-CALL tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases: file=/tmp/pytest-of-coder/pytest-1819/test_the_panel_judges_the_unio0/root/src/superclaude/skills/ccsession-tag/models.py bundled_exists=False load_source='built-in minimum' models_count=0
AFTER-CALL tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids: file=/tmp/pytest-of-coder/pytest-1819/test_the_panel_judges_the_unio0/root/src/superclaude/skills/ccsession-tag/models.py bundled_exists=False load_source='built-in minimum' models_count=0
```

- `source-probe-reference.log` lines 1-2 (evidence 14), and `source-probe-reference.stdout.log` lines 9-10: `2 passed, 1 warning in 0.86s`, `exit=0`:

```text
AFTER-CALL tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases: file=/home/coder/workspaces/worktrees/IronClaude/issue-1903/src/superclaude/skills/ccsession-tag/models.py bundled_exists=True load_source='bundled' models_count=0
AFTER-CALL tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids: file=/home/coder/workspaces/worktrees/IronClaude/issue-1903/src/superclaude/skills/ccsession-tag/models.py bundled_exists=True load_source='bundled' models_count=0
```

- `probe-run-67s.log` (evidence 8) is not quoted: its lines are long, cut-off change records, and the same observation is captured whole by evidence 13.

**The full-suite figure of the pull request.** The pull request text gives "54140 passed, 93 skipped, 10 xfailed, exit code 0" for the full test run after the repair (commit `fdcd5adc3`; it was not run again after commit `794f9577a`). That line is line 2015 of `/home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/issues/1903/regression-test.log`: `=== 54140 passed, 93 skipped, 10 xfailed, 45 warnings in 4870.74s (1:21:10) ====`. The file has 2016 lines, sha256 `cc53be288460c277a2a1b5ba50f7d5c520069944b80fabd1c465555bc1c91beb`, and is kept out of git: it is a generated log over 1000 lines, and the folder `.dev/issues/` is never staged in this repository.

## Proposed Fix

One file changes: `tests/skills/test_issue_research_runner.py`. No test is deleted, skipped or marked expected-to-fail; no time limit changes.

1. The always-on fixture at lines 35-38 becomes:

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

The fixture keeps its name because `tests/skills/test_issue_research_jev.py:24` imports it by name, so both files that drive the runner are covered.

**Files to change**:
- `tests/skills/test_issue_research_runner.py` — restore `sys.modules["models"]` in the always-on fixture; add one guard test at the end.

**Test to verify**:
- The command of evidence 9 gives 3 passed (it gives 2 failed, 1 passed today).
- `uv run pytest -p no:cacheprovider -q tests/skills/test_issue_research_jev.py tests/skills/test_issue_research_runner.py tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py` passes, including the new guard test.
- `uv run pytest tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py -q` passes.
- With the restore lines removed once by hand and then put back, the guard test fails when the file runs whole; that output is saved as `guard-fails-without-restore.log` in this folder.
- In one full `make test`, the nine named tests pass. The run exits 0 unless a test shown unrelated to this cause fails (the tenth test is such a candidate).

**Apply with**: a plan built from this report with `/sc:workflow`, then `/sc:implement`, once the coordinator allows it (see Next Steps).

## Alternative Fixes Considered

- **Fix 1 — fixture change only, no guard test** (from the fix debate, variant 1)
  - Rejected because: nothing in the suite would fail if the restore were later removed, except the nine tests in a one-process full run. Scores: 22 of 30 against 23 of 30; the debate did not converge (5 of 7 points, 71%), so the choice rests on the score and the debate tiebreaker.
- **Fix — edit `load_module` in the research runner so it does not leave the entry behind**
  - Rejected because: the runner is frozen by hash; any change needs a new freeze and a rerun of every measurement (RUNBOOK.md:91).
- **Fix — change how the proxy or the two session test files load `models`**
  - Rejected because: it treats the victims, not the cause; a production file would change for a test-only fault, and the proxy must keep honoring its folder setting.

## Risk + Rollback

- **Likelihood of regression**: low, in tests/skills only. The restore runs after every test of the two runner test files and puts back exactly what was there before the test.
- **Test coverage of the changed code**: good. The nine tests and the guard test cover it in a one-process run. The guard proves something only when it runs as the last test of its file in the same process as the leaking tests; run alone, reordered or on another worker it passes without proving anything.
- **Rollback**: revert the one commit; only one test file changes.
- A new runner test file that runs after this file and does not import the fixture is not protected.

## Follow-up tasks

- The silent fallback in `models.load()` and the proxy gives no signal when the built-in minimum is used. Suggested type: observability. Pointer: `src/superclaude/skills/ccsession-tag/models.py:243`.
- The frozen runner still registers modules under bare names (`models`, `score`, `fetch_candidates`, the check script); repair it at the next freeze. Suggested type: bug. Pointer: `.dev/issues/1104/research/run.py:87`.
- The two local workarounds in the tiers file become unnecessary after the repair. Suggested type: refactor. Pointer: `tests/unit/test_ccsession_tiers.py:4737`.
- The tenth test of the earlier full run needs its own diagnosis if it fails again. Suggested type: test.

## Grounding Gaps

- The repair has not been run: "the nine pass after the change" is reasoning from source and from the before-runs, to be observed during implementation.
- The cause of the tenth test's failure in the earlier full run is not established; only that it runs before the leaking file and passes alone.
- The earlier full-run log (`/tmp/ic1671/impl/make-test-clean.log`, 10 failed, 53749 passed) is a prior artifact outside this folder and was not re-run.
- The fix debate did not converge (71%, threshold 80%); two points stayed open: S-001 (layout, presentation only) and C-002 (wording of the remaining-risk statement). Adding the guard test (C-001) was settled for adding it. An earlier wrong description of these two points in adversarial/adversarial/base-selection.md was corrected after the second validation; debate-transcript.md is the record.
- The first evidence validation suggested `partial`: one quoted result was not in the log named for it (the probe log holds no pytest result line; the quote is removed), and the "built-in minimum" outcome was stated without a captured observation. Two short runs with a second temporary probe then captured it (evidence 13, 14) and the draft was validated again; both validation results are kept (evidence-validation-round1.md, evidence-validation.md).
- The second probe's `models_count` field reads 0 in both arms because it looks up a key the data does not have; it is not used as evidence.
- `tenth-alone.log` does not print the test's name; its line 2 (`REAL CLI (simulated coordinator, scripted gateway): ...`) is printed at `tests/skills/test_api_error_recovery_run.py:541`, inside the named test.
- The second evidence validation dropped three statements (the "first such test" wording, the description of the open debate points, and a reference to a command that was not recorded); each is corrected above and the status is `partial` for that reason.
- The first probe log's shortened lines show the value before each change, not after it.
- The short selection took 2.25 s without the second probe and 86.46 s with it; the difference is not explained and no result depends on it.
- The independent review of the merged proposal returned FAIL on a Medium wording finding with no blocking finding; all four of its findings are applied in this report as wording.

## Next Steps

- Diagnosability tasklist: the one core row (M1) was observed in this run; no measurement row is pending. The evidence still owed is the run of the repair itself (see Grounding Gaps).
- The status is `partial` (three statements were dropped by the second evidence validation and corrected; the cause and the repair themselves were verified). The troubleshoot skill builds its remediation plan only from a `success` report, so it stops here. The coordinator decides whether the plan is built from this report with `/sc:workflow` directly, or the diagnosis is run again first.

## Audit

- **Hypothesis cards**: tier1-hypothesis.md, tier2-refactoring-expert-hypothesis.md, tier2-quality-engineer-hypothesis.md, tier2-root-cause-analyst-hypothesis.md
- **Adversarial artifacts** (Tier 2 only): adversarial/adversarial/ (merged output: adversarial/merged-output.md)
- **Self-review** (Tier 2 only): raw verdict FAIL, no blocking finding, consumed as OK with notes (self-review.md)
- **Audit log**: audit.log

## Pipeline Hardening Closure

Pipeline hardening not applicable: the defect is state shared between test files inside one test process; no product pipeline boundary carries it. Boundary scan: pipeline-hardening-hc0.md.
