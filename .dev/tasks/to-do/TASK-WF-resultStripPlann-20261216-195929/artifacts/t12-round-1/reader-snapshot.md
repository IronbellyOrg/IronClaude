# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/snapshot.md
Status: complete
## Findings
none
## Checked
Read refs/snapshot.md in full (9 lines, 7 checkable sentences) and compared each with the code and data below.
- `pull` (snapshot.md:5): scripts/iterplan.py:672-710 and scripts/lib/snapshot.py:222-256. It reads every configured repository, then the Project board, then counts live again. A mismatch goes round the two-attempt loop once more by itself. A second mismatch raises `E-ITER-SNAPSHOT-COUNT` with exit 1 (snapshot.py:250-256). Nothing is written before the counts agree (`write_pull` runs after `pull` returns, snapshot.py:360-380). `snapshot/current` is written last.
- `carryover` (snapshot.md:6): iterplan.py:713-741 and snapshot.py:512-570. It writes `carryover.tsv`. It keeps a row only for a board row in the ending iteration whose key is an open issue in the snapshot and whose repository is in scope. It copies "remaining" from a closeout note whose verdict is `not_done` (snapshot.py:492-509).
- `ongoing` (snapshot.md:7): iterplan.py:744-777 and snapshot.py:440-488. It writes `ongoing.tsv`, one row per open issue of an in-scope repository. `picked-up` is set when evidence holds an assignee, a pull request (closing or naming) or a matching branch.
- "each with `--run <run dir>`" (snapshot.md:3): all three are registered with the default `needs_run=True` (iterplan.py:784-786). The `--run` flag is built in iterplan.py:247-251 and enforced at :390-392.
- Order (snapshot.md:3): `carryover` and `ongoing` return `E-ITER-SNAPSHOT-COUNT` when no snapshot exists (iterplan.py:656-665, 716, 747). Wave 1 ends only when `keys.tsv`, `carryover.tsv` and `ongoing.tsv` exist and `pull` was ok with count_agrees (state.py:782-789). This agrees with the stated order.
- "only reads GitHub" (snapshot.md:9): every call in snapshot.py goes through `api_json`, `api_json_optional` or `graphql` with query text only.
- `pull --refresh` (snapshot.md:9): iterplan.py:668-676 returns status `not-built` with exit 2 and the message "pull --refresh is not built in this version".
- Error table (snapshot.md:9): SKILL.md:134 and 136 hold `E-ITER-GH-READ` and `E-ITER-SNAPSHOT-COUNT`. SKILL.md:120 holds `E-ITER-RUN-NOT-FOUND`, which `_facts` raises (iterplan.py:647-653). data/error-codes.json:123-127 lists `E-ITER-SNAPSHOT-COUNT` as wave 1, exit 1. SKILL.md:83 lists wave 1 as "Snapshot and state of work" with `refs/snapshot.md`.
Code files read: scripts/iterplan.py (lines 143-170, 230-422, 640-790), scripts/lib/snapshot.py (whole file), scripts/lib/state.py (380-440, 765-790), data/error-codes.json (lines 119-127), SKILL.md (lines 58, 83, 120-144). No other sentence in the file makes a claim the code decides.
## Counts
blocking=0 medium=0 note=0
