# Remediation: nine session tool tests fail in a full test run (issue 1903)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/REPORT.md

## Summary

Nine tests in tests/unit/test_ccsession_tag.py and tests/unit/test_ccsession_tiers.py fail when the whole suite runs in one process and pass alone. The research runner at .dev/issues/1104/research/run.py registers every file it loads under its bare file name in sys.modules and never removes it (line 87). Tests in tests/skills/test_issue_research_runner.py make it load a temporary copy of models.py that has no ccsession-models.json beside it. The nine tests later run the proxy script in the test process; its import of models reuses that copy, whose loader returns the built-in minimum list. The runner is frozen and must not be edited, so the repair is in the test file that drives it.

The report's status is partial because an evidence check dropped three wording statements, all corrected; the cause and the repair were verified. The plan is built from it by the worker's own decision after the coordinator did not answer (question msg_3b87c84348da).

## Change

Exactly one file changes: tests/skills/test_issue_research_runner.py. Two edits.

First edit: the always-on fixture at lines 35-38 becomes the following (the first four lines are unchanged, the rest is added).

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

Second edit: one new test appended at the very end of the same file, after test_finishing_counts_what_the_arms_wrote.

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

The fixture keeps its name because tests/skills/test_issue_research_jev.py line 24 imports it by name. The names sys, Path and ROOT already exist in the file (lines 13, 15, 20).

## Files

- tests/skills/test_issue_research_runner.py

## Constraints

- Do not edit .dev/issues/1104/research/run.py or any other file under .dev/issues/1104/research/ (frozen by hash; RUNBOOK.md line 91).
- Do not edit src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py, src/superclaude/skills/ccsession-tag/models.py, tests/unit/test_ccsession_tag.py or tests/unit/test_ccsession_tiers.py.
- No test is deleted, skipped or marked expected-to-fail. No time limit is raised.
- Use uv for every Python command.
- Do not run the full test suite inside the plan: it takes about 75 minutes and the worker runs it once, after the plan, as the regression gate, after telling the coordinator.
- Do not commit, push or stage inside the plan; the worker's submit steps do that.

## Acceptance

- The short selection gives 3 passed: uv run pytest -p no:cacheprovider -q --tb=line "tests/skills/test_issue_research_runner.py::test_the_panel_judges_the_union_and_combines_the_kinds" tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases "tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids" (before the change it gives 2 failed, 1 passed).
- This command exits 0 with no failure, including the new guard test (about 10 minutes): uv run pytest -p no:cacheprovider -q tests/skills/test_issue_research_jev.py tests/skills/test_issue_research_runner.py tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py
- The guard is shown to detect the leak: with the added restore lines of the fixture temporarily removed, uv run pytest -p no:cacheprovider -q tests/skills/test_issue_research_runner.py fails on test_no_runner_test_leaves_a_copy_of_models_behind; the output of that run is saved as /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/guard-fails-without-restore.log, and the restore lines are put back before any later step.
- uv run ruff check tests/skills/test_issue_research_runner.py reports no error.
- The change is limited to the files listed under Files (git status shows no other tracked file changed).
- No new lint or type errors introduced.

## Risks

- The guard test proves something only when it runs as the last test of its file in the same process as the leaking tests; run alone or reordered it passes without proving anything.
- A new runner test file that runs after this file and does not import the fixture is not protected.
- The tenth test that failed in the earlier full run (tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message) has a different, unknown cause and is out of scope.

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/tier1-hypothesis.md
- Merged fix proposal: /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/adversarial/merged-output.md
- Issue summary: /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/issues/1903/issue-summary.md

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure.)
