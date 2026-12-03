# Tier 1 reflection card (UC-1, pre-execution), second review

Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261203-123603/TASK-WF-designSpec-20261203-123603.md` (18 tasks, 6 phases; regenerated from the first plan after its review)
Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261203-123603/source.md` (the design, 260 lines unchanged and byte-identical to the original, plus a section "Revision 1" that lists the first review's findings)
Prior review: `.dev/tasks/archive/TASK-WF-designSpec-20261203-120201/reflect/REPORT.md` and `reflect/adversarial/merged-output.md` (9 Blocking M-01 to M-09, 11 Medium M-10 to M-20, 6 Note M-21 to M-26)
Grounding: Grep, Read and one batched read-only Bash script; codegraph unlisted (`graph:unlisted`).

## Structural signals

- S_scope 18 tasks; S_domains 3 (docs, code, tests); labelled IDs 0, so Pass 2 inferred 60 quote-pinned rows (the first run's 51 plus 9 rows for the Revision 1 section); `coverage_pct_union` 0.8833 (53 of 60); `S_dev_density` 0.1167; `coverage_degraded: parsed-sparse`.
- The six rows with the lowest ratios are covered in substance by Tasks 7, 8, 10, 11, 12, 14 (phrasing under the 0.6 containment threshold); the matrix is in `artifacts/coverage-matrix.md`.

## Candidate checks of the nine prior Blocking findings (orchestrator reading, ungraded)

- M-01 Q3 gate: Task 8 gate names Q3; Constraints first DECISION line now covers Q1, Q2, Q3 and states the lifecycle fallback; Tasks 13, 14, 17, 18 named for the fallback.
- M-02 age and skew: new Task 12 (view) owns age, `SKEW_TOLERANCE_S`, stale label, note; Task 10 converts `collected.end`.
- M-03 verbatim facts: Task 10 adds `policy` and `safe_to_close_reason`; Task 13 lists evidence, policy, reason; the plan says it overrides the design type.
- M-04 shape checks: Task 10 text and criteria.
- M-05 order: Export is now Task 14 and depends on Task 13.
- M-06 branch: Task 7 extracts the name with six header cases.
- M-07 null semantics: Task 8 narrowed.
- M-08 reader test: Task 8 criteria runs `run_sweep` in `tests/asks/` and lists readers.
- M-09 Q7 gate: Tasks 13 and 15 gated; third DECISION line covers Q5 to Q7.

## Risks the card cannot close

- Plan line citations and code line numbers were carried from the first review; the code facts of Tasks 7, 8, 10 to 15 were re-read only for the lines the review corrected.
- New renumbering (Tasks 12 to 18 shifted) may leave stale task references in text; the orchestrator did not check every "Task N" mention.
- The owner answers quoted by the plan are unverified (stated in Constraints).

## Tier decision input

S_domains 3 and `coverage_degraded: parsed-sparse`: Tier 2.
