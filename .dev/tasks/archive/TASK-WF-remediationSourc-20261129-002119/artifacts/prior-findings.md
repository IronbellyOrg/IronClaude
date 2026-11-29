# Reflect report (pre-execution): issue 879 remediation plan

```yaml
contract_version: 1.9.0
status: partial                      # forced by 2 dropped citations (validator) and by 3 Blocking findings
mode: pre
tier_reached: 2
confidence_calibrated: 0.82          # mean of the three blind reviewer calibrations (0.83, 0.77, 0.85)
citations_total: 57                  # 41 plain citations and claims plus 16 inferred requirement rows
citations_revalidated: 57
citations_dropped: 2
citations_inferred: 3
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

Spec: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261128-222728/source.md`
Plan: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261128-222728/TASK-WF-remediationSourc-20261128-222728.md`
Output folder: `.dev/reflect/pre-TASK-WF-remediationSourc-20261128-222728-20261128223057/`

## Verdict

**FAIL (advisory): the plan has 3 Blocking findings.** Tasks 1 to 4 (the launcher fix, `_real_launch` environment fix and their tests) are sound; the problems are in what the plan promises around them. If implemented as written, Task 5's acceptance cannot pass, the pull request would fail CI's format check, and a spec acceptance item (the 30 repeat runs) would be left with no owner step that checks it. Three Medium findings and four Notes are recorded; none blocks. All three reviewers returned FAIL; after two debate rounds they agree on every grade (convergence 1.0). The reviewers and the merge are not independent of the plan author in one respect: the plan was written in a session of the same model class as reviewer 1 (reviewer-class collision, `executor_class_resolved: false`).

## Coverage

Spec requirement ids: none (0 parsed). 16 inferred rows (Pass 2), all quote-checked against the spec by script and by the validator. Deterministic containment match: 9 of 16 (`coverage_pct_union` 0.5625; `S_dev_density` 0.4375; `coverage_degraded: parsed-sparse` forced Tier 2). Read by meaning, the 7 unmatched rows are: 3 matcher artifacts (INF-001, INF-010, INF-015: covered by Tasks 2, 3 and 4, and the file list), and 4 real gaps or decisions (INF-005 off-path review, INF-006 one pull request, INF-008 and INF-014 the 30 runs and the before-run). `coverage_pct` (parsed only) is null. Matrix: `artifacts/coverage-matrix.md`.

## Inferred requirements (Pass 2)

16 rows, `INF-001` to `INF-016`, each with its verbatim quote and `source.md:N` citation, in `artifacts/coverage-matrix.md`. None dropped by the validator.

## Findings

| ID | Grade | Finding | Fix (refactor-plan.md) |
|---|---|---|---|
| M-1 | **Blocking** (a deliverable the spec names is missing) | The spec's Acceptance names the 30 repeat runs with the result written in the issue (`source.md:29`). Plan line 25 says "not a task here", and `/sc:implement` uses a plan's Constraints only as a breach check on the diff (`~/.claude/skills/sc-implement-protocol/refs/qa.md:52`), so Task 5 can finish with this absent. The issue asks for CI runs (`.dev/issues/879/accuracy-check.md:7`; `analysis/analyze-ccsession.md:65`), which need a pushed branch. | R-1: final Task 6 after the pull request opens: 30 dispatches of `test.yml` (it has `workflow_dispatch`, `test.yml:8`), exactly 30 runs on one commit, a record of all outcomes and skips, posted to issue 879 with `--repo IronbellyOrg/IronClaude`; "N of 30" and stay open if fewer finish. |
| M-2 | **Blocking** (a named acceptance check cannot pass) | Task 5 requires `tests/unit/test_ccsession_tag.py` to pass with the five tuning variables exported (plan line 239). Four tests there fail when they are (real runs: whole file 4 failed, 483 passed), because the fixture does not clear them (`tests/unit/test_ccsession_tag.py:86-97`) and four fake-shim literals hard-code the empty settings digest (`:123, 674, 765, 1062`; `models.py:761-770`). | R-2: add the five names to that tuple inside Task 4; require the four tests to pass with them exported. |
| M-3 | **Blocking** (a named acceptance check cannot catch what CI catches) | CI runs `ruff format --check src/ tests/` (`.github/workflows/test.yml:104-106`); the plan formats only "if `make lint` requires it" (plan line 111) and `make lint` is only `ruff check .` (`Makefile:50`). Both pasted code blocks would be reformatted (checked with the CI-pinned ruff 0.15.20). In this worktree `uv run ruff` resolves to 0.17.3, not the pin (`pyproject.toml:54`; evidence E-6). | R-3: use `uvx ruff@0.15.20`, format the two test files by name before each red run and again after Task 4, add `uvx ruff@0.15.20 format --check src/ tests/` to Task 5. |
| M-4 | Medium | The before-run exists (226 passed, `.dev/issues/879/baseline-before-tiers.txt:236`) but the plan never cites it. | R-4 |
| M-5 | Medium | Task 2 replays omit `AIDEV_AI_DEFAULTS_PATH`, so the host defaults file drives tier mode (`ccsession:1435`, `:1437` can exit 2); the plan's own helper blocks it (plan line 61). Replays behaved here (E-2). | R-5 |
| M-6 | Medium | The plain `-n` decision (whitespace-only reason counts as a reason) is not recorded for the pull request, as the merged proposal asks. | R-6 |
| N-1 to N-4 | Note | "three changed Python files" should be two (plan line 240); "no reader was found" for `XDG_CACHE_HOME` is false but the decision holds; Task 4's block uses `...` (the Ellipsis value, which makes `subprocess.run` raise TypeError) and repeats two existing lines; the off-path review is only a Constraint. | R-7 to R-10 |

`finding_counts: {blocking: 3, label_high: 0, medium: 3, note: 4}`

What held up, by file reads and real runs: the launcher branch and both crash triggers, three replays on the unmodified launcher (empty-reason refusal for `CC_SHIM_PORT=abc` and `http://[::1/cli`; the exact refusal for `http://127.0.0.1:4013`), the `_real_launch` description, the `_isolated` edit, the single `_launch_env`, the CHANGELOG form, and the red/green order of Tasks 1 to 4. The test code in Tasks 1 and 3 was traced by reviewer 3, never executed.

## Review process

Tier 2 (forced by `coverage_degraded: parsed-sparse`; also rubric rules 4, 5 and 6). Three read-only `reflect-reviewer` agents (analyzer on the sonnet slot, qa on the haiku slot, refactorer on the opus slot); every alias is a gateway Claude model, so `t2_vendor_diversity: single` and `t2_model_class_diversity` is by label only. Blind calibration by the opus-slot calibrator, which shares a class with reviewer 3 (`calibrator_diversity: degraded`). Adversarial merge through `sc-adversarial-protocol`: 3 advocates, 2 rounds (sequential), invariant probe (10 findings; the one HIGH item, a ruff version mismatch, was verified and adopted), compact scoring, merge. `merge_method: adversarial`. Deviations, all disclosed in `adversarial/adversarial/merge-log.md`: condensed transcripts, a compact score instead of the 30-criterion rubric, the merge written by the orchestrator rather than the merge-executor agent, and no third round for the HIGH probe item. Three reviewer cards reached the orchestrator in two or three message parts each (preview cap) and were saved whole.
Real runs by the orchestrator: the three launcher replays, the two format checks, one tag test clean and with the variables exported, and the 226-test baseline of the tier file. Not run by anyone: the pasted tests themselves, the 30 CI runs, and the fixed launcher.

## Grounding Gaps

None written. (No `grounding-gaps.yaml`.)

## Inferred-claim audit

- `citations_inferred: 3` (M-1 "after the pull request opens", M-5 "may exit 2", R-1 "expect 227 tests"). Fraction 3 / 57 = 0.05. No WARN.
- Validator drops (2, both corrected in the merged files and not in the findings above): R-1's cost figure (150 jobs; correct is 6 job instances per run, 180 in all) and the sentence that `uv run ruff` can resolve differently from the pin (true, observed, but no artifact held it at validation time; now evidence E-6).

## Recommendations

### Recommendation R-001: Add a Task 6 for the 30 repeat CI runs
- **File:** the plan, `.dev/tasks/to-do/TASK-WF-remediationSourc-20261128-222728/TASK-WF-remediationSourc-20261128-222728.md` (line 25 and a new Task 6)
- **Change:** as R-1 in `adversarial/adversarial/refactor-plan.md`.
- **Verifier:** Task 6 acceptance: exactly 30 runs on one commit listed in `./artifacts/t6-repeat-ci-runs.md`, and the issue comment URL recorded.
- **Linked deviation(s):** M-1
- **Priority:** P0

### Recommendation R-002: Clear the five tuning variables in the tag-file fixture
- **File:** `tests/unit/test_ccsession_tag.py` (tuple at lines 86-97), named in Task 4
- **Change:** as R-2.
- **Verifier:** the four named tests pass with the five variables exported, then both whole files pass clean and with them exported.
- **Linked deviation(s):** M-2
- **Priority:** P0

### Recommendation R-003: Format with the CI-pinned ruff
- **File:** plan line 111 and the lint bullets of Tasks 3 and 5; the two test files
- **Change:** as R-3.
- **Verifier:** `uvx ruff@0.15.20 format --check src/ tests/` exits 0.
- **Linked deviation(s):** M-3
- **Priority:** P0

### Recommendation R-004: Apply the Medium and Note edits
- **File:** the plan (Tasks 2, 4, 5, Constraints)
- **Change:** R-4 to R-10 in `refactor-plan.md`.
- **Verifier:** re-read the plan against the ten edits.
- **Linked deviation(s):** M-4, M-5, M-6, N-1 to N-4
- **Priority:** P1
