```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.85
citations_total: 36
citations_revalidated: 36
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report: pre-execution review of the plan for issue 1614

Plan: .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-172949/TASK-WF-remediationSourc-20261222-172949.md
Spec: .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-172949/source.md
Verdict: FAIL (two Blocking findings). Tier 2 (parsed-sparse spec forced it), merge by adversarial debate, convergence 0.941 on 16 of 17 diff points; one HIGH invariant (INV-017) stays unaddressed, so the merge status is partial.

## In plain words

Background: The plan tells a worker how to make the sweep (the automatic scan of what worker agents do) read the folder of a worker from the new Orca row shape, and to count worker rows it cannot read. Two reviewers on different models checked it against its spec, debated, and a third looked for hidden faults in what they agreed.
What each answer does: No answer needed from a person for this report. The plan reviser repairs the two Blocking findings (the scope-and-size check; the 200-line limit) and the Medium findings, then the plan is reviewed again.
Risks: The 200-line finding rests on an estimate, not a count, so the line budget in the repair may need adjusting once the real diff exists; the coordinator may have to rule on whether the fixture and copied helpers count against the limit.

## Inferred requirements (Pass 2)

The spec has no requirement ids of the R-, REQ-, SPEC- or T- forms, so Pass 1 found 0 and Pass 2 found 17 quote-pinned rows. Containment matching (ratio of at least 0.6 against one task): 15 of 17 matched, `coverage_pct_union` 0.8824, `S_dev_density` 0.1176. `coverage_pct` (parsed-only) is null.

| INF id | Verbatim quote | Citation | Match result |
|--------|----------------|----------|--------------|
| INF-001 | A concise worker-list row (top-level `workspace` string of the form `<id>::<absolute path>`) yields its worktree path from `_list_row_path` | source.md:19 | Task 2 (0.87) |
| INF-002 | A sweep over a ledger Run whose rows are concise and inside the project scope lists that Run in scope.runs | source.md:20 | Task 2 (0.92) |
| INF-003 | A ledger Run whose listed rows all lack a readable path adds to the `orca worker rows` source row | source.md:21 | Task 4 (0.94) |
| INF-004 | A ledger Run whose rows carry valid paths outside the project scope still leaves no trace in the report | source.md:22 | Task 2 (0.92) |
| INF-005 | The new concise-row test and the unreadable-Run test fail on the code before the change and pass after it | source.md:23 | Task 2 (0.88) |
| INF-006 | At least one new test runs the whole sweep command | source.md:24 | Task 2 (0.86) |
| INF-007 | `make test`, `make lint` and `make verify-sync` pass, and only the files listed under Files change, fewer than 200 changed lines in all | source.md:25 | Task 4 (1.00) |
| INF-008 | The change is limited to the files listed under Files | source.md:26 | Task 4 (0.75) |
| INF-009 | No new lint or type errors introduced | source.md:27 | none (0.40; half covered, see M-3) |
| INF-010 | read the top-level `workspace` string in `_list_row_path` after the two nested sources | source.md:11 | Task 4 (0.68, mechanical match; the edit itself is Task 3) |
| INF-011 | regression tests for the path reader | source.md:12 | Task 2 (0.71) |
| INF-012 | regression tests through the command interface | source.md:13 | Task 2 (0.88) |
| INF-013 | sanitized worker-list page of the current concise shape | source.md:14 | Task 1 (1.00) |
| INF-014 | record the source of the new fixture and the sanitize rules it follows | source.md:15 | Task 1 (0.86) |
| INF-015 | The plan's regression tests carry the HC1 proof | source.md:43 | Task 2 (0.68) |
| INF-016 | Three more modules read the same worker-list field by the old names | source.md:43 | none (0.33; stated in Constraints and Task 4's last bullet) |
| INF-017 | counts the rows of a ledger Run whose listed rows all lack a path | source.md:7 | Task 2 (0.92) |

## Findings

All findings are Grounded unless tagged `[INFERRED]`. Plan line numbers are those of the plan file named at the top. The full text of each finding, its fix and its provenance is in adversarial/adversarial/merged-output.md.

### Finding M-1: the scope-and-size check at plan line 80 cannot see what it guards (Blocking, Decision)

- **Evidence:** plan:80 "`git diff --name-only` lists only the five files ... fewer than 200 changed lines"; source.md:25 "only the files listed under Files change, fewer than 200 changed lines in all"; launch-prompt.md:21 "Leave all changes in the working tree and stage nothing yourself"; issue-summary.md:63 "Only the allowed files changed: `git diff --cached --name-only`".
- **Why:** plain `git diff` lists tracked unstaged edits only, so the new untracked fixture, any stray new file and the fixture's lines are invisible, and once edits are staged the list is empty. Staging first is forbidden by the launch rule.
- **Consequence:** Decision: the acceptance check and the 200-line number it rests on can pass while scope or size is broken.
- **Fix:** from the repository root, `git status --porcelain --untracked-files=all -- . ':(exclude).dev'` must print exactly the five Files paths; changed lines = `git diff HEAD --numstat -- . ':(exclude).dev'` added plus deleted, plus `wc -l` of the untracked fixture, compared with 199 mechanically; exclude all of `.dev` (untracked `.dev/issues`, `.dev/reflect`, `.dev/troubleshoot` folders); no `git add -N`.

### Finding M-2: the 200-changed-line cap probably cannot be met by the plan's own deliverables (Blocking, Decision; confidence 0.6)

- **Evidence:** source.md:25 (cap "in all"); tests/sweep/test_project_scope.py:382-446 (the ledger helpers are 22 lines and the pattern test 41 lines, which the new tests must copy or match); tests/sweep/fixtures/captured-worker-list.json:1-6 (the existing capture is indent-2, 404 lines for 5 rows).
- **Why:** [INFERRED] the probe's estimate is about 250 to 265 changed lines (about 225 to 240 without the third command-level test): probes.py about 6, SOURCES.md about 3, the fixture about 56 or more, test_cli_contract.py about 115, test_probes_allowlist.py about 70 to 85. Nothing was counted. The plan has no rule for an over-cap result, and `wc -l` can be met by minifying the JSON.
- **Consequence:** Decision: the bound the plan rests on conflicts with its required deliverables; the executor would break it or silently drop required tests.
- **Fix:** a line budget per file that sums under 199, parametrized tests and one shared helper, no minified fixture, and a stop rule: when the measured total reaches 199 before the work is done, stop and raise a DECISION NEEDED; state whether the fixture and copied helpers count.

### Finding M-3: no step for "no new type errors" (Medium)

- **Evidence:** source.md:27 "No new lint or type errors introduced"; Makefile:63-65 lint is `$(RUFF) check .`; pyproject.toml:216 has `[tool.mypy]` and no make target runs it.
- **Consequence:** new mypy errors would pass the plan's checks. Advocates split on the grade (Medium against Blocking, Missing); graded Medium because the repository-named commands are the regression gate and none checks types.
- **Fix:** name a type check with a baseline saved in Task 2, or state that `make lint` covers the line only.

### Finding M-4: the third command-level test is absent (Medium)

- **Evidence:** source.md:13 "a ledger Run whose rows carry valid out-of-scope paths leaves no trace"; plan:47 writes two command-level tests.
- **Fix:** add a command-level test with concise out-of-scope rows, or state that collect-level and the old-shape command test cover it; decide with the M-2 budget.

### Finding M-5: the all-pathless test checks only the Run id (Medium)

- **Evidence:** source.md:21 "the report names neither that Run nor any path or id of another project"; plan:47 "the Run id appears nowhere in the payload or the Markdown".
- **Fix:** also assert that no `dispatchId`, `taskId` or path of the pathless rows appears.

### Finding M-6: the live acceptance check is carried by neither spec nor plan (Medium; consumer: coordinator closeout)

- **Evidence:** issue-summary.md:61 "REQ-1614001: ... `superclaude sweep run --root /home/coder/workspaces/IronClaude`, then line 2 ... is not `Scope: Runs none`".
- **Fix:** record the live sweep as an open post-merge step; keep `Refs` wording until it passes.

### Finding M-7: truncated worker pages can make the count misleading (Medium)

- **Evidence:** probes.py:1698-1701 "`if ledger_run and not tied:` ... `continue  # no row, no flag, no further call`" discards the gap row of a cut-off page.
- **Fix:** require that no page was cut off, or call the count a floor, and test a truncated first page.

### Finding M-8: the fixture cannot drive the command-level test as written (Medium)

- **Evidence:** test_cli_contract.py:153-155 `_canned` takes a list of rows; scope.py:45-56 "True when the resolved path is inside one of the folders", and the sanitized `/home/user/...` paths are outside a temporary test project.
- **Fix:** say that Task 2 rewrites each `workspace` path into the test project (or hand-builds the rows) and what the fixture is for.

### Finding M-9: SOURCES.md statements the new file makes false (Medium)

- **Evidence:** tests/sweep/fixtures/SOURCES.md:3 "Hand-made fixtures carry `synthetic` in the file name"; tests/sweep/fixtures/SOURCES.md:41 "the folder holds only those and this file" (already false).
- **Fix:** Task 1 also edits both sentences and uses the `orca-ide` form of the command.

### Finding M-10: the allowlist is guarded only by a test the executor may edit (Medium)

- **Evidence:** tests/sweep/test_probes_allowlist.py:422 "`assert probes.ALLOWED_ORCA == EXPECTED_TEMPLATES`".
- **Fix:** add an acceptance line that the probes.py diff touches only `_list_row_path` and the `if ledger_run and not tied:` branch and that `EXPECTED_TEMPLATES` is not edited.

### Findings M-11a to M-11d (Note)

- M-11a: the helper copy list also needs `_markdown` and `compute_counts`. M-11b: say the source-order test passes on the old code. M-11c: the commit's `.dev` content is outside the scope check. M-11d: the issue's `--cached` check and the plan's check differ; say which is authoritative.

## Grounding Gaps

None (`grounding-gaps.yaml` is empty). The reviewers did not run commands; the line estimates in M-2 are not measurements.

## Inferred-claim audit

- `citations_inferred: 1` (the M-2 estimate, tagged `[INFERRED]` above and in merged-output.md)
- Inferred-fraction: 1 / 36 = 0.03
- `citations_total: 36` is a distinct count: 17 inferred-requirement quotes plus 19 distinct finding citations (21 citation instances, since source.md:25 and plan:47 each appear twice).
- M-11a to M-11d carry no file:line citation; they are Notes and rest on reading the plan, not on a quoted line.
- The evidence-validator read plan lines 40 to 82 only; the claims "the plan has no rule for an over-cap result" and "the plan carries no live check" were consistent with those lines.

## Recommendations

### Recommendation R-001: Replace the scope-and-size check of Task 4
- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-172949/TASK-WF-remediationSourc-20261222-172949.md
- **Change:** put the repaired check of M-1 at plan line 80, with the root pin, the `.dev` exclusion, the changed-line definition and a mechanical comparison with 199.
- **Verifier:** re-Read plan line 80 after the repair; run the command on a tree with the fixture untracked and confirm it prints exactly five paths.
- **Linked deviation(s):** M-1
- **Priority:** P0

### Recommendation R-002: Give the plan a line budget and a stop rule
- **File:** the same plan file (Constraints and Task 4)
- **Change:** per-file line budget under 199, parametrized tests, no minified fixture, and a DECISION NEEDED stop when the total reaches 199.
- **Verifier:** re-Read the Constraints and Task 4; the budget sums under 199.
- **Linked deviation(s):** M-2
- **Priority:** P0

### Recommendation R-003: Repair the Medium findings in one pass
- **File:** the same plan file (Tasks 1, 2, 3 and 4)
- **Change:** apply the fixes of M-3 to M-10 (type-check baseline or stated limit, third command-level test or stated coverage, id assertions, post-merge live check, truncation guard, fixture use, SOURCES.md sentences, probes.py diff scope line).
- **Verifier:** the final review of the repaired package finds none of M-3 to M-10 open.
- **Linked deviation(s):** M-3, M-4, M-5, M-6, M-7, M-8, M-9, M-10
- **Priority:** P1

### Recommendation R-004: Apply the wording notes
- **File:** the same plan file (Task 2 and Task 4)
- **Change:** add `_markdown` and `compute_counts` to the copy list, state the source-order test result on the old code, and say which scope check is authoritative.
- **Verifier:** re-Read the named lines of the repaired plan.
- **Linked deviation(s):** M-11a, M-11b, M-11c, M-11d
- **Priority:** P2
