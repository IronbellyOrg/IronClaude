F1.1 (resolved in review 2), F1.3 (resolved in review 2).
F2.1 ac=T13.AC5 at=tests/paid/test_terminal_asks_real.py:227 anchor="the row stays pending until a matching `tool_result` exists; the 94-minute fixture keeps it pending" (merged-requirements.md:286) fix=add a real 94-minute pending-selection fixture and point the C2 note at it.
F2.2 ac=T13.AC5 at=tests/paid/test_terminal_asks_real.py:287 anchor="the poll pass adds no second relay" (merged-requirements.md:288) fix=in C4 run a later relay pass and assert one relay line and one row.
