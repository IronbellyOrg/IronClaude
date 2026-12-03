F1.1, F1.3, F2.1, F2.2 resolved in reviews 2 and 3.
F3.1 ac=T13.AC5 at=tests/paid/test_terminal_asks_real.py:172 anchor="One ledger row `ask1:<sid>:rec:<uuid>#0`, channel `poll`" family=c1-channel fix=assert the channel from a recorded source, not only a docstring.
F3.2 ac=T13.AC5 at=tests/paid/test_terminal_asks_real.py:285 anchor="the push is logged at about 5 to 6 minutes" family=c4-pushlog fix=read the push evidence and assert the window, or fail with a stated reason; do not record "not checked" and still pass.
F3.3 (C5 skip, non-blocking, disclosed).
