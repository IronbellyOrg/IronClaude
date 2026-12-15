# Wave 1B: UC-1 coverage matrix (spec: source.md, tasklist: the plan)

Pass 1 (ID_REGEX `R-\d+|REQ-\d+|SPEC-\d+|T-\d+`): 0 labeled IDs. The source labels its requirements `R1` to `R6` (no hyphen), which the regex does not match. parsed_count = 0.
Pass 2 (inference): 9 rows, each with a verbatim quote and a `source.md` line. inferred_count = 9 > parsed_count = 0, so Step 1B.2b fires: `coverage_degraded: parsed-sparse`, the Tier-1 stop is forbidden, route to Tier 2.

Plan = `.dev/tasks/to-do/TASK-WF-c1C3Source-20261208-174549/TASK-WF-c1C3Source-20261208-174549.md` (cited as plan:Task N). Spec = `.dev/tasks/to-do/TASK-WF-c1C3Source-20261208-174549/source.md`.

| id | source | quote (verbatim, shortened to the first clause) | spec cite | matched task (containment) | method |
|---|---|---|---|---|---|
| INF-001 | inferred | R1. **Prove the cause with a free test (no model call).** A fixture transcript shaped like the evidence (first an `attachment` record of type `instructions` larger than the current window | source.md:31 | Task 1 | containment |
| INF-002 | inferred | R2. **Product fix, the smallest that makes the fixture known and bounds the cost.** Raise the window so a transcript of up to 4 MiB is read whole | source.md:33 | Task 1 | containment |
| INF-003 | inferred | ... update every place that states or pins the 256 KiB value: ... the comment in `src/superclaude/cli/sweep/models.py` (about "256 KiB"), and `docs/user-guide/commands.md` (the size-limits line) | source.md:33 | Task 1 (tests, models comment) and Task 2 (docs line) | containment |
| INF-004 | inferred | R3. **Cost and side effects are bounded (measured, not assumed).** Record the wall time of one read-only `superclaude sweep run` on this host before the change | source.md:35 | Task 3 | containment |
| INF-005 | inferred | R4. **The next failure explains itself.** (a) `superclaude asks relay --send` summary ... add the key `unknown_rows` (the count) | source.md:37 | Task 4 | containment |
| INF-006 | inferred | (b) In the paid suite (`tests/paid/`), every relay pass summary the harness reads ... is saved in the case notes, and the C1 and C3 assertion messages name the scan value and the unknown-row count | source.md:37 | Task 5 | containment |
| INF-007 | inferred | R5. **One gated paid run (needs the coordinator's go).** After R1 to R4 pass their free gates, run `tests/paid/test_terminal_asks_real.py` once | source.md:39 | Task 6 | containment |
| INF-008 | inferred | R6. **Pull request.** Branch `ironbelly/issue-1142-c1c3`, opened with `/sc:pr-submit --monitor 3` ... the commit also holds the untracked evidence folders | source.md:41 | plan Constraints (the PR bullet), outside the executor | containment (judged; a constraint, not a task) |
| INF-009 | inferred | Free gates before any spend: `uv run pytest tests/sweep tests/paid -q`, the relay tests under `tests/`, `make lint`, `uv run ruff format --check src/ tests/`, `make test` | source.md:49 | Task 5 (acceptance) | containment |

coverage_pct (parsed-only) = null (parsed_total 0). coverage_pct_union = 9/9 = 1.0000. unmapped_requirements_union = []. S_scope = 6 tasks. S_domains = 3 (sweep product code, relay product code, tests/docs). S_dev_density = 0/9 = 0.00.
Notes for reviewers (not matrix rows): source.md section 1 is the question-first analysis (evidence and verdict), context for the plan's Goal, not a requirement. Section 3 Constraints are carried into the plan's Constraints. The "found, not fixed" paragraph (source.md:47) is intentionally not a task.
