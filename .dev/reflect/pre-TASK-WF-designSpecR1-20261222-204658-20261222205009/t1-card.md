# Tier 1 reflection card (UC-1, pre-execution), second review

Spec: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md (186 lines: the design spec of issue 1591 plus a "Revision 1" section that lists the findings of the first review)
Tasklist: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md (18 tasks, 9 phases, depth deep; regenerated after the first review of TASK-WF-designSpec-20261222-194941, whose report is .dev/reflect/pre-TASK-WF-designSpec-20261222-194941-20261222195347/REPORT.md)
Grounding floor: Grep, Read and sed only (codegraph index_state error / graph:parse_failed).

## Coverage (deterministic script, artifacts/coverage_map.py; matrix in artifacts/coverage-matrix.md and .json)

- Pass 1 (REQ ids): 4 parsed (REQ-1591001..004, spec lines 145-148), all 4 matched by exact id on `Covers:` lines. coverage_pct = 1.0.
- Pass 2: 55 quote-pinned rows INF-001..055 (36 from the design body as in the first review, 19 from the Revision 1 section, lines 157 to 181), each verified verbatim on its cited spec line. 51 matched by containment (ratio 0.6 to 1.0), 4 unmatched: INF-005 (candidate-tree re-check, line 19), INF-034 (rollout slice order, line 137), INF-037 (guard tasks numbered after producer tasks, line 157), INF-047 (the task that registers `evidence` updates the roster test, line 167).
- coverage_pct_union = 55/59 = 0.9322. S_dev_density = 4/59 = 0.0678. inferred_count (55) > parsed_count (4), so coverage_degraded = parsed-sparse (Step 1B.2b).
- Unmapped rows read one by one: INF-005 is covered by Task 13 (candidate-tree check in `plan_ledger`, plan line 244 area); INF-034 and INF-037 are delivered by the task order (Tasks 10 to 12 producers, then Tasks 13 and 14 guard, `Depends on: Task 12` in Task 13) and by the slice table in Constraints; INF-047 is covered by Task 6 (it names `tests/cli/test_cli_registration.py` and `EXPECTED_TOP_LEVEL_COMMANDS`). All four are lexical misses.

## Structural signals

S_scope = 18 tasks. S_domains = 5 (code, tests, docs and protocol text, config, infra). S_dev_density = 0.0678. implementation_coverage_pct: null.

## Findings (each tagged Grounded with file:line, or [INFERRED])

F1. Task 18 cannot do what its acceptance line says for the run's own cited logs. Task 18 converts each raw log of the package with `capture --from` and requires `superclaude evidence check --range origin/integration...HEAD` to exit 0 "after the conversion" (plan line 301). But (a) Task 6 makes `capture --from` refuse `cited-evidence` for any path named by a ledger `evidence=` token (plan line 121), and the ledger of this run cites its own raw logs and is append-only; (b) `--range` reads commits (plan line 121: "every commit introduced by the range"), so it does not see raw logs that are still uncommitted. The "or states that the pre-commit hook is not installed" branch of the same bullet (plan line 301) is the only branch that can be met for cited files. [Grounded]

F2. The slice rule contradicts itself. Plan line 27: "A slice becomes its own commit only when the person typed `--commit-tasks` ... so a slice of more than 3 tasks is committed in parts at task boundaries". The requirement is "Each slice is its own commit" (requirements line 306). A slice committed in parts is not its own commit; the plan resolves the conflict for the 3-task cap by dropping the rule for slices S1 (5 tasks) and S5 (4 tasks). [Grounded]

F3. Task 8 points at a test that may not exist. Plan line 159: "shown by a test next to the existing allow-list test". `grep` of `tests/` for the key list finds `cleanup.claim` only as a value in `tests/issue_pipeline/test_handoff_cli.py:218` and `:249`; no test of an unknown `cleanup.` key was found. The allow-list itself exists (`src/superclaude/cli/issue_pipeline/handoff.py` lines 463 to 471, `SET_KEYS`). [Grounded for the grep; whether a refusal test exists elsewhere is [INFERRED] unknown]

F4. Task 6 carries many deliverables (the capture verb with two modes, the check verb with four inputs, the policy lookup, the roster test update, the lookup tests), which strains the template rule that each Task heading is one implementable change. [INFERRED: judged from the task text; no check that the executor cannot do it]

F5. The `check` inputs are not stated to be exclusive or combinable. Plan line 121 lists `--staged`, `--range`, `--files` and `--limits`; nothing says whether two of the first three may be given together or what a call with none does. [Grounded]

F6. Verified clean: each of the 21 merged findings of the first review is addressed by a named task (M-01 ordering: Tasks 10 to 12 before Tasks 13 and 14, `Depends on: Task 12` in Task 13; M-02 Task 16; M-03 Task 13; M-04 and M-19 Task 1; M-05 Task 8; M-06 and M-21 Task 7; M-07 Constraints slice table; M-08 Task 12; M-09 and M-10 and M-14 and M-18 Task 6; M-11 Task 13; M-12 Tasks 3 and 5; M-13 Task 16; M-15 Task 9; M-16 Task 13; M-17 Tasks 4, 6, 7 and 14; M-20 Task 18). The plan passes the workflow gate checks run by the orchestrator: 18 contiguous task numbers, 9 phases, `Depends on` names only a lower task, REQ ids only on `Covers:` lines, no numbered or checkbox line, no absolute path, `Start state:` bullets on Tasks 6, 8, 13 and 15. The files named by the new tasks exist and their cited lines match (handoff.py 463-471, WORKER-CONTRACT.md:73 and :461, worktrees.md:17, test_cli_registration.py:34, test-suite-and-ci.md:89, vcs.py:449, main.py:627). [Grounded]

## Recommendation

Rewrite the Task 18 acceptance bullet so that it names `check --files` or `--staged` over the package's evidence and drops the conversion of cited logs (F1); state the slice-commit rule without "committed in parts" (F2); name the allow-list test Task 8 adds (F3). F4 and F5 are notes. Checks after each repair: a Grep of the plan for `exits 0 after the conversion` (F1), for `committed in parts` (F2) and for `allow-list test` (F3).
