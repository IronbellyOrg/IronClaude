# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md
Status: complete
## Findings
none
## Checked
Read refs/map.md in full (13 lines) and compared each sentence with the code and data:
- Line 3 "Two verbs, no worker": `build map` and `check map` are registered as plain verbs for wave 7 (iterplan.py:1652, 1705); neither spawns a worker.
- Line 5 `build map`: `_build_map` (iterplan.py:1582-1649) refuses (exit 1, "wave 6 has not ended") unless `state.ends_6` is true (state.py:834, the `assign` receipt is ok and `plan/assignment.tsv` exists). It writes `plan/map.json`, `PLAN.md` and `overview/<owner>.md` for each distinct story owner (and deletes stale overviews). The plan and overview texts are built before any file is written, and a problem list or render error returns before any write, so "nothing is written when any of them fails" holds.
- Line 6 `check map`: `_check_map` (iterplan.py:1655-1702) fails (exit 1) when `plan/map.json` or `PLAN.md` is missing, or when a fresh `workmap.build` does not match the stored bytes ("plan/map.json is older than the run's files: run build map again"). It then runs `mapcheck.check`, whose `CHECKS` list is MAP-1 to MAP-26 (mapcheck.py:618). The inputs are the map, PLAN.md and the overview files. The failure result carries the problem count and `first` as "<check id>: <message>". All problems go into `Result.errors`, which `_finish` passes to `state.write_receipt` as the receipt's `errors` list (iterplan.py:297-306, state.py:500-525).
- Line 8: the advice to fix the cause earlier and rebuild matches the stale-map refusal. The "never edit" rule is an instruction and states nothing the code decides.
- Line 12 rulings: `data/vocabulary.json` `ruling_kinds_approver_only` (lines 27-38) is exactly include, move, theme-owner, branch-role, pipeline, release-status, launch, assignee-remove, feature, task-merge, the same ten as the file. `rulings.add` requires the approver's quoted words (`RE_QUOTE`) for these (rulings.py:250-254). `task-merge` takes the task as key and the host as value, and the value must equal `ctx["proposed_merges"][key]` (rulings.py:152-159). That context comes from `task_merge_proposals` in `plan/map.json` (iterplan.py:435-441), which `workmap.build` writes (workmap.py:586), so it is the host the last `build map` proposed.
Code files read: scripts/iterplan.py (lines 278-322, 415-455, 1540-1730), scripts/lib/mapcheck.py (505-637), scripts/lib/rulings.py (all), scripts/lib/state.py (500-575, 834-840), scripts/lib/workmap.py (480-600), data/vocabulary.json (1-80, 370-450). No sentence names a file, ref, verb, flag, code or exit that is missing or wrong.
## Counts
blocking=0 medium=0 note=0
