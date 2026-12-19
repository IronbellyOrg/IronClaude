# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/snapshot.md
Status: complete
## Findings
none
## Checked
The file has 7 lines and four checkable statements. Each was compared with the code:
- "Three verbs, in this order ... each with `--run <run dir>`": `pull`, `carryover` and `ongoing` are registered in that order (scripts/iterplan.py:784-786) and listed in that order in ALL_VERBS (iterplan.py:76-78). `--run` is required for every verb that is registered with needs_run (iterplan.py:392, 248). All three are registered at wave 1 and none sets needs_run=False (only `intake` does, iterplan.py:643). `carryover` and `ongoing` both need a current snapshot (iterplan.py:715-717, 746-748), so `pull` comes first.
- `pull` "reads GitHub and writes the snapshot. When its counts disagree it reads once more by itself; a second mismatch is `E-ITER-SNAPSHOT-COUNT`": snapshot.py:222-256 runs two attempts (`for _attempt in (1, 2)`) and raises SnapshotError with code E-ITER-SNAPSHOT-COUNT, exit 1, when the second attempt still differs. iterplan.py:685-694 turns that into a failed result, and the previous snapshot stays current. The code is in data/error-codes.json:123-128 with exit 1. "run `pull` again" is consistent with that, since nothing is written on failure.
- `carryover`: "the carry-over of the ending iteration, with what remains when a closeout note says `not_done`": snapshot.py:512-570 selects board rows whose iteration equals the ending iteration, and copies `remaining` and `why` from a closeout note. closeout_note (snapshot.py:492-509) matches only the marker verdict `not_done` (snapshot.py:42, 499). The result is written to carryover.tsv (iterplan.py:731).
- `ongoing`: "for each open in-scope issue, whether work on it was picked up": snapshot.py:440-488 writes one row per open issue of an in-scope repository, with picked_up of `picked-up` or `none`. The result is written to ongoing.tsv.
No file, ref, flag, key, code or exit is named beyond the above, and all exist. Code files read: scripts/iterplan.py (lines 66-96, 560-790), scripts/lib/snapshot.py (lines 215-290, 436-570), data/error-codes.json (lines 115-135); grep over scripts/lib for other `carryover` and `ongoing` uses (live.py, state.py, workmap.py), which showed nothing that contradicts the file.
## Counts
blocking=0 medium=0 note=0
