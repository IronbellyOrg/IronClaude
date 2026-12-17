# Reflect report (UC-1, pre-execution): plan for issue 792

- Mode: pre. Tier reached: 2 (forced by the parse-density guard: the spec has no labeled IDs, 16 inferred requirements, 0 parsed).
- Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-121235/source.md
- Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-121235/TASK-WF-issueSummary-20261203-121235.md
- Output dir: .dev/reflect/pre-issueSummary-20261203121449/
- Verdict: **FAIL** (2 blocking findings)
- Status: partial (2 citations dropped by the evidence validator)
- Coverage: coverage_pct (parsed) null; coverage_pct_union 1.00 (16/16 inferred requirements covered, matrix in artifacts/coverage-matrix.md); coverage_degraded: parsed-sparse
- Calibrated confidence: first-pass card 0.63; reviewer 1 card 0.67; reviewer 2 card 0.76
- Ensemble: haiku (reviewer 1, analyzer) and opus (reviewer 2, qa); sonnet excluded as the executor class; calibrators on sonnet; t2_vendor_diversity single (all models via one gateway); merge method adversarial, convergence 1.00 (quick depth, Round 1 only)
- Executor class: resolved by session model (sonnet alias, executor_class_source: env-heuristic)

## Blocking findings (what to fix in the plan)

**F1 (HIGH, Blocking Decision): Task 3 names no working host for the invalid-contract table.**
A new entry in `SECTIONS` (report.py:740-754, 13 entries) breaks the test that pins 13 sections (tests/sweep/test_report.py:552-557). Putting the table inside `_could_not_determine` after its early return (report.py:503-508) hides invalid contracts on rows of any other class. A host that works: `_retained_problems` (report.py:542-572, no early return, one bullet per problem), or a block placed before the early return in `_could_not_determine`. The row filter must be "any note starts with the prefix", because other notes can come first (classify.py:403, :994).
Fix: Task 3 names the host and the filter, and its acceptance criteria are rewritten to match (no new SECTIONS entry; test_report 13-section test unchanged).

**F4 (MEDIUM, Blocking Decision): Task 2 accepts every `succeeded` contract with Orca `failed`.**
WC-5 (src/superclaude/core/WORKER-CONTRACT.md:62) allows it only when an authorized commit failed or was refused, and the worker body then starts `worker_status: succeeded; commit not made`. The signal exists: `OrcaObservation.body_text` (models.py:151), first line read at classify.py:298-301.
Fix: Task 2 accepts the pair only when the body's first line starts `worker_status: succeeded; commit not made`; a missing `body_text` is "outcome evidence unavailable" and raises no flag. Task 4 gets matching rows (with marker accepted, without marker flagged, body unavailable not flagged).

## Medium (warning, not a fix trigger)

**F5:** Task 2's acceptance bullet says `contract_problems` returns `()` for `keys_present=None`, but its text skips only the missing-key check. Say "an otherwise valid contract". (Citation to source.md:21 dropped; plan lines 42, 45-46, 68 carry the claim.)

## Notes
- F2: all seven keys required on every contract matches the issue text (source.md:12-14, the citation of WORKER-CONTRACT.md:34 was dropped because WC-4 makes `blocked_question` and `reason` conditional). Owner should know a real succeeded contract that leaves out `blocked_question` or `reason` will be flagged, and the test helper `contract()` (tests/sweep/conftest.py:283-296) leaves out None-valued keys. No existing exact-notes test has a contract row (test_cli_contract.py:384,487; test_project_scope.py:377,496).
- F3: Task 4 rows to consider: status in another case, whitespace-only blocked_question given directly, non-mapping YAML, Orca `partial` (not flagged), non-string status.

## Evidence validator
Ran. citations_total 24, citations_revalidated 24, citations_dropped 2 (F2 WORKER-CONTRACT.md:34; F5 source.md:21), citations_inferred 1. One extra claim ("`_retained_problems` has no early return") was checked by the orchestrator at report.py:542-572 and holds.

## Grounding
Codegraph not fresh for this run (index had unresolved references); Grep/Read used. Not verified: runtime behavior; no tests were run.
