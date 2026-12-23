(Implementer claims, not evidence.)
Built pipeline/resolve.py (panel resolve in process, seat naming) and pipeline/preflight.py (asserts, smoke plan, preflight record, command).
Believed T6.AC1 met by one test per failing assert, T6.AC2 by the smoke-result and preflight_ref tests, T6.AC3 by the direct-route tests, T6.AC4 by the help test.
A2 moved the two-mode help text out of commands.py into preflight.HELP, set from decide_cmd.py, because commands.py belongs to Tasks 1 and 2 only.
Approach: the resolver is an injectable argument so tests can fake a resolution.
