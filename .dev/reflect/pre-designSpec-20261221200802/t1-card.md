# Tier 1 reflection card (UC-1, pre-execution)

Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/source.md` (design spec for issue 1347, 283 lines)
Tasklist: `.dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md` (15 tasks, 7 phases)

## Coverage

- Parsed requirement ids (Pass 1, `ID_REGEX`): 4 (REQ-1347001 to REQ-1347004, source.md lines 279-282). All 4 are matched exactly by a `Covers:` line (plan lines 30 to 264). `coverage_pct = 1.0`.
- Inferred rows (Pass 2): 44, quote-pinned. 29 match a task by containment (>= 0.6); 15 do not, listed in `artifacts/coverage-matrix.json`. `coverage_pct_union = 0.6875`. `inferred_count > parsed_count`, so `coverage_degraded: parsed-sparse` (the spec labels only the issue's four criteria; the design's own requirements are `MR-nn` ids that the regex does not parse).
- The unmapped inferred rows are mostly section headings (source.md lines 54, 63, 78, 101, 107, 113, 126, 136: the headings of design sections 3.0 to 3.8) and constraint sentences whose content is carried by a Constraints bullet or by task prose with different wording, not by a missing task. Real candidates: source.md line 223 (invariant I5, the second half: the watcher's durable state is never reset to turn health green) has no acceptance bullet in any task; source.md line 134 (the start-up health read does not exclude the `asks` module) is not stated in Task 13.

## Findings

- F1 (Medium, Missing in substance): the live proof named by the first issue criterion (`crontab -l` shows the engine line and `superclaude engine status` reports healthy, source.md line 279) cannot be produced by the plan's executor. Task 15 (plan lines 260 to 270) only records rows from the coordinator's report, and the Constraints bullet (plan line 19) says host steps belong to the coordinator. The plan discloses this; the source design assigns the live steps to the coordinator (source.md lines 159 to 173). Risk: the criterion reads as covered by `Covers: REQ-1347001` (plan line 264) while its proof is outside the tasklist.
- F2 (Medium): no task documents the new `engine status` text fields and the `--workspace` option for users. Source section 3.6 (source.md lines 126 to 130) designs them; Tasks 8 and 9 (plan lines 150 to 175) change `src/superclaude/cli/engine/cli.py` and tests but name no document, while `docs/user-guide/cli-groups.md` is touched only for the decision clause (plan line 231).
- F3 (Note): the plan's Task 3 depends on a payload field that the design marks UNVERIFIED (source.md line 71); the task makes the discovery its first step and writes `./artifacts/t3-ended-proof.md` (plan line 63 onwards). Acceptable as written; an executor that finds no proof must add a sweep source note, which the task also states.
- F4 (Note): Task 12 branches on a runtime fact (whether `check --peek` can be scoped to the Run mailbox) with both branches specified (plan lines 202 to 218); both have acceptance criteria. No gap found.

## Deviation / risk register (UC-1: coverage and best-practice grade)

- Best-practice grade: 4 of 5. Strong: every task names files and symbols with line ranges that were Read, every new test is named, dependents are listed. Weaker: task 1 acceptance relies on a mutation record (`./artifacts/t1-mutation.md`) for tests of existing behaviour, and the plan has no single task that owns the final whole-change gate except Task 15's last bullet.
- Blast radius: 15 tasks touch `coord_watch/{observation,changes,pending,state}.py`, `engine/{worker,workspace,cli,contract,allowlist}.py`, `sweep/` and the contract text; ordering by `Depends on:` serializes the shared files (`changes.py`: Tasks 4, 5, 11).

## Recommendations

- Add one acceptance bullet to Task 15 stating the live proof for the first criterion is recorded as "owed by the coordinator" with the exact commands `crontab -l` and `superclaude engine status`, so the dependency is explicit in the tasklist (plan line 264 region).
- Add a documentation bullet to Task 9 naming `docs/user-guide/cli-groups.md` (and `docs/developer-guide/sweep-engine.md`) for the new status output.
- Add to Task 7 or Task 3 an acceptance bullet that a failed or unseeded tick never resets `watch.json` or `fault.json` to turn `engine status` green.

confidence (self-reported, to be re-graded blind): 0.80
