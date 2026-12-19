# Reflect report: pre-execution audit of the run-use test plan

```yaml
contract_version: 1.9.0
status: success                     # the review ran to completion with zero dropped citations; the plan verdict below is FAIL
mode: pre
tier_reached: 2
confidence_calibrated: 0.81         # mean of the two blind-calibrated reviewer cards (0.84 and 0.78); the Tier 1 card scored 0.60
citations_total: 36                 # validator-counted citation groups (35 verified, 1 corrected)
citations_revalidated: 36
citations_dropped: 0
citations_inferred: 4               # N2, N4, N5 and the inferred part of C-03
citation_budget_policy: full_reread # stricter than the sampled policy that applies above 20 citations
coverage_degraded: parsed-sparse
```

Plan under review: `.dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/TASK-WF-runuseSource-20261201-215551.md`
Spec: `.dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md`
Plan verdict: **FAIL** (1 blocking finding). Counts: blocking 1, label_high 0, medium 5, note 9.
Zero-drop flag: the validator dropped no citation, but it did find and correct one wrong line number (source.md:28 should be :30), so the pass was not vacuous.

## Inferred requirements (Pass 2)

The spec has no labeled requirement ids (`R-`, `REQ-`, `SPEC-`, `T-`), so Pass 1 parsed 0 rows and Pass 2 inferred 31. Every quote was checked by script to be a verbatim substring of its cited line (0 rows dropped). `coverage_pct` is null; `coverage_pct_union` is 0.7742 (24 of 31 by the mechanical containment rule); unmapped by the matcher: INF-005, INF-015, INF-019, INF-021, INF-023, INF-026, INF-029. Both reviewers read each of the seven by hand and found all seven covered by the plan in other words (Task 1, Task 2, Constraints), so no spec requirement is missing. `S_dev_density` is 0.2258. The validator did not re-read these rows; the script check is the only check on them.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Answer one open question with a recorded test: can `orca orchestration run-use` switch a bound terminal to another Run and back without losing queued messages? | source.md:9 | task 1 (0.737, containment) |
| INF-002 | This plan delivers (a) a written manual procedure, (b) an isolation design that cannot touch live Runs, (c) a result file that starts as "NOT RUN" and is filled in when someone runs the procedure | source.md:11 | task 1 (0.706, containment) |
| INF-003 | It does not run the live test in the suite and does not change the Run rule. | source.md:11 | task 1 (0.667, containment) |
| INF-004 | the test runs against a second, separate Orca runtime with its own data directory, started and driven only from a scrubbed environment. | source.md:24 | task 1 (0.692, containment) |
| INF-005 | Disposable workspace: `mktemp -d /tmp/runuse-test.XXXXXXXX` holds a private HOME, a private data directory, a throwaway `git init` repository and the log. | source.md:26 | none by matcher (best task 1, 0.529); covered by hand reading |
| INF-006 | Every later `orca` call also uses `env -i` with the same HOME and data path. | source.md:27 | task 1 (0.778, containment) |
| INF-007 | Disposable workers: plain shell terminals in the second runtime, not Claude agents | source.md:28 | task 1 (0.667, containment) |
| INF-008 | Guard before every mutating step, read-only: (a) `orca status --json` must show a runtime id different from `d5218d1b-e81d-43a0-ac24-d8d966aedc74` and a data path under the temporary directory | source.md:29 | task 1 (0.905, containment) |
| INF-009 | `orca orchestration run-list --json` must be empty or hold only Runs created by this test, and must contain none of the four live Run ids above. | source.md:29 | task 1 (0.812, containment) |
| INF-010 | If a second runtime cannot be proved separate (same runtime id, same data path, or `orca serve` exits 3), the live test is not run. | source.md:30 | task 1 (0.714, containment) |
| INF-011 | Cleanup: stop the second runtime (its own process only, by the pid printed at start), then remove the temporary directory. | source.md:31 | task 1 (0.727, containment) |
| INF-012 | In the second runtime, the test coordinator terminal creates Run A (`run-create`), then Run B. | source.md:38 | task 1 (0.875, containment) |
| INF-013 | Without acknowledging, `run-use --id <Run B>`. Record `run-current`. | source.md:40 | task 1 (1.0, containment) |
| INF-014 | `run-use --id <Run A>` again. Record `run-current`, then `check` (plain) and `check --peek`, and compare with step 3. | source.md:41 | task 1 (0.9, containment) |
| INF-015 | Acknowledge the batch with `--ack` and confirm the next batch and the end of the queue. | source.md:42 | none by matcher (best task 1, 0.571); covered by hand reading |
| INF-016 | Fenced caller: from a terminal that is not the bound coordinator (a worker terminal), run `check` and `run-use` against Run A and record the exact error shape | source.md:43 | task 1 (0.714, containment) |
| INF-017 | Repeat steps 3 to 5 once with a restart of the second runtime in between | source.md:44 | task 1 (0.714, containment) |
| INF-018 | Does `run-use` switch a bound terminal to another Run and back | source.md:48 | task 1 (0.714, containment) |
| INF-019 | Are queued messages lost: message ids and texts visible before the switch, after switching back, and whether any batch was replayed or reordered. | source.md:49 | none by matcher (best task 1, 0.533); covered by hand reading |
| INF-020 | What `check` says right after each switch (the Delivery id, the batch contents, empty or not, which Run it reads). | source.md:50 | task 1 (0.75, containment) |
| INF-021 | What a fenced caller sees: the exact error text and code, and whether it changes any Run state. | source.md:51 | none by matcher (best task 1, 0.583); covered by hand reading |
| INF-022 | Whether anything in the live runtime changed: `run-list` of the live runtime read before and after (read-only, from the live session), identical or not. | source.md:52 | task 1 (0.7, containment) |
| INF-023 | `PASS` (no loss, switch and return work, no live change), `FAIL` (loss, reorder or replay found, or any live change), `INCONCLUSIVE` (isolation could not be proved, or a step could not be completed), `NOT RUN`. | source.md:54 | none by matcher (best task 1, 0.444); covered by hand reading |
| INF-024 | Manual procedure, tracked: `docs/developer-guide/orca-run-use-test.md`. | source.md:58 | task 1 (0.909, containment) |
| INF-025 | Result file, tracked: `docs/developer-guide/orca-run-use-test-result.md`. Ships now with verdict `NOT RUN` and an empty observation table | source.md:59 | task 2 (0.824, containment) |
| INF-026 | The suite must not start Orca, call `orca`, or need network. | source.md:60 | none by matcher (best task 3, 0.333); covered by hand reading |
| INF-027 | a verdict of `PASS` or `FAIL` requires a filled disposable runtime id that differs from the live runtime id and no live Run id anywhere in the file | source.md:60 | task 4 (0.846, containment) |
| INF-028 | the WORKER-CONTRACT.md second-Run sentence still names this test | source.md:60 | task 1 (0.889, containment) |
| INF-029 | Nothing else: no new hook, no sweep change, no change to the Run rule text | source.md:61 | none by matcher (best task 1, 0.333); covered by hand reading |
| INF-030 | Never create, switch, close or reset a Run, worker or terminal in the live runtime or in Run `run_194a4f5c4a71` | source.md:71 | task 1 (1.0, containment) |
| INF-031 | the live run itself waits for the coordinator's go after `/sc:implement` | source.md:73 | task 1 (0.875, containment) |

## Findings

Full text, evidence and provenance of every row: `adversarial/merged-output.md`.

| id | grade | location | headline |
|---|---|---|---|
| M-B1 | Blocking (Missing) | plan:60 (with :34, :40, :82) | Task 3's checker tests that headings and strings are present, not the two checks the spec names: the guard commands, and the four live Run ids appearing only as "must not appear" |
| M-M1 | Medium | plan:60 | The `env -i` line rule scans prose and, if fixed by scanning fenced lines only, passes with zero fences |
| M-M2 | Medium | plan:32, :34, :60 | The plan says the guard comes before every mutating step but counts `serve` as mutating, and the guard needs the second runtime that `serve` starts |
| M-M3 | Medium | plan:60 | The mutating-verb list omits `check --ack`, plain `check`, Run close, `terminal create` and `task-create` |
| M-M4 | Medium | plan:71 | The result-file checker finds rows by substring and never rejects a disposable id equal to the live id |
| M-M5 | Medium (review-quality warning) | coverage-matrix.json:21 | The review's own 31-row matrix omits requirement-bearing clauses; no plan text changes |
| N1 to N9 | Note | various | Verdict-line wording, pid wording, step count, an unverified `deliveryId` field, a sentence-splitting risk, an index label, a stale literal id, the missing exclusions line in Constraints, and Task 6's missing dependencies |

### Finding M-B1: Task 3's checker cannot see the guard or the "must not appear" wording

- **Location:** plan:60 (with plan:34, plan:40, plan:82)
- **Mapped spec section:** source.md:29 (the guard), source.md:60 (deliverable 3, the deterministic checks)
- **Evidence:** plan:60 lists the seven headings, the strings of Task 1's acceptance criteria, `O1` to `O5`, the `env -i` line rule and the reset rule; neither `orca status --json` nor `orca orchestration run-list --json` is in it, and the nine mutations at plan:82 remove headings only (re-read by the judge and by the evidence validator).
- **Classification:** Missing (a spec-named deterministic check is absent in substance). The affected action is Task 3 and Task 5 acceptance.
- **Repair conditions:** (a) both guard commands inside the `## Guard` section; (b) each live Run id on a line that also carries the must-not-appear wording; (c) the guard commands appear in document order before the first `run-create` or `run-use` line; (d) one Task 5 mutation per condition. Residual limit, accepted: a text check cannot prove runtime isolation; only the manual Step 0 does.

## Recommendations

### Recommendation R-001: Strengthen Task 3 and Task 5 for the guard and the live-id wording
- **File:** .dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/TASK-WF-runuseSource-20261201-215551.md (Tasks 3 and 5)
- **Change:** add repair conditions (a) to (d) of M-B1 to Task 3's `_check_procedure` and one matching negative test each to Task 5.
- **Verifier:** re-run `/sc:reflect --mode pre` on the repaired plan and expect zero Blocking findings; after implementation, `uv run pytest tests/skills/test_run_use_procedure.py -v` passes and each new mutation case raises `AssertionError`.
- **Linked findings:** M-B1
- **Priority:** P0

### Recommendation R-002: Scope the line rule to fenced lines, assert it is non-empty, and derive the verb list from the source
- **File:** same plan (Task 3)
- **Change:** check only lines inside fenced blocks (house helper `_fenced_lines`, tests/docs/test_release_procedure.py:55), assert at least one fenced block and one command line, and build the verb list from source.md:71 plus source.md:19.
- **Verifier:** the Task 5 mutation "procedure with zero fences" raises `AssertionError`; the mutation "add `orca orchestration check --ack x` without `env -i`" raises.
- **Linked findings:** M-M1, M-M3
- **Priority:** P1

### Recommendation R-003: Say that `serve` is the exempt startup step
- **File:** same plan (Task 1, Hard rules and Steps bullets)
- **Change:** one sentence: `serve` starts the second runtime under `env -i` and a free-port check; the guard then runs before the first Run create or switch.
- **Verifier:** re-read Task 1 lines for "guard" and "serve" and confirm no sentence puts the guard before `serve`.
- **Linked findings:** M-M2
- **Priority:** P1

### Recommendation R-004: Make the result-file checker parse rows and reject the live id
- **File:** same plan (Task 4)
- **Change:** find rows `O1` to `O5` in the table, not in prose, and reject a disposable runtime id equal to `LIVE_RUNTIME_ID`.
- **Verifier:** a Task 5 mutation with a PASS verdict and a disposable id equal to the live id raises `AssertionError`.
- **Linked findings:** M-M4
- **Priority:** P1

### Recommendation R-005: Clean up the notes
- **File:** same plan (Task 1 Steps bullet, Constraints)
- **Change:** say "the seven steps after Step 0"; add one line to Constraints repeating the source's no-commit, no-push, no-upstream exclusions; list Tasks 3 to 5 as dependencies of Task 6.
- **Verifier:** re-read plan:23 and plan:35 and the `Depends on` line of Task 6.
- **Linked findings:** N3, N8, N9
- **Priority:** P2

## Inferred-claim audit

- `citations_inferred: 4`
- Inferred-fraction: `4 / 36` = 0.11

## Process notes

- Tier 2 forced by `--tier 2`; the rubric also escalated (Tier 1 card calibrated at 0.60, `S_dev_density` 0.2258, coverage degraded as parsed-sparse).
- Reviewers: opus class (analyzer) and haiku class (qa). The sonnet class was removed from the reviewer pool because the orchestrator that wrote the plan is on the sonnet class. Calibrator and judge: sonnet class. The calibrator shares a class with the plan's author, so `calibrator_diversity` is degraded. `t2_vendor_diversity` is single (one gateway).
- Debate: 2 rounds plus the invariant probe. Round 1 agreement 0.8235, Round 2 1.00. Two grade splits (variant 1 F2, the exclusions gap) and two high invariant items (INV-002, INV-003) were decided by the judge, not by the advocates.
- Remediation (workflow Wave 4R) was not applied. The routing script gives route `surgical` for blocking 1, label_high 0, medium 5. Applying it would archive the reviewed package and place a new one, which changes the plan path; the request was to stop and report.
