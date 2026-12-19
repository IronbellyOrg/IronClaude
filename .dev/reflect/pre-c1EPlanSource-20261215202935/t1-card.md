# T1 card (UC-1, pre-execution): TASK-WF-c1EPlanSource-20261215-202600

Spec: `.dev/tasks/to-do/TASK-WF-c1EPlanSource-20261215-202600/source.md`. Tasklist: `.dev/tasks/to-do/TASK-WF-c1EPlanSource-20261215-202600/TASK-WF-c1EPlanSource-20261215-202600.md` (10 tasks, 4 phases). Executor class: unknown (`executor_class_source: unknown`). Written by the orchestrator, which also wrote the plan; the T2 reviewers are the independent check.

## Coverage map (Pass 1: labeled ids R-1 to R-14; Pass 2 found no unlabeled requirement)

| Requirement | Task(s) | Status |
|---|---|---|
| R-1 exit-3 sentences (B-1) | Task 7 | covered |
| R-2 exits 1, 2, 4 sentences | Task 7 | covered |
| R-3 told, meaning, steps of 24 codes (B-2 and sweep) | Task 1, Task 2 | covered |
| R-4 test: "run resume" vs RESUMABLE and blocked code | Task 3 | covered |
| R-5 refs/read.md third way (Med-1) | Task 5 (also Task 2 meaning, Task 8 rows 817 and 865) | covered |
| R-6 SKILL.md 110 and 114, apply.md, preview in steps (Med-2) | Task 4, Task 5, Task 2, Task 8 | covered |
| R-7 pin against "read, never written" (Note-1) | Task 6 | covered |
| R-8 Notes 3, 4, 5 | Task 2 (3, 4), Task 4 and Task 9 (5) | covered |
| R-9 design page and copy sweep | Task 7, Task 8, Task 9 | covered |
| R-10 shipped refs sweep | Task 4, Task 5 | covered |
| R-11 Note-2 count correction | Task 10 | covered |
| R-12 summary of the two lists | Task 10 | covered |
| R-13 house rules | Constraints, Task 10 | covered |
| R-14 independent reads | Constraints (run by the supervising session after the plan; no task by design) | covered by design |

coverage_pct 1.00 (14 of 14 mapped). S_scope: about 20 files; S_domains: 4 (skill data, skill docs, tests, design); S_dev_density 0.

## Concerns to test (leads for the reviewers, not findings)

- Task 2 and Task 3 depend on a closed list of told sentences that this plan only sketches; the executor words them. Does any acceptance criterion let a false sentence pass?
- Task 3 reads the blocked code and RESUMABLE with `ast`: is that feasible (RESUMABLE is a `frozenset({...})` call, `_block_run` writes a dict with a name)?
- The design tasks (7 to 9) rely on list A line numbers that may have shifted; does the plan say to use text, not numbers?
- Task 10 runs `make sync-dev` (writes `.claude/`): the plan says never stage `.claude/`.
- The plan carries facts in Constraints; are any of them wrong against the code?
