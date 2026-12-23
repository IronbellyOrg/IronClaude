eaf68504507bc8b30d92ca7e75e6a4cb928f026e
A1 r1-1 F1.1 note tests/observe/test_progress_view.py:56 ac=scope n,n,n,n The fixture puts an awaiting-final package on an idle worktree row, which the producer would not emit (an unfinished package makes a worktree active); the code counts awaiting final over all rows as the plan allows, so only the fixture is unrealistic.
