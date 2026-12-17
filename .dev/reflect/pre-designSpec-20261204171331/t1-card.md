# Tier 1 reflection card (UC-1, pre-execution)

Inputs. Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md` (344 lines). Tasklist: `.dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md` (13 tasks in 5 phases). Coverage artifacts: `.dev/reflect/pre-designSpec-20261204171331/artifacts/coverage-matrix.json` and `coverage-matrix.md`.

## Coverage (deterministic)

- Pass 1 (ID regex R-/REQ-/SPEC-/T-): 0 parsed requirements. The spec labels its requirements R1.1 to R9.1 (no hyphen) and keeps them in `merged-requirements.md`, so the regex cannot see them.
- Pass 2 (quote-pinned inference): 72 inferred rows, every quote verified verbatim at its cited spec line.
- Containment match (threshold 0.6, single task): 54 of 72 matched, `coverage_pct_union` 0.75, 18 unmapped, `S_dev_density` 0.25, `S_scope` 13 tasks, `S_domains` 3 (code, tests, docs).
- `coverage_degraded: parsed-sparse` (inferred 72 greater than parsed 0): Tier-1 stop is forbidden, so this run goes to Tier 2.

## Structural read of the plan against the spec

- Every one of the 13 delivery slices of the spec (source.md:278-292 table) has exactly one task, in the same order, and each task holds the changes the spec assigns to that slice.
- The spec's dependency list (`source.md:294`) says "7 needs 1 and 6". The plan's Task 7 says "Depends on: Task 1, Task 5, Task 6" (plan:98). Task 5 is needed because it defines `_URL_CONTEXT_BYTES_RE`, which Task 7 applies, so the plan is more exact than the spec here.
- Line anchors named in the tasks were re-checked against the files on disk: `_git_object_hit` at `scripts/worktree_cleanup.py:2556`, `scan_nested_repos` at 2625 with its `try` at 2649 and failure check at 2672, `_scan_git_folder` at 2699 with its link branch at 2712-2720, `_scan_tracked` at 3019, the re-reads at 3149 and 3182, the prune call at 4655-4658, and the test and docs anchors (docs rows at 661 and 664). They hold.

## Findings

Grades follow the review rule: Blocking only when a named decision, required deliverable or safety property changes; Medium for a real non-blocking weakness; Note for form.

| id | grade | claim | citations |
|---|---|---|---|
| F1 | Note: traceability from requirement to task is by prose only | The spec ties each component to requirement ids (R1.1 to R9.1) in its inventory tables, but the plan's tasks point at "MR section N" and never carry those ids, so no mechanical requirement-to-task check is possible (this is also why Pass 1 finds nothing). | `.dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:73` quote "R1.1, R1.8"; `.dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md:20` quote "MR in the tasks below means" |
| F2 | Note: the packed-store fixture of Task 2 has no skip-with-reason clause | The spec says to confirm the orphan-root and packed fixtures run as described and otherwise skip with the recorded reason. Task 10 carries that clause; Task 2's `commit-packed` fixture does not. | `.dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:338` quote "confirm the orphan-root and packed fixtures run as described (otherwise skip with the recorded reason)"; `.dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md:138` quote "the test is skipped with the recorded reason" |
| F3 | Note: no task asks the nested tests to assert the secret is absent from notes and output | The spec's test rule says the secret must be absent from the reason and, for nested cases, from notes and output. The plan's constraint covers the reason only, and Task 2 and Task 3 acceptance do not repeat the notes and output part. | `.dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:270` quote "assert the secret is absent from the reason (and from notes and output for nested cases)"; `.dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md:23` quote "Every refusal reason names a path, a patch, a folder, a tree-entry part or an index part, never matched text." |

No Blocking finding. The 18 unmapped inferred rows are, on inspection of `coverage-matrix.md`, cross-cutting statements that the plan holds in its Constraints section (for example INF-001, INF-006, INF-070), wording differences on content a task does carry (for example INF-004, INF-030, INF-040), or statements about the design stage itself; this card asks the Tier 2 reviewers to adjudicate every unmapped row rather than trust this reading.

## Recommendation

None that blocks. Optional, in this order: add the skip clause to Task 2 (F2), add one acceptance bullet for notes and output absence to Task 3 (F3), and note the requirement ids per task (F1).
