af7d375ff42ba915cf627e72e61006c44cd7c1e9
A1 r1-1 F2.1 minor tests/review/test_review_handoff_runstate.py:196 ac=T2.AC3 n,n,n,n the writer-rule test looks only for the literal run.json, so a module using runstate.RUN_FILE would pass; the AC asks for the file name only
A1 r1-1 F2.2 minor src/superclaude/cli/review/handoff/runstate.py:149 ac=scope n,n,n,n load passes the JSON into RunState(**data), so an unknown or missing key raises a plain TypeError instead of the module's own error type
A1 r1-1 F2.3 minor src/superclaude/cli/review/handoff/runstate.py:155 ac=scope n,n,n,n the rev check and the write in save are two steps, so two simultaneous writers could both pass; the design allows one writer per run and a code comment says so
