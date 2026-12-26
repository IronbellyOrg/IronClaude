# Reviewer brief: reviewer-2 (qa)

You are a read-only reviewer of a repair PLAN before it is executed (pre-execution review). Nothing has been
implemented yet. Review the plan against its source document and against the real code, as an independent
reader who did not write it. Look for concrete defects: a task that cannot be carried out as written, an
acceptance check that cannot pass or proves nothing, a source requirement no task covers, a contradiction
between plan and source or between plan and code, a wrong file, symbol or line, a safety or data-loss risk.
A result with no finding is valid: then say what you checked. Do not invent a finding.

Grade each finding by what changes if the flawed text is corrected: blocking only when a decision, required
behaviour, acceptance check or quoted number the plan rests on would change, when a required part is missing in
substance, or when following the text would lose data or break a safety boundary. A real weakness nothing rests
on is MAJOR with blocking false. Wording, format, a wrong line number on a true statement is MINOR.

Plan under review (cite it with role plan): .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/TASK-WF-remediationSourc-20261225-231821.md
Source document (cite it with role spec): .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/source.md
You may Read and Grep these and the repository files named in them. Change nothing and run nothing.

Your lens (qa): coverage and acceptance. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Check that every acceptance statement of the source has a task check that can actually be run and can fail.

Return one review card as text: a short "What I checked" list, your findings in prose with file and line
evidence, then the findings block described below. A card with no finding still ends with the heading and an
empty findings-v2 block.

## T1 card excerpt

### Coverage

- The spec carries no labelled requirement id (0 parsed rows). A separate requirements pass listed 21 requirement statements, each with a verbatim quote and a line (artifacts/inferred-rows.json); all 21 quotes match their cited lines.
- Word-containment matching (threshold 0.6) against the four tasks and the plan-wide Constraints section treated as one item: 20 of 21 matched (coverage of the union 0.9524). Table: artifacts/coverage-matrix.json.
- Unmatched: INF-001, the Goal line (source.md:3). The plan's own Goal line restates it (plan line 15), but the Goal line is not inside a task or the Constraints section, so the word match does not count it. Form only.
- INF-017 (source.md:79, the full suite runs once after the plan) is matched to the Constraints line that forbids the full run inside the plan (plan line 24). No task runs the full suite; the spec says it is outside the plan, so this is consistent.
- Labelling is sparse (21 inferred rows, 0 parsed), so the rule on sparse labelling applies: this review may not stop at Tier 1.

### Recommendation

- Proceed to execution of the plan as written; no change to the plan is recommended by this card. Verifier: the three-file selection of Task 3 exits 0 with 0 failed (plan line 65).

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-25T23:11:44Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1903 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1903

### .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/source.md:1-103

```text
# Remediation: nine session tool tests fail in a full test run (issue 1903)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/REPORT.md

## Summary

Nine tests in tests/unit/test_ccsession_tag.py and tests/unit/test_ccsession_tiers.py fail when the whole suite runs in one process and pass alone. The research runner at .dev/issues/1104/research/run.py registers every file it loads under its bare file name in sys.modules and never removes it (line 87). Tests in tests/skills/test_issue_research_runner.py make it load a temporary copy of models.py that has no ccsession-models.json beside it. The nine tests later run the proxy script in the test process; its import of models reuses that copy, whose loader returns the built-in minimum list. The runner is frozen and must not be edited, so the repair is in the test file that drives it.

The report's status is partial. The reason: the evidence check (evidence-validation.md in the report folder) found three statements of the draft report that their sources did not support and dropped them; the cause and the repair were verified. The three statements, each since corrected in the report:

- The draft said the module table entry is the temporary copy "from the first such test on". The probe log shows the copy first appears at test_the_panel_judges_the_union_and_combines_the_kinds; the report now names that test.
- The draft described the two open debate points as "whether a guard test belongs in this change; how much the guard proves outside a whole-file run". The debate record lists them as the layout of the proposal and the wording of the remaining risk; adding the guard test was settled.
- The draft said that which tenth test ran "rests on the command recorded in tier1-observation.md". No command is recorded there; the report now cites the printed line of tests/skills/test_api_error_recovery_run.py line 541.

The coordinator chose to build the plan from this partial report (message msg_87cf02b2dc8b, answer "build-plan").

## Search for other test files that leave a module behind

This was a search, not a second diagnosis. Its output is /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/other-leak-search.log.

- No other test file registers or replaces the bare name models in the test process. The only writers are the frozen runner (driven by tests/skills/test_issue_research_runner.py and tests/skills/test_issue_research_jev.py, which imports the same fixture) and two tests in tests/unit/test_ccsession_tiers.py that put the real module back for their own duration.
- The frozen runner also registers score and fetch_candidates by bare name; no test file imports either by bare name.
- Six other bare names are each registered by two different test files and never removed: archive_workspace, estimate_lookup, ob_ctx_check, origin_repo, retention_under_test, vcs_evidence_by_path. Whether the two files of a pair load the same file was not checked. None of them appears among the ten failures of the earlier full run. They are follow-up candidates and out of scope here.
- 32 test files pass a name that is not a plain text literal; the search did not resolve those.

## Change

Exactly one file changes: tests/skills/test_issue_research_runner.py. Two edits.

First edit: the always-on fixture at lines 35-38 becomes the following (the first four lines are unchanged, the rest is added).

'''python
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
'''

Second edit: one new test appended at the very end of the same file, after test_finishing_counts_what_the_arms_wrote.

'''python
def test_no_runner_test_leaves_a_copy_of_models_behind():
    """Issue 1903: a leaked temporary models module breaks the session tool tests."""
    leaked = sys.modules.get("models")
    path = getattr(leaked, "__file__", None)
    assert leaked is None or (
        path is not None
        and Path(path).resolve() == ROOT / "src/superclaude/skills/ccsession-tag/models.py"
    )
'''

The fixture keeps its name because tests/skills/test_issue_research_jev.py line 24 imports it by name. The names sys, Path and ROOT already exist in the file (lines 13, 15, 20).

## Files

- tests/skills/test_issue_research_runner.py

## Constraints

- Do not edit .dev/issues/1104/research/run.py or any other file under .dev/issues/1104/research/ (frozen by hash; RUNBOOK.md line 91).
- Do not edit src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py, src/superclaude/skills/ccsession-tag/models.py, tests/unit/test_ccsession_tag.py or tests/unit/test_ccsession_tiers.py.
- No test is deleted, skipped or marked expected-to-fail. No time limit is raised.
- Use uv for every Python command.
- Do not run the full test suite inside the plan: it takes about 75 minutes and the worker runs it once, after the plan, as the regression gate, after telling the coordinator.
- Do not commit or push inside the plan; the worker's submit steps do that.

## Acceptance

- The short selection gives 3 passed: uv run pytest -p no:cacheprovider -q --tb=line "tests/skills/test_issue_research_runner.py::test_the_panel_judges_the_union_and_combines_the_kinds" tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases "tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids" (before the change it gives 2 failed, 1 passed).
- The three-file selection exits 0 with 0 failed, including the new guard test and all nine session tool tests in the same process as the runner tests (about 10 minutes): uv run pytest -p no:cacheprovider -q tests/skills/test_issue_research_runner.py tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py
- The second file that imports the fixture still passes: uv run pytest -p no:cacheprovider -q tests/skills/test_issue_research_jev.py exits 0 with 0 failed.
- After the plan, outside it, the worker runs the full suite once (make test) as the regression gate; the plan itself does not run it.
- The guard is shown to detect the leak: with the added restore lines of the fixture temporarily removed, uv run pytest -p no:cacheprovider -q tests/skills/test_issue_research_runner.py fails on test_no_runner_test_leaves_a_copy_of_models_behind; the output of that run is saved as /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/guard-fails-without-restore.log, and the restore lines are put back before any later step.
- uv run ruff check tests/skills/test_issue_research_runner.py reports no error.
- The change is limited to the files listed under Files (git status shows no other tracked file changed).
- No new lint error is introduced (the ruff check above is the check; the repository runs no type checker on test files in make lint).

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
```

(Inside the hunk above the source's own code fences are shown as ''' so the hunk stays one block.)

## Coverage slice

| Requirement | Quote (start) | Citation | Matched item | Method |
|---|---|---|---|---|
| INF-001 | Goal: Apply the fix described in /home/coder/workspaces/worktrees/Iron | source.md:3 | none | none |
| INF-002 | Exactly one file changes: tests/skills/test_issue_research_runner.py.  | source.md:28 | C | containment |
| INF-003 | First edit: the always-on fixture at lines 35-38 becomes the following | source.md:30 | Task 2 | containment |
| INF-004 | Second edit: one new test appended at the very end of the same file, a | source.md:46 | Task 3 | containment |
| INF-005 | The fixture keeps its name because tests/skills/test_issue_research_je | source.md:59 | Task 2 | containment |
| INF-006 | tests/skills/test_issue_research_runner.py | source.md:63 | C | containment |
| INF-007 | Do not edit .dev/issues/1104/research/run.py or any other file under . | source.md:67 | C | containment |
| INF-008 | Do not edit src/superclaude/skills/ccsession-tag/local-gateway-alias-p | source.md:68 | C | containment |
| INF-009 | No test is deleted, skipped or marked expected-to-fail. | source.md:69 | C | containment |
| INF-010 | No time limit is raised. | source.md:69 | C | containment |
| INF-011 | Use uv for every Python command. | source.md:70 | C | containment |
| INF-012 | Do not run the full test suite inside the plan: it takes about 75 minu | source.md:71 | C | containment |
| INF-013 | Do not commit or push inside the plan; the worker's submit steps do th | source.md:72 | C | containment |
| INF-014 | The short selection gives 3 passed: uv run pytest -p no:cacheprovider  | source.md:76 | C | containment |
| INF-015 | The three-file selection exits 0 with 0 failed, including the new guar | source.md:77 | Task 3 | containment |
| INF-016 | The second file that imports the fixture still passes: uv run pytest - | source.md:78 | Task 3 | containment |
| INF-017 | After the plan, outside it, the worker runs the full suite once (make  | source.md:79 | C | containment |
| INF-018 | The guard is shown to detect the leak: with the added restore lines of | source.md:80 | Task 4 | containment |
| INF-019 | uv run ruff check tests/skills/test_issue_research_runner.py reports n | source.md:81 | Task 2 | containment |
| INF-020 | The change is limited to the files listed under Files (git status show | source.md:82 | Task 3 | containment |
| INF-021 | No new lint error is introduced (the ruff check above is the check; th | source.md:83 | Task 3 | containment |
