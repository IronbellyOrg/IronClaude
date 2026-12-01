"""Restate the report statements the evidence validator dropped or corrected.

Each pair is (old, new). The old text must occur exactly once or the script stops.
Run after build_report.sh: uv run python fix_dropped.py REPORT.md
"""
import sys

FIXES = [
    # dropped #13: P:52 is the Task 2 acceptance, P:75 the Task 4 acceptance
    ("Task 3 acceptance near line 65; Task 4 acceptance at lines 75 and 52",
     "Task 3 acceptance near line 65; Task 2 acceptance at line 52; Task 4 acceptance at line 75"),
    # dropped #38: P:192 does not say "later"
    ("P:131 names the earlier snapshot and P:192 names the later one",
     "P:131 names the snapshot finalized in Task 8 and P:192 names the snapshot the proposal was built from"),
    # dropped #54: retry.md:211 is exclusion rule 6, not a rule about ignored files
    ("the executor's revert never deletes ignored `local/`, so P:125 cannot be met on a retry (P:51, P:95, P:23, retry.md:211, retry.md:214)",
     "the executor's revert never deletes a path that is ignored and absent from both snapshots (retry.md:214), so P:125 cannot be met on a retry (P:51, P:95, P:23)"),
    # validator notes
    ("INF-065: matched, but cannot run as written (C-003).",
     "INF-065: unmapped by word overlap (best Task 5, 0.5714); delivered in Task 11, but its rebuild has no stated input (C-003)."),
    ("so an issue claimed and closed between them is silently rejected, or normal activity fails the live build of Task 6",
     "so an issue claimed and closed between them either makes the guard fail the live build of Task 6 although nothing is wrong or, if acquisition takes its issues from the survey, the guard can never disagree"),
    ("so those sessions become `ambiguous`",
     "so those sessions lose their repository (P:109 also attributes by branch)"),
    ("differs at n of 2, 3, 6, 7 and 10 (the thin classes)",
     "differs at p75 for n of 2, 3, 6, 7, 10, 11, 14 and 15 and on (the thin classes; it never differs at p25 or p50)"),
    ("Task 1 body and acceptance (line 37)", "Task 1 body (line 37)"),
    ("Task 11 acceptance (lines 155, 158, 159)", "Task 11 body and acceptance (lines 155, 158, 159)"),
]

path = sys.argv[1]
text = open(path, encoding="utf-8").read()
for old, new in FIXES:
    n = text.count(old)
    if n != 1:
        sys.exit(f"STOP: expected 1 occurrence, found {n}: {old[:70]}")
    text = text.replace(old, new)
open(path, "w", encoding="utf-8").write(text)
print(f"applied {len(FIXES)} fixes")
