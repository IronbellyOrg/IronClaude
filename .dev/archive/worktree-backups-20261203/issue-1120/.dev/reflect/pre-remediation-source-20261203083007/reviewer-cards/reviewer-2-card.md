# Review card: reviewer 2 of 3 (returned by reflect-reviewer, persisted by the orchestrator)

persona: qa
model_class: haiku
model: haiku alias (ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-gw-tier2[1m])
self-reported confidence: 95%
scope: UC-1 pre-execution plan review; no implementation diff supplied

## Findings

| # | file:line | finding | grade | evidence |
|---|---|---|---|---|
| 1 | plan:50 | INF-016 is not delivered by the proposed test. Increasing `commits` to 100 in the lost-file squash setup does not make the new identity check reach an unreadable ancestor: Task 5 rejects that squash at its first unequal identity pair and keeps `match=differs`. The planned test expects `unchecked` where the prescribed implementation produces `differs`, so Task 2's green acceptance check cannot pass. The test needs a fixture that reaches an identity read and makes that read fail | Blocking (Decision: Task 2's post-fix acceptance check contradicts Task 5's required identity handling) | source.md:30; plan:42-54; plan:86 (early rejection rule) |
| 2 | source.md:34 | "No new lint or type errors" is absent from the matrix and the type-error portion has no acceptance check: Task 8 runs lint, synchronization checks and tests but specifies no type-error check or comparison against existing errors; the plan can pass all its stated checks without establishing this required condition | Blocking (Missing: verification of the required no-new-type-errors condition) | matrix ends its acceptance mappings at source lines 32 and 33 with no row for line 34 (coverage-matrix.txt:19-23); plan:125-128; Makefile:48-50 runs architecture lint and Ruff, not a type checker |
| 3 | coverage-matrix.txt:2-22 | Two further requirement-bearing spans are not represented explicitly: the second plugin script's byte-copy/same-mode requirement (Task 7 does deliver it, so traceability only) and the instruction that downstream stages must not turn a blocked or advisory closure green (no task or constraint carries it; no actual override established) | Note: incomplete requirement extraction | source.md:20, :49; plan:110-115 |
| 4 | plan:97 | Task 6 also instructs the executor to edit the reopen-guard comment although the spec limits the edit to line 387; explanatory text only | Note: cosmetic expansion | source.md:13, :18 |

## Coverage slice verdicts

All six originally unmapped rows (INF-008, 010, 012, 017, 019, 020) are substantively covered: INF-008 Task 7, INF-010 Tasks 2 and 3 before 5 and 6 (Task 4 another red check), INF-012 Tasks 3 and 6, INF-017 Tasks 5, 6 and 7, INF-019 Constraint 1, INF-020 Constraint 3 and Task 8. INF-001, 003, 004, 005, 006, 007, 009, 011, 013, 014, 015, 018, 021: confirmed covered (INF-002 is specified principally in Task 5). INF-016: refuted gap (the proposed fixture does not deliver the failed identity call; finding 1). The actual matrix-row gap is INF-016 despite its automatic "covered" match.

## Acceptance-check assessment

Task 1 observable and capable of failure; Task 2 observable but its fifth test conflicts with the prescribed fix; Task 3 observable and capable of failure; Task 4 exact call count and retained range assertion; Task 5 capable of failure but inherits Task 2's blocker and its filter does not select the Task 3 or Task 4 tests; Task 6 capable of failure; Task 7 capable of failure; Task 8 does not establish the omitted type-error condition.

## Adherence summary

Matrix units audited 21; substantively covered 20; blocking delivery gap 1; additional spans outside the matrix 3 (second plugin copy, no-new-errors acceptance, downstream closure restriction); Drift findings 4; Regression findings 0.

## Best-practice grade

3 out of 5.

## Verdict

FAIL. Findings 1 and 2 are Blocking. No commands or tests were run, no files changed; runtime outcomes unverified.
