03db7f3aaa52db2155284c453369f8dee3d29ef0
family: sim-clock-race
defect form: the simulated clock file is rewritten (tick) at the next sweep while the stand-in worker may still be reading it for the entries it stamps after a typed line.
command: grep -n -F -e tick -e clock_path -- tests/skills/test_api_error_recovery_run.py
before: 161,165,166,168,171,185,
coupled sites: session() send wrapper and on_sweep, every test that uses session() with a send
family: control-mutation-shape
defect form: a negative control patches a module function instead of a Coordinator method.
command: grep -n -F -e monkeypatch.setattr -- tests/skills/test_api_error_recovery_run.py
before: 308,318,329,
coupled sites: the three test_control_* functions
after (tick, clock_path): 161,165,166,168,170,173,186,193,
after (monkeypatch.setattr): 319,329,348,
