# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md
Status: complete
## Findings
none
## Checked
Read refs/map.md in full (13 lines) and compared each sentence with the code and data.
- Verbs `build map` and `check map`, both registered for wave 7, no worker: scripts/iterplan.py:1582-1652 (`_build_map`, `register("build map", ..., 7)`) and :1655-1705 (`_check_map`, `register("check map", ..., 7)`). `--run` flag exists: iterplan.py:247-251.
- `build map` refuses unless wave 6 ended: iterplan.py:1585 calls `state.ends_6` (state.py:834, `assign` ok and `plan/assignment.tsv` exists). Writes `plan/map.json`, `PLAN.md` at the run root and one `overview/<person id>.md` per story owner (iterplan.py:1611-1635, 1648). Everything is computed before the first write, so a failure writes nothing (iterplan.py:1597-1623). Stale overviews of people who no longer own a story are removed (:1631).
- `check map`: refuses when `plan/map.json` or `PLAN.md` is missing (:1659) or when a fresh rebuild differs from the stored map, with the message "plan/map.json is older than the run's files: run build map again" (:1669-1677). It then runs `mapcheck.check` on the map, PLAN.md and the overview texts (:1687). Check ids are `MAP-1` to `MAP-26` (lib/mapcheck.py:618). A failure returns kv `problems` (count) and `first` as "<id>: <message>" (iterplan.py:1693), and all problems in `errors`, which `_finish` writes to the receipt (iterplan.py:304; lib/state.py write_receipt stores `"errors"`).
- Rulings: `ruling add` exists (iterplan.py:527). data/vocabulary.json lists the kinds and who may record each (`ruling_kinds_approver_only`, `ruling_kinds_approver_or_cited`, `ruling_kinds_session`). `task-merge` is approver-only (vocabulary.json:37). An approver-only ruling needs the approver's quoted words as source (lib/rulings.py:250-254; vocabulary.json:417). `task-merge`: the key is the small task and the value must equal the host in `task_merge_proposals` of `plan/map.json`, which `build map` writes (rulings.py:152-159; iterplan.py:435-440; lib/workmap.py:586).
- Code files read: scripts/iterplan.py (verb code, Result, receipt, ruling add), scripts/lib/state.py (ends_6, write_receipt, note_map_written), scripts/lib/rulings.py, scripts/lib/mapcheck.py (check ids and `check`), scripts/lib/workmap.py (load_inputs and the merge fields). Data: data/vocabulary.json.
No other sentence disagrees: the file contains only these claims.
## Counts
blocking=0 medium=0 note=0
