```yaml
contract_version: 1.9.0
status: partial   # the evidence validator dropped 1 citation (see Inferred-claim audit and artifacts/evidence-validation.md); the review verdict itself is FAIL
mode: pre
tier_reached: 2
confidence_calibrated: 0.82
citations_total: 32
citations_revalidated: 32
citations_dropped: 1
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflection report (UC-1, pre-execution)

Spec: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-224049/source.md`. Tasklist: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-224049/TASK-WF-remediationSourc-20261220-224049.md`. Merged review verdict: **FAIL** (two Blocking findings, three Medium, two Note). Run telemetry: Tier 2, three reviewers (analyzer, qa, refactorer; classes sonnet, haiku, opus), adversarial merge convergence 1.0.

## In plain words

Background: This is a check of a five-task plan, made before any code is changed, to fix the sweep so that refused `/sc:implement` requests are no longer shown as frozen plans. Three independent reviewers read the plan, a debate merged their findings, and a separate gate re-read every cited line.
What each answer does: No answer needed from a person. The plan author (the workflow's repair step) fixes the two Blocking findings on a copy of the plan; the Medium findings are repaired in one later pass.
Risks: If the two Blocking findings are not fixed, the executor cannot show that Task 3's check ran and the spec line "no new type errors" is never checked, so a type error could ship unseen.

## Findings (merged)

### F-1 Blocking (Decision): Task 3 asks for a check nobody can run in task order

- **Location:** plan:68; Task 3 depends on Task 2 (plan:62).
- **Evidence:** `Depends on: Task 2` (plan:62); the bullet "Run against the code before Tasks 1 and 2, the None cases fail" (plan:68). By the time Task 3 runs, both production fixes are in, and Task 3 edits no production file, so the old code cannot be run without an unplanned revert. The `/sc:implement` QA gives a criterion that is not observable from the diff, and for which no check, log or test is added, the verdict `cannot-verify` (`~/.claude/skills/sc-implement-protocol/refs/qa.md:121`; Task 3 does add a test, so this argument is the weaker one), and its reviewer may not read `.dev/troubleshoot/` (`qa.md:350`), so citing the pre-fix probe in an acceptance criterion does not work either. The pre-fix probe covers six of the nine None cases (`probe_before.txt:1-6`); line 12 is a control row.
- **Classification rationale:** a required acceptance check that cannot be carried out changes the Task 3 check the plan rests on (Decision). Weakest Blocking: the fix is one deleted clause.
- **Default remediation:** replace the bullet with "Run against the current code (Tasks 1 and 2 applied), every case passes", and cite no `.dev/troubleshoot/` path in an acceptance criterion.

### F-2 Blocking (Missing): the type half of "no new lint or type errors" has no plan step

- **Location:** Task 5 acceptance (plan:96-98) and source.md:32.
- **Evidence:** `- No new lint or type errors introduced.` (source.md:32). Task 5 runs `uv run pytest tests/sweep -q`, `make lint` and `ruff format --check` only (plan:96-98). `make lint` runs `lint-architecture` then `uv run ruff check .` (Makefile:48-50); no step runs mypy. mypy is only in the optional `dev` extra (`"mypy>=1.0",`, pyproject.toml:55) with a `[tool.mypy]` block (pyproject.toml:210). The coverage matrix leaves this spec line unmatched (`artifacts/coverage-matrix.md`, row INF-009).
- **Classification rationale:** a spec acceptance item with no task is a required step absent (Missing).
- **Default remediation:** in Task 1 install the `dev` extra through `uv`, run mypy on the two changed files and save `./artifacts/t1-mypy-before.txt`; in Task 5 run the same command, save `./artifacts/t5-mypy-after.txt` with the baseline count, the after count, the mypy version and the exit status, and add a bullet that no normalised after-error is absent from the baseline. The install command form is not verified and must follow the plan's "only through `uv run`" rule.

### F-3 Medium: a contract sentence goes stale and the plan records no follow-up

- `src/superclaude/core/WORKER-CONTRACT.md:362` says the sweep label "still reads the exempt rows above as frozen"; after Tasks 1 and 2 that is false for the four codes, and a test pins the sentence (`tests/skills/test_worker_contract.py:7525`: `"and it still reads the exempt rows above as frozen",`). The plan forbids editing the file (plan:19). Remediation: name a separate follow-up that changes both together.

### F-4 Medium: Task 5's second test does not give D2's contract path

- The `contract()` helper defaults to `/sweep-root/.dev/reports/run/return-contract.yaml` (`tests/sweep/test_classify.py:154-159`: `def contract(`); `_contract_for` joins a contract to a row only by a report folder named in the row's text, a named path, or the single-row worktree fallback (`src/superclaude/cli/sweep/classify.py:728-739`). With two rows in `/w1`, D2 would get no contract and the "D2 frozen" assertion fails. Remediation: give D2's contract path `/w1/.dev/reports/run2/return-contract.yaml` and have both tests assert D1 carries the exempt contract.

### F-5 Medium: nothing tests the whole-token rule

- The plan says never match by substring (plan:20) but every planned case uses the four exact codes or codes with nothing in common (plan:64). `_STOP_CODE` returns a whole token (`classify.py:109`). Remediation: add a failed case with reason `E-NO-SOURCES` expecting frozen, and update the counts to nine and nine.

### F-6 Note: no case for a blocked exempt record without an implement command

- Every planned blocked case carries `/sc:implement x` (plan:64). The `other_codes` path itself is already pinned for `E-QA-FAIL` (`tests/sweep/test_classify.py:454`, blocked, no command, frozen); what no case pins is a blocked record that names only an exempt code and no implement command (`classify.py:533-539`). Optional extra parameter.

### F-7 Note: two spec spans are missing from the review's coverage matrix

- Two sentences of the spec have no matrix row: "an exempt record never replaces an earlier freezing record" (`source.md:9`) and the sentence that a non-frozen row prints `unknown`, never "not frozen" (in the "Result by case" paragraph of the spec). The plan covers only the first property, in Task 5's second test (plan:92); the second is existing `report.py` behaviour that the plan forbids touching. No plan change. (The validator dropped the earlier whole-line citation of the second sentence: its line number is already a matrix row, INF-004.)

## Coverage

Parsed requirements 2 of 2 (`REQ-1363001`, `REQ-1363002`), `coverage_pct` 1.0. Union 9 of 11, `coverage_pct_union` 0.8182; unmapped by the deterministic rule: `INF-008` (file limit; covered in content by the plan's Constraints section and Task 5's diff-scope bullet) and `INF-009` (no new lint or type errors; the lint half is covered by Task 5, the type half has no plan step, see F-2). `S_dev_density` 0.1818. `coverage_degraded: parsed-sparse` (9 inferred rows against 2 parsed) forced Tier 2. Matrix: `artifacts/coverage-matrix.md`.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 to INF-009 | see `artifacts/coverage-matrix.md` (each row quotes its spec line verbatim) | `source.md:11,13,15,17,28,29,30,31,32` | containment: INF-001 to INF-007 matched Tasks 1 to 5; INF-008 and INF-009 none |

## Recommendations

### Recommendation R-001: Fix Task 3's unrunnable bullet

- **File:** `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-224049/TASK-WF-remediationSourc-20261220-224049.md`
- **Change:** replace the second acceptance bullet of Task 3 with a check that runs on the current code and cites no `.dev/troubleshoot/` path.
- **Verifier:** re-read the bullet; the plan review shows no finding for it.
- **Linked deviation(s):** F-1
- **Priority:** P0

### Recommendation R-002: Add a type-check baseline and comparison

- **File:** same plan file (Tasks 1 and 5)
- **Change:** add the mypy baseline step to Task 1 and the after-comparison to Task 5, with saved logs under `./artifacts/`.
- **Verifier:** Task 5's acceptance names both log files and the comparison rule.
- **Linked deviation(s):** F-2
- **Priority:** P0

### Recommendation R-003: Name D2's contract path and add the near-miss case

- **File:** same plan file (Tasks 3 and 5)
- **Change:** state D2's contract path in Task 5; add the `E-NO-SOURCES` case and update the counts in Task 3.
- **Verifier:** both texts name the path and the case; counts read nine and nine.
- **Linked deviation(s):** F-4, F-5
- **Priority:** P1

### Recommendation R-004: Record the WORKER-CONTRACT.md follow-up

- **File:** n/a (final report of the implementation)
- **Change:** name a separate change for `WORKER-CONTRACT.md:362` and `tests/skills/test_worker_contract.py:7525`.
- **Verifier:** the follow-up appears in the pull request body.
- **Linked deviation(s):** F-3
- **Priority:** P2

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 32` = 0.03
- `citations_dropped: 1`: the F-7 whole-line citation of `source.md:17` (a snippet mismatch, found by the validator); F-7 was reworded to name sentences. This drop forces `status: partial`.

[INFERRED] The exact `uv` command that installs the `dev` extra was not verified in this run (merged verdict, F-2 fix).
