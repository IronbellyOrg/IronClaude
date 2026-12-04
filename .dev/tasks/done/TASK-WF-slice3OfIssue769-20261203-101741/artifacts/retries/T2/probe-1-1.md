98e81cf181eeceed7d82da7bbc048515d3d42d68
family=ac2-counter-split
defect form: a test that is meant to pass on both scripts also asserts the skip output
command: grep -n 'stdout' tests/hooks/test_freshness_subagent_start_policy.py
coupled sites: test_counter_increments_on_skip_and_on_full_copy only (the skip and full-copy tests are meant to fail or pass with the rule)
before:
44:    output = json.loads(result.stdout)
56:    assert result.stdout == ""
66:    output = json.loads(result.stdout)
87:    output = json.loads(result.stdout)
148:        context = json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"]
151:        assert result.stdout == ""
291:    assert skipped.stdout == ""
292:    assert "additionalContext" in kept.stdout
after:
44:    output = json.loads(result.stdout)
56:    assert result.stdout == ""
66:    output = json.loads(result.stdout)
87:    output = json.loads(result.stdout)
148:        context = json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"]
151:        assert result.stdout == ""
