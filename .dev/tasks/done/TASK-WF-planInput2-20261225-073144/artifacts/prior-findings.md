review: 3 of 4

## Evidence block

BEFORE (baseline)

```
6:   slug: TASK-WF-planInput2-20261225-063203
15:  ... the coordinator is woken once per incident for every row the change watcher reads in full and not again while it is unchanged, ...
24:  - The numbers come from measurements recorded in `./source.md`: ... the rule below gave 9 marks and 0 false marks, and the same rule without the 420 second conditions gave 34 false marks.
36:  Copy three things from the replaced package's archived folder ...: `t1-escape-reaction.md` (the findings), `false-mark-count.py` (the read-only count script) and its two outputs ...
41:  - The same file states the read-only count with numbers equal to `./artifacts/false-mark-count-30d.txt` and `./artifacts/false-mark-count-helpers-3d.txt`: ...
48:  - Finding F2.6: the findings file's sentence on how long the 34 false marks of the plain rule lasted is equal to `./artifacts/false-mark-count-30d.txt` (32 of 34 lasted 30 minutes or more, 2 less).
50:  - `./artifacts/false-mark-count.py` opens session logs for reading only and writes to standard output only.
83:  ... a second hung helper under a row already `helper_hung` causes no second wake. A turn the client ended itself is never marked, ...
90:  ... two request records hours apart with nothing between them, the false-mark shape of the count (`none`); ...
106: ... with the rule's three numbers (2 records, 900 seconds, 420 seconds) and the note that a change is produced once when the mark appears and once when it clears. ...
```

AFTER (candidate)

```
6:   slug: TASK-WF-planInput2-20261225-072231
15:  ... the coordinator is woken for the mark when it appears on a row the change watcher reads in full and already holds unmarked and is still there at a second scan at least 240 seconds later, and not again while the row is unchanged, with the cases of no wake or a second wake as listed in Task 3 (M-02), ...
24:  - The numbers come from measurements: ... a read-only recount that reads whole lines (`.dev/reflect/pre-issue1264-20261225063817/artifacts/f3-recount.txt`) gave 9 marks and 0 false marks under the rule below (M-01). Task 1 reruns the count, and its outputs are the figures of record (M-01).
36:  Copy only `t1-escape-reaction.md` (the findings) ... Do not copy the old count script or its outputs, ... Write `./artifacts/false-mark-count.py` as a copy of that script changed to test whole lines for reply, `user` and request records (M-01). ... These outputs replace the figures at lines 124 and 125 of `./source.md`, the order at line 134 of that file to copy the old script and outputs, and the wording of review finding F2.6 about the false marks (M-01). ...
41:  - The same file states the read-only count with numbers equal to the new outputs of the corrected script (M-01), ...
48:  - Finding F2.6: what the findings file says about how long false marks of the plain rule lasted is equal to the new `./artifacts/false-mark-count-30d.txt`, and it says nothing of the kind when that output shows no false mark (M-01).
50:  - `./artifacts/false-mark-count.py` tests whole lines (M-01), opens session logs for reading only and writes to standard output only.
83:  ... The report also prints these wake limits (M-02). The watcher wakes for the mark when it appears on a row it already holds unmarked and is still there at a second scan at least 240 seconds later (M-02). A mark that clears before that second scan wakes nobody (M-02). A row already marked when it is first recorded (the first scan of a new watcher state, a worker row that joins silently, a held row that is promoted) gets no wake of its own for the mark (M-02). A worker row that is still hung and turns live but silent after 45 minutes without a reply wakes once more (M-02). Rows in these cases still appear in the report section (M-02). ...
90:  ... two request records hours apart with nothing between them (`none`); ...
106: ... and a note on when the watcher wakes, which says the following (M-02). A change for the mark is produced when it appears on a row the watcher already holds unmarked and is still there at a second scan at least 240 seconds later, and again when its clearing is confirmed the same way (M-02). A mark that clears before that second scan produces no change (M-02). A row already marked when it is first recorded (...) gets no wake of its own for the mark (M-02). A worker row that is still hung and turns live but silent after 45 minutes without a reply wakes once more (M-02). ...
```

## Prior blocking findings

**M-01 (the plan recorded 34 false alarms that came from a counting script cutting long lines): resolved.**
- Deciding text: "Do not copy the old count script or its outputs" and "changed to test whole lines" (line 36). Line 24 now says 9 marks and 0 false marks. Line 48 no longer states a number. Line 90 drops "the false-mark shape of the count".
- The recount supports line 24: `f3-recount.txt:30-32` shows 9 marks and none ending in a user record. The old script does cut lines at 400 and 3000 characters (`false-mark-count.py:69-76`).
- Lines 124, 125 and 134 of `source.md` are the figures and the copy order that line 36 says it replaces.
- The Task 1 acceptance lines 39 to 52 agree with the new body. No "34 false marks" or "32 of 34" remains as a stated result.

**M-02 (the plan promised one wake per incident for rows where the unchanged change watcher gives none): resolved.** The change watcher is the timed job that wakes the coordinator, the session that manages the workers, when a session's line in the report changes.
- Deciding text: the narrowed Goal (line 15) and the new wake sentences (lines 83 and 106).
- Checked against `changes.py`: two scans at least 240 seconds apart (`:317-323`, `:430-439`), a cleared mark is dropped (`:421-422`), and no wake on the first scan (`:233-241`), on a silent join (`:377-381`) or on a promotion (`:401-402`).
- The second wake after 45 minutes holds: `classify.py:429-446`, `models.py:35`, and `changes.py:262-279` does not suppress a move to "live but silent".
- Two narrower gaps remain in the new wording (R3-1 and R3-2). Neither is one of the cases M-02 named.

## Findings

No blocking finding.

**R3-1, Medium, origin=changed, line 106 (also lines 83, 87, 92).** The engine guide note promises too much for sessions a person started.
- Sentence: An implementer who follows line 106 as written writes into the engine guide that a mark appearing on any row the watcher already holds produces a change, and that is wrong for rows of person-started sessions.
- Why it is wrong: those rows carry the "origin not proved" note. The watcher counts that as not fully read (`src/superclaude/cli/coord_watch/observation.py:91-101`, `src/superclaude/cli/sweep/classify.py:1084-1085`) and skips the row (`src/superclaude/cli/coord_watch/changes.py:418-419`). Lines 87 and 92 of the plan say such a row gives no change.
- This matters in practice: 8 of the 9 measured loops were in logs from coordinator folders (`f3-recount.txt:33-41`). I did not check how the sweep would label those rows.
- Why it is not blocking (the closest call in this review): read strictly, line 106 and line 92 disagree. But lines 87 and 92 state and test the exception, so the built behaviour is right. The Goal keeps "reads in full". No check or later step rests on the guide sentence. What is missing is a qualifier in the note.
- The report section has the same gap from line 83, but line 87 makes that same section say how many marked rows wake nobody.
- Repair: in lines 106 and 83 say "a row it reads in full". In line 106 add that a row with an unread note, which includes every person-started row, wakes nobody.

**R3-2, Medium, origin=changed, lines 83, 106 and 15.** One no-wake case is missing.
- A worker row first seen unmarked as "could not determine" is held for 10 minutes. If the mark appears during the hold and the row then becomes, for example, "working", the watcher records it with the mark and sends nothing (`changes.py:390-403`).
- The new text says a mark appearing on a row already held unmarked wakes. The listed exception covers only rows already marked when first recorded.
- It is rare: it needs a new row of unknown state, a mark inside those 10 minutes, and then that change of state.
- Repair: add "or becomes marked while held and is then promoted" to the no-wake cases.

**R3-3, Note, origin=changed, line 24.** Line 24 makes the rerun the figures of record, while lines 25 and 85 keep the fixed "4 of 9" sentence. If the rerun finds more loops, the printed report sentence and the findings file will give different counts. `source.md:133` orders that sentence, so no change is required.

## Follow-up candidates

- R3-1 (Medium): the guide note and the printed wake limit leave out that rows not fully read never wake.
- R3-2 (Medium): the held-row no-wake case is missing.
- R3-3 (Note): a fixed "4 of 9" beside a count that is rerun.

## What I covered

- Read in full: the candidate, the baseline, the prior report, `source.md`, the saved diff, the recount output, the old count script and `changes.py`.
- Read in part: `classify.py`, `observation.py`, and search hits in `docs/developer-guide/sweep-engine.md`. The search showed no text there saying that rows not fully read never wake.
- Checked: each changed line, M-01 and M-02, and agreement with the Task 1 and Task 3 acceptance lines.
- Self-check: I searched for each quoted AFTER line in the candidate and each BEFORE line in the baseline. All were found.
- Not done: I did not recompute any sha256 (I have no shell), run a test or run the count script. I did not read the text of review finding F2.6 itself. I did not re-raise or re-grade M-03 to M-06.
- Delivery: I tried to send this report to the team lead as a message. The session's launch-level guard blocked it, so it is returned here only.

verdict: PASS

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "R3-1", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "A change for the mark is produced when it appears on a row the watcher already holds unmarked", "refs": [], "claim": "The engine guide will say a person-started row that becomes marked produces a change, but the watcher never wakes for it."}
{"id": "R3-2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "The watcher wakes for the mark when it appears on a row it already holds unmarked", "refs": [], "claim": "A held row that becomes marked during the hold and is then promoted gets no wake, and the listed no-wake cases do not say so."}
{"id": "R3-3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Task 1 reruns the count, and its outputs are the figures of record (M-01).", "refs": [], "claim": "If the rerun finds different loops, the fixed 4 of 9 report sentence will not match the findings file."}
{"prior": "M-01", "status": "resolved"}
{"prior": "M-02", "status": "resolved"}
```