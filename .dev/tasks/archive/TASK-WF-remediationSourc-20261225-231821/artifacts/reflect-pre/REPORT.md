```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.79
citations_total: 34
citations_revalidated: 34
citations_dropped: 0
citations_inferred: 2
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 34`: the sample is the whole set; every citation was re-read.
> - `citations_dropped: 0`: drops observed in the sample.
> - `citations_dropped_extrapolated: 0`: same as the sample count, because the sample is the whole set.
>
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## In plain words

Background: This is the review, before any code is changed, of the repair plan for issue 1903 (nine session tool tests that fail only in a full test run because an earlier test file leaves a temporary copy of a module registered). Two independent reviewers read the plan against its source and the real code, and a structured debate merged their results.
What each answer does: No answer needed. The plan repair below runs automatically; the coordinator's approval of the repaired plan is asked for separately.
Risks: The review verdict is FAIL with one blocking finding: the plan tells the implementer to add a test line of 91 characters, the limit is 88, and the pull request checks run a format check the plan does not run. If the plan ran unchanged, every plan step could pass and the pull request would still fail. The repair mechanism itself was confirmed by a code trace, but no test has been run with the repair yet. Both reviewers report themselves as the same model, so their independence is unverified.

## Verdict

FAIL: 1 blocking finding, 0 labelled high, 0 medium, 1 note. Merged by structured debate (convergence 1.0, base: reviewer-1's card). Merged card: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/artifacts/reflect-pre/adversarial/merged-card.md`.

## Findings

### F1. Blocking (Decision): the required guard test would fail the format check of the pull request checks

- **Location:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/TASK-WF-remediationSourc-20261225-231821.md:61-67 (Task 3) and .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/source.md:55 (the code line the plan says to copy exactly)
- **Evidence:** source line 55 is 91 characters long: "and Path(path).resolve() == ROOT / \"src/superclaude/skills/ccsession-tag/models.py\"". The limit is 88 (`pyproject.toml:170`), line length is ignored by the lint check (`pyproject.toml:196`), and the pull request checks run `scripts/ruff.sh format --check src/ tests/` (`.github/workflows/test.yml:239-241`). The source names only the lint check (.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/source.md:83).
- **Why blocking (Decision):** correcting it changes an acceptance check and the required code of Task 3: without the change the plan's own checks pass and the pull request fails.
- **Reviewer label:** MAJOR, blocking true (reviewer-1 F1); calibrated finding confidence 0.91. Reviewer-2's advocate withdrew its PASS verdict in the debate.
- **Default remediation:** in Task 3, give the assertion in the wrapped form of the merged card, change the wording that the test must match the source "exactly" (plan lines 61 and 64) so it allows that form, and add `scripts/ruff.sh format --check tests/skills/test_issue_research_runner.py` to Task 3's acceptance criteria.
- **[INFERRED] notes:** [INFERRED] Two formatter runs (ruff 0.17.7) made by the debate advocates exit 1 on the line and produce the wrapped form; this session did not repeat the run.

### F2. Note: the requirement list has no row for the source's closing sentence

- **Location:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/source.md:103; the plan repeats the sentence at .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/TASK-WF-remediationSourc-20261225-231821.md:90
- **Evidence:** "(Downstream stages must not re-green a blocked/advisory closure.)" at both places. `artifacts/inferred-rows.json` has 21 rows and none cites source line 103.
- **Why a Note:** a gap in the review record only; the plan keeps the sentence, so no plan behaviour is missing. Reviewer label MINOR (reviewer-2 F1); calibrated finding confidence 0.8.
- **Default remediation:** none in the plan.

## Notes from the debate (not graded findings)

These came from the debate and its fault check, not from a reviewer's findings block, so they are recorded and not counted.

- A-001: the four `git status --short` acceptance lines (.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/TASK-WF-remediationSourc-20261225-231821.md:38, 53, 69, 84) read as failing once the new package files are staged; both advocates say the lines should apply only to paths outside `.dev/`. While the package is unstaged the lines hold. Follow-up candidate.
- INV-003: the format check line must be on Task 3, because the guard test does not exist before it. Covered by the F1 remediation.
- INV-005: [INFERRED] in the pull request checks the tests run in parallel worker processes (`.github/workflows/test.yml:122`), so the guard test is reliable only in one process in file order. It does not affect the "0 failed" or format claims. Follow-up candidate.
- INV-009: the three-file run took 593.94 seconds before the repair; run it in the background or with a longer time limit.
- One Round 1 debate claim was wrong and is recorded as wrong in the transcript: the requirement list has 21 rows, not 22.

## Coverage

- Labelled requirement ids in the source: 0 (`coverage_pct: null`, `coverage_degraded: parsed-sparse`).
- Inferred requirement rows: 21; matched to a plan task or constraint: 20; `coverage_pct_union: 0.9524`.
- Unmatched: INF-001 (the Goal line). The plan states the goal in its own words, so no task is missing.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/REPORT.md | source.md:3 | unmatched |
| INF-002 | Exactly one file changes: tests/skills/test_issue_research_runner.py. Two edits. | source.md:28 | matched: C |
| INF-003 | First edit: the always-on fixture at lines 35-38 becomes the following (the first four lines are unchanged, the rest is added). | source.md:30 | matched: Task 2 |
| INF-004 | Second edit: one new test appended at the very end of the same file, after test_finishing_counts_what_the_arms_wrote. | source.md:46 | matched: Task 3 |
| INF-005 | The fixture keeps its name because tests/skills/test_issue_research_jev.py line 24 imports it by name. | source.md:59 | matched: Task 2 |
| INF-006 | tests/skills/test_issue_research_runner.py | source.md:63 | matched: C |
| INF-007 | Do not edit .dev/issues/1104/research/run.py or any other file under .dev/issues/1104/research/ (frozen by hash; RUNBOOK.md line 91). | source.md:67 | matched: C |
| INF-008 | Do not edit src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py, src/superclaude/skills/ccsession-tag/models.py, tests/unit/test_ccsession_tag.py or tests/unit/test_ccsession_tiers.py. | source.md:68 | matched: C |
| INF-009 | No test is deleted, skipped or marked expected-to-fail. | source.md:69 | matched: C |
| INF-010 | No time limit is raised. | source.md:69 | matched: C |
| INF-011 | Use uv for every Python command. | source.md:70 | matched: C |
| INF-012 | Do not run the full test suite inside the plan: it takes about 75 minutes and the worker runs it once, after the plan, as the regression gate, after telling the coordinator. | source.md:71 | matched: C |
| INF-013 | Do not commit or push inside the plan; the worker's submit steps do that. | source.md:72 | matched: C |
| INF-014 | The short selection gives 3 passed: uv run pytest -p no:cacheprovider -q --tb=line "tests/skills/test_issue_research_runner.py::test_the_panel_judges_the_union_and_combines_the_kinds" tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases "tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids" (before the change it gives 2 failed, 1 passed). | source.md:76 | matched: C |
| INF-015 | The three-file selection exits 0 with 0 failed, including the new guard test and all nine session tool tests in the same process as the runner tests (about 10 minutes): uv run pytest -p no:cacheprovider -q tests/skills/test_issue_research_runner.py tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py | source.md:77 | matched: Task 3 |
| INF-016 | The second file that imports the fixture still passes: uv run pytest -p no:cacheprovider -q tests/skills/test_issue_research_jev.py exits 0 with 0 failed. | source.md:78 | matched: Task 3 |
| INF-017 | After the plan, outside it, the worker runs the full suite once (make test) as the regression gate; the plan itself does not run it. | source.md:79 | matched: C |
| INF-018 | The guard is shown to detect the leak: with the added restore lines of the fixture temporarily removed, uv run pytest -p no:cacheprovider -q tests/skills/test_issue_research_runner.py fails on test_no_runner_test_leaves_a_copy_of_models_behind; the output of that run is saved as /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/guard-fails-without-restore.log, and the restore lines are put back before any later step. | source.md:80 | matched: Task 4 |
| INF-019 | uv run ruff check tests/skills/test_issue_research_runner.py reports no error. | source.md:81 | matched: Task 2 |
| INF-020 | The change is limited to the files listed under Files (git status shows no other tracked file changed). | source.md:82 | matched: Task 3 |
| INF-021 | No new lint error is introduced (the ruff check above is the check; the repository runs no type checker on test files in make lint). | source.md:83 | matched: Task 3 |

POSTSCRIPT: rows dropped by the evidence validator: 0.

## Review method and its limits

- Tier 2 by rule 6 (calibrated confidence 0.81, below 0.85) and by the parsed-sparse rule. Engine: panel, template `@wonsol`, two reviewers (analyzer on the sonnet slot, qa on the haiku slot).
- Both cards self-report Claude Fable 5.2, and the harness record shows the same picked model for both, so model diversity is unverified (`t2_model_class_diversity: degraded`). The calibrator runs on the sonnet slot by its agent definition (`calibrator_diversity: degraded`).
- The citation pre-check flagged all 5 finding citations as "not in snapshot" because the snapshot lists the two input files by package-relative path; the 5 citations were re-read by hand and by the evidence validator.
- The debate compared the `panel/cards` copies of the cards. The advocates, the fault finder and the merge executor ran on the sonnet slot; no judge identity is recorded (`judge_identity: unknown`).
- Memory: no pattern file existed for this work and none was written.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"The guard test Task 3 requires exactly has a 91-character line, so CI's `ruff format --check` on tests/ (limit 88) would fail; the plan's only lint check, `ruff check`, ignores line length and passes.","refs":["INF-004","INF-021"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/source.md","line_start":55,"line_end":55,"quote":"and Path(path).resolve() == ROOT / \"src/superclaude/skills/ccsession-tag/models.py\""},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/TASK-WF-remediationSourc-20261225-231821.md","line_start":61,"line_end":67},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/source.md","line_start":83,"line_end":83}]}
{"id":"F2","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The coverage inventory omits the source's downstream closure restriction. The plan preserves it verbatim, so this is a coverage-record omission, not missing implementation or acceptance behavior.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/source.md","line_start":103,"line_end":103,"quote":"(Downstream stages must not re-green a blocked/advisory closure.)"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/TASK-WF-remediationSourc-20261225-231821.md","line_start":90,"line_end":90,"quote":"(Downstream stages must not re-green a blocked/advisory closure.)"}]}
```

## Inferred-claim audit

- `citations_inferred: 2`
- Inferred-fraction: `2 / 34` = 0.06

## Recommendations

### Recommendation R-001: Repair Task 3 of the plan for finding F1

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/TASK-WF-remediationSourc-20261225-231821.md (on a copy, through the plan repair route; the plan is never edited in place)
- **Change:** give the guard test's assertion in the wrapped form, let the "exactly as in the source" wording at lines 61 and 64 allow that form, and add the format check command to Task 3's acceptance criteria.
- **Verifier:** a re-review of the repaired plan marks F1 resolved; at execution, `scripts/ruff.sh format --check tests/skills/test_issue_research_runner.py` exits 0.
- **Linked deviation(s):** F1
- **Priority:** P0

### Recommendation R-002: Run the three-file selection in the background

- **File:** n/a
- **Change:** when Task 3 runs `uv run pytest -p no:cacheprovider -q tests/skills/test_issue_research_runner.py tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py`, run it in the background or with a time limit above 600 seconds.
- **Verifier:** `./artifacts/t3-three-files-after.log` ends with a summary line showing 0 failed.
- **Linked deviation(s):** none (INV-009)
- **Priority:** P2
