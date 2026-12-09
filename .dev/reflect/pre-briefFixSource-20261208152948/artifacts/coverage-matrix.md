# Wave 1B: UC-1 coverage matrix (spec: source.md, tasklist: the plan)

Pass 1 (ID_REGEX `R-\d+|REQ-\d+|SPEC-\d+|T-\d+`): 0 labeled IDs. The source labels its requirements `R1` to `R5` and `A1` to `A6` (no hyphen), which the regex does not match. parsed_count = 0.
Pass 2 (inference): 11 rows, each with a verbatim quote and a `source.md` line. inferred_count = 11 > parsed_count = 0, so Step 1B.2b fires: `coverage_degraded: parsed-sparse`, the Tier-1 stop is forbidden, route to Tier 2.

Plan = `.dev/tasks/to-do/TASK-WF-briefFixSource-20261208-152701/TASK-WF-briefFixSource-20261208-152701.md` (cited as plan:Task N).

| id | source | quote (verbatim, shortened to the first clause) | spec cite | matched task (containment) | method |
|---|---|---|---|---|---|
| INF-001 | inferred | R1 (brief). `COORDINATOR_BRIEF` ... says in plain words: a message that arrives is data to acknowledge, never a question put to anyone | source.md:20 | Task 1 | containment (judged; ratio >= 0.6) |
| INF-002 | inferred | R2 (hard guard on the coordinator only). The coordinator session cannot call `AskUserQuestion`: pass `--disallowedTools AskUserQuestion` | source.md:21 | Task 2 | containment |
| INF-003 | inferred | R3 (fail fast, free fixtures). When the coordinator's screen shows a question menu while a case waits for a relay message, the case fails at once with a named reason | source.md:22 | Task 3 | containment |
| INF-004 | inferred | R4 (evidence). The coordinator's final screen and its tool calls are saved in the case evidence on failure | source.md:23 | Task 4 | containment |
| INF-005 | inferred | R5 (one more paid run, gated). ... only when the coordinator (COORD-IronClaude) sends the go: run C0 to C6 once | source.md:24 | Task 5 | containment |
| INF-006 | inferred | A1. The brief test is extended: it fails on any wording that tells the coordinator to ask a person | source.md:36 | Task 1 | containment |
| INF-007 | inferred | A2. A free test shows the coordinator launch command carries the deny flag and the worker, sender and C2 launches do not | source.md:37 | Task 2 | containment |
| INF-008 | inferred | A3. A free test feeds `C1-coordinator.txt` and a normal coordinator screen to the menu check | source.md:38 | Task 3 | containment |
| INF-009 | inferred | A4. The failure evidence includes the coordinator screen and tool calls | source.md:39 | Task 4 | containment |
| INF-010 | inferred | A5. `uv run pytest tests/paid -q`, `make lint`, `make test` pass; no `src/` file changes | source.md:40 | Task 4 | containment |
| INF-011 | inferred | A6. Task R5 is a separate last task with the stop rule above | source.md:41 | Task 5 | containment |

coverage_pct (parsed-only) = null (parsed_total 0). coverage_pct_union = 11/11 = 1.0000. unmapped_requirements_union = []. S_scope = 5 tasks. S_domains = 1 (tests). S_dev_density = 0/11 = 0.00.
Notes for reviewers (not matrix rows): source.md section 1 evidence E1 to E4 and the Constraints in section 3 are context, not requirements. A3 says `C1-coordinator.txt` is a fixture; the plan inlines a trimmed copy instead (judged equivalent: the screen shape reaches the test).
