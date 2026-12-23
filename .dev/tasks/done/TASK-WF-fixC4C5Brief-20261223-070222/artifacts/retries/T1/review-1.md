ab05727ba1868cb063a23b8b712e8b10597a321e tree=02a77f88e215c571569e397fc37c0f34f251e476

T1.AC1: met (tests/sweep/test_asks.py:512,528,543; artifacts/t1-before.log:217)
T1.AC2: met (src/superclaude/cli/sweep/asks.py:436,449-455; tests/sweep/test_asks.py:549,557,566)
T1.AC3: met, as changed by the coordinator instruction (src/superclaude/cli/sweep/asks.py:356-360; tests/sweep/test_asks.py:447-448)
T1.AC4: met (src/superclaude/cli/sweep/asks.py:449-455; tests/sweep/test_asks.py:528)
T1.AC5: met (src/superclaude/cli/asks/decision_ingest.py:926-927; tests/asks/test_decision_cursor.py:1260)
T1.AC6: met (artifacts/t1-after.log:111; src/superclaude/cli/sweep/asks.py:826-828)

F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/asks/decision_ingest.py:936 anchor="(near line 924, dispatch asks only)" chk=n,n,n,y family=settled-by-file-kind fix=Return any matching result only for selection asks and keep the old error and pending test for every other kind first=A1 origin=new: A question written into a file is now marked settled by any result, a failed write included.
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/sweep/asks.py:19 anchor=src/superclaude/cli/sweep/asks.py:448 chk=n,y,n,n family=module-description fix=Take "an error" out of the list and say a refused ask gets no reply covers="Update the module's opening description (lines 9 to 20) to say the same." first=A1 origin=new: The description says a later reply answers after an error result, but a refused ask is never matched to a reply.
