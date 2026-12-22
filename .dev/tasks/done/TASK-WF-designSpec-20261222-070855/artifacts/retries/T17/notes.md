35c5d2722256e76578449c311599d17605c1c006
A1 r1-1 F17.1 note tests/hooks/test_launch_level_pre_push_records.py:133 ac=scope chk=n,n,n,n The rev-parse call of Hook.real_other disables only the global git config, not the system config; harmless for that call.
A1 r1-1 F17.2 note tests/hooks/test_launch_level_pre_push_records.py:86 ac=scope chk=n,n,n,n Hook.run inherits the pytest process environment (as before the change); a run started from inside a git hook could point the hook's own git calls at another repository; not required by the task.
A1 r1-1 F17.3 note tests/hooks/test_launch_level_pre_push_records.py:213 ac=scope chk=n,n,n,n The unknown-actor OTHER row is unchanged per the inventory, so it carries no comment.
