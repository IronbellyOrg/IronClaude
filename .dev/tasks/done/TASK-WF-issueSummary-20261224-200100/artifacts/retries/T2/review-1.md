783eabeef3d6af5bb739b71791e4ad0956c426bc 485b5d9461c14a57267aae6da387a63b1dd4bbf0
T2.AC1: met tests/asks/test_decision_cursor.py:1465
T2.AC2: met src/superclaude/cli/asks/decision_ingest.py:932
T2.AC3: unmet (F1.1) src/superclaude/cli/asks/decision_ingest.py:932
T2.AC4: met ./artifacts/t2-after.log:33
T2.AC5: met src/superclaude/cli/asks/module.py:306
F1.1 sev=blocking trigger=B1 ac=T2.AC3 at=src/superclaude/cli/asks/decision_ingest.py:932 anchor="A person's reply between the two copies, a copy with different words, and an `unparsed` dispatch ask each still give two events." chk=y,n,n,n family=dispatch-view-outlives-reply fix=Mark a pending dispatch view that a person's reply follows, let it hide nothing, and test the reply "Why?" first=A1 origin=new: A reply ending in "?" keeps the ask pending, and a printed copy read later is dropped, so two real questions give one event.
