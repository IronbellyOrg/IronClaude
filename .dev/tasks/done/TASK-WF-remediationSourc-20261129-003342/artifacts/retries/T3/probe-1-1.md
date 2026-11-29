5c9b0be5ef7e9621d3882a924ea62607c00d3dc5
family: secret-exposure-in-evidence-log
defect form: a test assertion whose failure message expands the whole environment dict (values), so a failing run prints real credentials into the saved log and into CI output.
search command: grep -n -E "assert .*(env|leaks)" tests/unit/test_ccsession_tiers.py
before-output (new test only):
2029:    assert not set(leaks) & set(env)
2030:    assert not [v for v in leaks.values() if any(v in x for x in env.values())]
2031:    assert env["PATH"] == os.environ["PATH"] and env["CCSESSION_TIERS"] == "0"
2032:    assert env["CCSESSION_MODELS_REFRESH"] == "0"
2033:    assert set(env) <= {
coupled sites: the red log t3-red.log (re-saved after the fix); the Task 4 revert-check log t4-revert-check.log (a failing run too: run it with --tb=no); any later saved log of a failing run of this test.
after:
2037:    assert env["PATH"] == os.environ["PATH"]
2038:    assert env["CCSESSION_TIERS"] == "0"
2039:    assert env["CCSESSION_MODELS_REFRESH"] == "0"
