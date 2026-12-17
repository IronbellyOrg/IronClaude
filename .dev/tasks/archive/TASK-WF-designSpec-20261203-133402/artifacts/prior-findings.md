# Third review of the issue 706 plan (UC-1, reviewers only)

Plan: .dev/tasks/to-do/TASK-WF-designSpec-20261203-132054/TASK-WF-designSpec-20261203-132054.md
Verdict: FAIL. Route: escalate (one regenerate already used). Counts: 4 Blocking, 6 Medium, 3 Note.

Deviations from the reflect protocol, stated plainly: two reviewers ran (haiku, analyzer lens: Tasks 1 to 9; opus, qa lens: Tasks 10 to 18). The blind calibration, the adversarial debate and the evidence-validator re-read did not run. Two Blocking findings were confirmed by reading the plan and the test file directly (R1-01 and R3-B2); the route rule then gives escalate whatever else the debate would decide. Findings below are the reviewers' own and not debated.

## Prior findings: all 17 of M2-01 to M2-20 in the reviewers' slices read resolved, except the open Q6-gate check (now R3-B1).

## Blocking

- R1-01 (confirmed by Grep): Task 8 adds `detail` and dimension keys to the sweep JSON, but `tests/sweep/test_report.py` lines 1659 and 1660 assert the row keys equal the old exact set and that no dimension key exists. Task 8 names no migration of that guard, and its own check "uv run pytest tests/sweep tests/asks -q passes" would fail.
- R3-B1: Task 15's criterion "a test shows both branches of this gate" cannot be run: the ask-relay line is built or not built at implementation time, with no switch like `JOIN_ENABLED`. This is the Augment comment left open when pull request 1137 merged.
- R3-B2 (confirmed by reading): Task 18 promises four sweep-file cases at every size cell but depends only on Tasks 4, 5 and 12; the ambiguous-join case needs Task 13, and "not yet merged" is not "not applicable".
- R3-B3: Tasks 13 and 15 check that a Q7 answer exists, not that it says "read-only here; stable ids only", unlike the Q1, Q3, Q5 and Q6 gates.

## Medium

- R3-M1: Task 15 says the open-session and ask-relay lines "need no sweep file"; the ask-relay values come from the sweep file's `safety_net`.
- R3-M2: Task 12 compares the Run set the observer shows with the file's `scope.runs` for equality, which will rarely hold, so the last-good path is almost never used; it also points at `view.py` 603 where only the scope source is read (Runs are at 1028).
- R3-M3: `SWEEP_DIR_MAX_ENTRIES` has no stated basis and the sweeps folder is never pruned, so reads would end in `too-many` for good.
- R3-M4: the automatic folder search is on for live-mode tests run inside this checkout (40 `LiveSource(` uses; the golden screen test `tests/observe/test_linkoff_screen_reference.py`), so they would depend on local `.json` files.
- R3-M5: Task 12 does not say where the age and labels are drawn, yet Task 18 renders them after Task 12 alone.
- R3-M6: Task 14 does not name the closed snapshot schema file (`src/superclaude/cli/observe/snapshot.schema.json`) or the version rule.

## Note

- R3-N1 and R1-02: stale line numbers in `models.py`, `probes.py` and `report.py` (for example `to_json` is at 822, not 809).
- R3-N2: Task 10 should say once that "search allowed but no ancestor found" is NOT_CONFIGURED.
- R3-N3: `FixtureSource` at line 92 is in `collector.py`, not `commands.py`.

## Checked and found correct

Both reviewers confirmed the cited code in `view.py`, `collector.py`, `export.py`, `adapter.py`, `commands.py`, `sanitize.py`, `probes.py`, `commands.py` of the sweep and `relay.py`; no task depends on a higher number; the three DECISION NEEDED lines are not decided; no Orca command or write path is added; question text cannot reach the record or snapshot.

## Not checked

The owner's comments on issues 706 and 409; the runtime dispatch id (V-8); who reads the observer snapshot.
