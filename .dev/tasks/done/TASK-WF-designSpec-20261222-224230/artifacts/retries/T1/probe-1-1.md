5721e54a9b84c4d980bff27083e2272bd49ebe1b
family golden-argv-not-pinned
defect form: a golden test of the reopen guard that compares only the line, the exit code and the write calls, not the recorded gh argv
command: grep -n -E 'timeline_calls|gh_calls\(\)' tests/skills/test_closeout_protocol.py
before-output:
1046:    _check_gh_calls_name_the_origin_repo(scratch.gh_calls())
1296:    assert scratch.gh_calls() == []
1314:    assert scratch.gh_calls() == []
1322:    assert scratch.gh_calls() == []
1494:    return [c for c in s.gh_calls() if tuple(c[:2]) in WRITE_VERBS]
1685:    _check_gh_calls_name_the_origin_repo(scratch.gh_calls())
1693:    calls = scratch.gh_calls()
1759:    assert not [c for c in scratch.gh_calls() if c[:1] == ["api"]]
1794:    assert not [c for c in scratch.gh_calls() if c[:1] == ["api"]]
1941:    assert scratch.gh_calls() == []
1944:    assert scratch.gh_calls() == []
2181:    assert text not in str(scratch.gh_calls())
coupled sites: REOPEN_GOLDEN and test_reopen_guard_keeps_its_line_exit_code_and_gh_calls in tests/skills/test_closeout_protocol.py
after:
2675:    assert scratch.gh_calls() == REOPEN_GOLDEN_CALLS + (
