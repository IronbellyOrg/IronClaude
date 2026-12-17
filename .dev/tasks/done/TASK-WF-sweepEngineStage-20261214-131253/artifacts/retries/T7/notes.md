76bbdd13639928c42e80412bf461a3c99a10647f
A1 r1-1 F1.1 note tests/coord_watch/test_changes.py:83 ac=T7.AC1 n,n,n,n the section 7.2 rows are covered by about 15 separate test functions, not by one parametrized table; form only
A1 r1-1 F1.2 note src/superclaude/cli/coord_watch/changes.py:323 ac=scope n,n,n,n a row first seen in a terminal ask is dropped from the baseline even on an incomplete scan; harmless, it would be announced as new if it came back
A1 r1-1 F1.3 note src/superclaude/cli/coord_watch/changes.py:246 ac=scope n,n,n,n agree_count and last_obs_id are never updated after a candidate is created; the confirm check behaves as the design says
A1 r1-1 F1.4 note src/superclaude/cli/coord_watch/changes.py:172 ac=scope n,n,n,n consecutive_unreadable resets on any usable tick, including an incomplete one; the design says a complete tick
A1 r1-1 F1.5 note tests/coord_watch/test_changes.py:289 ac=scope n,n,n,n the first detect call of the sort test is overwritten by the run call below it
A1 r1-1 F1.6 note src/superclaude/cli/coord_watch/changes.py:182 ac=scope n,n,n,n advisory gap from the review (a row seeded in a terminal ask would give a false class_changed when it leaves the ask) was fixed by the orchestrator after the review with a seeded_in_ask record flag and two tests; not re-reviewed
