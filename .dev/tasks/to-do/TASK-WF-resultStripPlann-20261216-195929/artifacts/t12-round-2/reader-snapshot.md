# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/snapshot.md
Status: complete
## Findings
none
## Checked
The file is 9 lines; every sentence was compared with code or data.
- Line 3, "Three verbs ... each with `--run <run dir>`": `--run` is defined for every verb in `build_parser` (scripts/iterplan.py:248); `pull`, `carryover` and `ongoing` are registered with `needs_run` true (iterplan.py:784-786). `carryover` and `ongoing` both need the snapshot `pull` writes (iterplan.py:715-717, 746-748), so `pull` first is right.
- Line 5, `pull`: `snapshot.pull` (scripts/lib/snapshot.py:222-256) reads every configured repository (open issues, pull requests) and the board, then counts live. It loops twice, so one automatic re-read, and a second mismatch raises `E-ITER-SNAPSHOT-COUNT` with exit 1 (snapshot.py:250-256; error-codes.json:122-128). `write_pull` runs only after `pull` returns, and it writes `keys.tsv` and the other tables, then `snapshot/current` last (snapshot.py:360-380). `SKILL.md:136` gives "run `pull` again" as the action for that code.
- Line 6, `carryover`: `carryover_rows` (snapshot.py:512-570) gives one row per board row whose iteration equals the ending iteration, whose key is an open issue in the snapshot, and whose repository is in scope. `remaining` and `why` are filled only when `closeout_note` finds a marker with verdict `not_done` (snapshot.py:492-509). The output is `carryover.tsv` (iterplan.py:731).
- Line 7, `ongoing`: `ongoing_rows` (snapshot.py:440-488) gives one row per open issue of each in-scope repository, with `picked_up` set to `picked-up` or `none`. The output is `ongoing.tsv` (iterplan.py:757).
- Line 9, "only reads GitHub": all three verbs use `ghmod.Gh` `api_json` and `graphql` reads. The closed writes in lib/gh.py are not called from snapshot.py or from these verbs. "`pull --refresh` is not built": iterplan.py:669-675 returns status `not-built`, exit 2, with that message. "The stops ... are in the error table of `SKILL.md`": `E-ITER-SNAPSHOT-COUNT`, `E-ITER-GH-READ` and `E-ITER-REPO-*` are all in the table (SKILL.md:125-136).
- Code files read: scripts/iterplan.py (lines 60-181, 240-262, 560-790), scripts/lib/snapshot.py (all), data/error-codes.json (lines 115-135), SKILL.md (lines 78-145). Also grepped lib/state.py, lib/gh.py and lib/live.py for the verb names and the read/write split.
- No other sentence disagrees: the file has no sentence beyond those above.
## Counts
blocking=0 medium=0 note=0
