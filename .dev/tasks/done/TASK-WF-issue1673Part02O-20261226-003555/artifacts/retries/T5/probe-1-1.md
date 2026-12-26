be0db414c05ba1a4768958c25692f6cf445cf28e
family: swallowed-call-guard
defect form: the stand-in that refuses program starts raises an error which the read function turns into a failed read, so a call would not fail the test
command: grep -n -E -e 'def no_calls|raise AssertionError\("a program was started|assert started == \[\]|assert no_calls == \[\]' -- .dev/eval-workspaces/exp-claim-preflight/test_collect.py
before:
1467:def no_calls(monkeypatch):
1471:        raise AssertionError("a program was started: %r" % (args,))
coupled sites: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:1466-1473 (the fixture no_calls, the only guard of this kind); .dev/eval-workspaces/exp-claim-preflight/test_collect.py:1520 (the one test that uses it); .dev/eval-workspaces/exp-claim-preflight/collect.py:228-231 (the read function's catch of runner errors, unchanged because Task 1 requires a failed runner call to raise nothing).
after:
1467:def no_calls(monkeypatch):
1477:        raise AssertionError("a program was started: %r" % (args,))
1481:    assert started == []
1573:    assert no_calls == []
family: duplicate-field-read
defect form: a reply field of the comment list, of the list of all pull requests or of today's blocker list is read by name in two functions
command: grep -n -E -e '_field\([a-z_]+, "(id|user|issue_url|head|merged_at|closed_at|repository)"' -- .dev/eval-workspaces/exp-claim-preflight/collect.py
before:
362:        event["repo"] = _field(source, "repository", "full_name")
516:            "comment_id": _field(raw, "id"),
518:            "claimer": _field(raw, "user", "login"),
520:        url = _field(raw, "issue_url")
599:        if _field(node, "repository", "nameWithOwner") == REPO:
799:        ends = [_field(raw, "closed_at"), _field(raw, "merged_at")]
939:                "branch": _field(item, "head", "ref"),
941:                "merged": _field(item, "merged_at"),
942:                "closed": _field(item, "closed_at"),
957:        if _field(node, "repository", "nameWithOwner") == REPO:
1076:        authors = {_field(c, "id"): _field(c, "user", "login") for c in comments["items"]}
coupled sites: .dev/eval-workspaces/exp-claim-preflight/collect.py:511-530 (first_claims) and :1076 (derive) for a comment; :790-803 (open_at_candidates) and :929-946 (pull_listing) for a listed pull request; :597-601 (open_blockers_at_t) and :949-959 (blocker_numbers) for today's blockers. Fields of other reply kinds (timeline events at :343-363, the issue node, the pull request node) are each read in one function and are not touched.
after:
362:        event["repo"] = _field(source, "repository", "full_name")
514:        "comment_id": _field(raw, "id"),
516:        "claimer": _field(raw, "user", "login"),
517:        "issue_url": _field(raw, "issue_url"),
594:        if _field(node, "repository", "nameWithOwner") == REPO
808:        "branch": _field(raw, "head", "ref"),
810:        "merged": _field(raw, "merged_at"),
811:        "closed": _field(raw, "closed_at"),
